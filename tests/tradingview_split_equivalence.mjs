/**
 * PineTS equivalence check for the generated TradingView indicator + core
 * library against the canonical single-file source (ADR-042).
 *
 * Usage: node tests/tradingview_split_equivalence.mjs [primary|fallback] [baseline|scanner|scanner-paths] [bullish|bearish]
 *   baseline  90 days of smooth synthetic data on a 60-minute chart, default inputs.
 *   scanner   hand-shaped 15-minute paths that reach the lower-timeframe entry scanner.
 *   scanner-paths  the same paths with slots 2 and 3 on, a short scan timeout, and scalp-only
 *             setups. Uses test-only source guards; realtime intrabar updates are not covered.
 * Run the scanner scenarios with `node --expose-gc`: each script run allocates hundreds of
 * megabytes, and without an explicit collection one process can exceed 4 GB.
 *
 * It is not TradingView compilation, chart validation or a strategy test.
 */
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { BaseProvider, Indicator, PineTS } from "pinets";

const SYMBOL = "EURUSD";
const HISTORY_DAYS = 90;
const START_TIME = Date.UTC(2026, 7, 1, 0, 0, 0);
const MINUTE_MS = 60_000;

function floorUtcBucket(timestamp, timeframe) {
  const date = new Date(timestamp);
  if (timeframe === "D") {
    date.setUTCHours(0, 0, 0, 0);
    return date.getTime();
  }
  if (timeframe === "W") {
    date.setUTCHours(0, 0, 0, 0);
    const day = (date.getUTCDay() + 6) % 7;
    date.setUTCDate(date.getUTCDate() - day);
    return date.getTime();
  }
  if (timeframe === "M") {
    date.setUTCHours(0, 0, 0, 0);
    date.setUTCDate(1);
    return date.getTime();
  }
  const minutes = Number(timeframe);
  if (!Number.isFinite(minutes) || minutes < 1) {
    throw new Error(`Unsupported synthetic timeframe: ${timeframe}`);
  }
  const duration = minutes * MINUTE_MS;
  return Math.floor(timestamp / duration) * duration;
}

function bucketCloseTime(openTime, timeframe) {
  if (timeframe === "M") {
    const next = new Date(openTime);
    next.setUTCMonth(next.getUTCMonth() + 1);
    return next.getTime();
  }
  if (timeframe === "W") return openTime + 7 * 24 * 60 * MINUTE_MS;
  if (timeframe === "D") return openTime + 24 * 60 * MINUTE_MS;
  return openTime + Number(timeframe) * MINUTE_MS;
}

function makeMinuteBars() {
  const count = HISTORY_DAYS * 24 * 60;
  const bars = new Array(count);
  for (let index = 0; index < count; index += 1) {
    const openTime = START_TIME + index * MINUTE_MS;
    const center =
      1.085 +
      0.00065 * Math.sin(index / 191) +
      0.00031 * Math.sin(index / 37) +
      0.00012 * Math.cos(index / 11);
    const open = center + 0.000025 * Math.sin(index / 5);
    const close = center + 0.000045 * Math.cos(index / 7);
    const spread = 0.000055 + 0.000015 * Math.abs(Math.sin(index / 13));
    bars[index] = {
      openTime,
      open,
      high: Math.max(open, close) + spread,
      low: Math.min(open, close) - spread,
      close,
      volume: 100 + (index % 71),
      closeTime: openTime + MINUTE_MS,
      quoteAssetVolume: (100 + (index % 71)) * close,
      numberOfTrades: 10 + (index % 17),
      takerBuyBaseAssetVolume: 45 + (index % 23),
      takerBuyQuoteAssetVolume: (45 + (index % 23)) * close,
      ignore: 0,
    };
  }
  return bars;
}

// Deterministic one-minute path for the scanner scenario (time unit: 15-minute bars, price unit:
// pips). Each motif ranges, sweeps the range, gaps away with displacement, pulls back shallowly,
// breaks structure without returning to the origin block, and only then retests that block with a
// small sweep and reversal inside one-minute data. `direction` mirrors the path.
function makeScannerMinuteBars(direction) {
  const PIP = 0.0001;
  let state = 4 * 7919 + 17;
  const random = () => {
    state = (state * 1664525 + 1013904223) % 4294967296;
    return state / 4294967296;
  };
  const jitter = () => 0.85 + 0.3 * random();
  const points = [[0, 0]];
  const gaps = new Set();
  let elapsed = 0;
  let base = 0;
  const go = (chartBars, pips) => {
    elapsed += chartBars;
    points.push([elapsed * 15, base + direction * pips]);
  };
  go(40, 0);
  for (let motif = 0; motif < 2; motif += 1) {
    for (let cycle = 0; cycle < 4; cycle += 1) {
      go(6, 12 * jitter());
      go(6, -12 * jitter());
    }
    go(5, 8);
    go(2, -10);
    go(1, -17);
    points.push([elapsed * 15, base - direction]);
    gaps.add(elapsed * 15);
    go(4, 34 * jitter());
    go(5, 16 * jitter());
    go(5, 50 * jitter());
    for (const [chartBars, pips] of [[6, 28], [6, -12], [1, -5], [1, -12.5], [2, 1], [1, -4], [2, 9], [1, 4], [8, 30]]) {
      go(chartBars, pips);
    }
    go(12, 70 * jitter());
    go(8, 40);
    base += direction * 40;
  }
  go(20, 0);
  const count = elapsed * 15;
  const bars = new Array(count);
  let segment = 0;
  let noise = 0;
  let previousClose = 1.1;
  for (let index = 0; index < count; index += 1) {
    while (segment < points.length - 2 && points[segment + 1][0] <= index) segment += 1;
    const [startIndex, startPips] = points[segment];
    const [endIndex, endPips] = points[segment + 1];
    const fraction = (index - startIndex) / (endIndex - startIndex);
    noise = 0.85 * noise + (random() - 0.5) * 1.6;
    const close = 1.1 + PIP * (startPips + (endPips - startPips) * fraction + noise + 1.8 * Math.sin(index / 2.6));
    const open = gaps.has(index) ? close : previousClose;
    previousClose = close;
    const openTime = START_TIME + index * MINUTE_MS;
    bars[index] = {
      openTime,
      open,
      high: Math.max(open, close) + PIP * (0.15 + 0.35 * random()),
      low: Math.min(open, close) - PIP * (0.15 + 0.35 * random()),
      close,
      volume: 100 + (index % 71),
      closeTime: openTime + MINUTE_MS,
      quoteAssetVolume: 0,
      numberOfTrades: 10,
      takerBuyBaseAssetVolume: 45,
      takerBuyQuoteAssetVolume: 0,
      ignore: 0,
    };
  }
  return bars;
}

function aggregateBars(minuteBars, timeframe) {
  if (timeframe === "1") return minuteBars;
  const buckets = new Map();
  for (const bar of minuteBars) {
    const bucket = floorUtcBucket(bar.openTime, timeframe);
    let current = buckets.get(bucket);
    if (!current) {
      current = {
        openTime: bucket,
        open: bar.open,
        high: bar.high,
        low: bar.low,
        close: bar.close,
        volume: 0,
        closeTime: bucketCloseTime(bucket, timeframe),
        quoteAssetVolume: 0,
        numberOfTrades: 0,
        takerBuyBaseAssetVolume: 0,
        takerBuyQuoteAssetVolume: 0,
        ignore: 0,
      };
      buckets.set(bucket, current);
    }
    current.high = Math.max(current.high, bar.high);
    current.low = Math.min(current.low, bar.low);
    current.close = bar.close;
    current.volume += bar.volume;
    current.quoteAssetVolume += bar.quoteAssetVolume;
    current.numberOfTrades += bar.numberOfTrades;
    current.takerBuyBaseAssetVolume += bar.takerBuyBaseAssetVolume;
    current.takerBuyQuoteAssetVolume += bar.takerBuyQuoteAssetVolume;
  }
  return [...buckets.values()].sort((a, b) => a.openTime - b.openTime);
}

class SyntheticForexProvider extends BaseProvider {
  constructor(minuteBars) {
    super({ requiresApiKey: false, providerName: "SyntheticForex" });
    this.marketData = new Map();
    for (const timeframe of [
      "1", "2", "3", "5", "15", "30", "60", "120", "180", "240", "D", "W", "M",
    ]) {
      this.marketData.set(timeframe, aggregateBars(minuteBars, timeframe));
    }
  }

  getSupportedTimeframes() {
    return new Set(this.marketData.keys());
  }

  async _getMarketDataNative(_tickerId, timeframe, limit, sDate, eDate) {
    let bars = this.marketData.get(timeframe);
    if (!bars) throw new Error(`Synthetic provider has no ${timeframe} data`);
    if (sDate !== undefined) bars = bars.filter((bar) => bar.openTime >= sDate);
    if (eDate !== undefined) bars = bars.filter((bar) => bar.openTime <= eDate);
    if (Number.isFinite(limit) && limit > 0) bars = bars.slice(-limit);
    return bars;
  }

  async getSymbolInfo(tickerId) {
    return {
      current_contract: "",
      description: "Synthetic Euro / US Dollar",
      isin: "",
      main_tickerid: `SYNTH:${tickerId}`,
      prefix: "SYNTH",
      root: tickerId,
      ticker: tickerId,
      tickerid: `SYNTH:${tickerId}`,
      type: "forex",
      basecurrency: "EUR",
      country: "",
      currency: "USD",
      timezone: "Etc/UTC",
      employees: Number.NaN,
      industry: "",
      sector: "",
      shareholders: Number.NaN,
      shares_outstanding_float: Number.NaN,
      shares_outstanding_total: Number.NaN,
      expiration_date: Number.NaN,
      session: "24x7",
      volumetype: "base",
      mincontract: 1,
      minmove: 1,
      mintick: 0.00001,
      pointvalue: 1,
      pricescale: 100000,
      recommendations_buy: Number.NaN,
      recommendations_buy_strong: Number.NaN,
      recommendations_date: Number.NaN,
      recommendations_hold: Number.NaN,
      recommendations_sell: Number.NaN,
      recommendations_sell_strong: Number.NaN,
      recommendations_total: Number.NaN,
      target_price_average: Number.NaN,
      target_price_date: Number.NaN,
      target_price_estimates: Number.NaN,
      target_price_high: Number.NaN,
      target_price_low: Number.NaN,
      target_price_median: Number.NaN,
    };
  }
}

// TradingView deliverable: the generated indicator imports the generated core
// library (the single-file source exceeds TradingView's compiled-token limit,
// CE10117). Run the canonical source and the indicator + library pair through
// PineTS 0.13.1 and require identical labels, lines, boxes, alerts and scanner
// state. This runs in its own process: a third full-strategy run inside the
// smoke process exceeded the GitHub runner's V8 heap. It is not TradingView
// compilation.
const VARIANTS = {
  primary: {
    version: 1,
    indicator: "liquidity_structure_engine_tradingview.pine",
    library: "liquidity_structure_engine_tradingview_core_library.pine",
  },
  fallback: {
    version: 2,
    indicator: "liquidity_structure_engine_tradingview_fallback.pine",
    library: "liquidity_structure_engine_tradingview_fallback_core_library.pine",
  },
};

function snapshot(context) {
  const fields = ["x", "y", "x1", "y1", "x2", "y2", "left", "top", "right", "bottom", "text", "extend", "style", "textcolor", "color", "bgcolor", "border_color"];
  const pick = (key) =>
    (context.plots?.[key]?.data?.[0]?.value || []).map((item) => {
      const row = {};
      for (const field of fields) if (item && item[field] !== undefined) row[field] = item[field];
      return row;
    });
  const last = (series) => {
    const data = series?.data ?? series;
    return Array.isArray(data) ? data[data.length - 1] : data;
  };
  const scanners = [1, 2, 3].map((slot) => {
    const scanner = last(context.var[`glb1_entryScanner${slot}`]);
    assert.ok(scanner && "fLastProcessedTime" in scanner, `scanner ${slot} state must be observable`);
    return Object.fromEntries(
      Object.entries(scanner)
        .filter(([key]) => !key.startsWith("_") && key !== "context")
        .map(([key, value]) => [key, value?.array ? [...value.array] : value]),
    );
  });
  const alerts = context.alerts.map(({ type, message, title, freq, bar_index: bar }) => ({ type, message, title, freq, bar }));
  return { labels: pick("__labels__"), lines: pick("__lines__"), boxes: pick("__boxes__"), alerts, scanners };
}

async function runSnapshot({ minuteBars, timeframe, chartBars, inputs = {} }, source, library, version) {
  const pine = new PineTS(new SyntheticForexProvider(minuteBars), SYMBOL, timeframe, chartBars);
  pine.setAlertMode("all");
  if (library) {
    // Only the exact version resolves, so a build importing the wrong version fails here.
    pine.setImportResolver((path) => (String(path).endsWith(`/LiquidityStructureEngineCore/${version}`) ? library : null));
  }
  const context = await pine.run(new Indicator(source, inputs));
  assert.ok(context?.data?.close?.length > 0, "chart bars must be processed");
  const result = snapshot(context);
  globalThis.gc?.();
  return result;
}

const [variantName = "primary", scenario = "baseline", onlySide = ""] = process.argv.slice(2);
const variant = VARIANTS[variantName];
assert.ok(variant, `unknown variant: ${variantName}`);
const readPine = (name) => readFile(new URL(`../pine/${name}`, import.meta.url), "utf8");
const canonical = await readPine("liquidity_structure_engine.pine");
const indicator = await readPine(variant.indicator);
const library = await readPine(variant.library);
assert.match(
  indicator,
  new RegExp(`^import \\S+/LiquidityStructureEngineCore/${variant.version} as core$`, "m"),
  `${variantName} indicator must import core library version ${variant.version}`,
);
assert.match(library, /^library\("LiquidityStructureEngineCore", overlay=true\)$/m, "library declaration must match the import");

function assertSame(actual, expected, label) {
  for (const key of Object.keys(expected)) {
    assert.deepEqual(actual[key], expected[key], `${label}: ${key} differ between the split build and the canonical source`);
  }
}

if (scenario === "baseline") {
  const run = { minuteBars: makeMinuteBars(), timeframe: "60", chartBars: 120 };
  const expected = await runSnapshot(run, canonical);
  const actual = await runSnapshot(run, indicator, library, variant.version);
  assert.ok(expected.labels.length > 0 && expected.alerts.length > 0, "canonical run must draw and alert for a meaningful comparison");
  assertSame(actual, expected, "baseline");
  console.log(
    `PASS: ${variantName} TradingView indicator + core library v${variant.version} matched the canonical run exactly on 120 synthetic 60-minute bars (${actual.labels.length} labels, ${actual.lines.length} lines, ${actual.boxes.length} boxes, ${actual.alerts.length} alerts, scanner state).`,
  );
} else if (scenario === "scanner" || scenario === "scanner-paths") {
  // The scanner's first arm test is `candidateParentObId != fLastConfirmedParentObId` while that
  // field is still na. Pine comparisons with na are false, so the shipped scanner never arms
  // (docs/DECISIONS.md ADR-043). To compare the scanner code at all, both sides get the same
  // one-line na guard IN MEMORY ONLY. Shipped files are not changed.
  const ARM_TEST = "candidateParentObId != scannerState.fLastConfirmedParentObId";
  const GUARDED = `(na(scannerState.fLastConfirmedParentObId) or ${ARM_TEST})`;
  const occurrences = (text) => text.split(ARM_TEST).length - 1;
  assert.equal(occurrences(canonical), 1, "canonical arm test must exist exactly once");
  assert.equal(occurrences(indicator) + occurrences(library), 1, "split arm test must exist exactly once");
  const guard = (text) => text.replace(ARM_TEST, GUARDED);
  const inputs = {
    "Maximum managed labels": 280,
    "Intermediate-term pivot length": 5,
    "Long-term pivot length": 10,
    "Apply strong HTF bias filter": false,
    "First-leg displacement body ATR multiple": 0.25,
    "First-leg minimum body / range": 0.1,
  };
  const armed = (result) => result.labels.filter((label) => String(label.text).startsWith("LTF scan armed")).length;
  const confirmations = (result, side) =>
    result.alerts.filter((alert) => String(alert.message).startsWith(`${side} lower-timeframe structure confirmation`)).length;

  const sides = [["Bullish", 1], ["Bearish", -1]].filter(([side]) => !onlySide || side.toLowerCase() === onlySide);
  assert.ok(sides.length > 0, `unknown side: ${onlySide}`);
  // Scalp-only setups need an opposing strong HTF regime plus an ordered reversal, which these short
  // paths do not contain. Forcing the two classification flags (the same text on both sides, in
  // memory only) reaches the scanner's scalp branch; the HTF qualification itself stays untested.
  const SCALP_FLAG = /^( *bool (?:bull|bear)CountertrendScalp = )enableHtfRegimeFilter and .*$/gm;
  const forceScalp = (text) => text.replace(SCALP_FLAG, "$1true");
  const flags = (text) => (text.match(SCALP_FLAG) || []).length;
  assert.equal(flags(canonical), 2, "canonical must classify scalps in exactly two places");
  assert.equal(flags(indicator) + flags(library), 2, "split must classify scalps in exactly two places");
  const TIMEOUT_BARS = 100;
  const slotAlerts = (result, slot) =>
    result.alerts.filter((alert) => String(alert.message).includes(`| entry scanner slot ${slot} timeframe ${slot} |`)).length;
  // Hide unrelated labels so scanner and trade-plan labels are not evicted by the 280-label cap.
  const quiet = {
    "Show swing HH / HL / LH / LL": false,
    "Show internal HH / HL / LH / LL": false,
    "Show wick structure-break labels": false,
    "Show close structure-break labels": false,
    "Show CHoCH labels": false,
    "Show block lifecycle labels": false,
    "Show liquidity reference labels": false,
  };
  for (const title of Object.keys({ ...inputs, ...quiet })) assert.ok(canonical.includes(`"${title}"`), `unknown input: ${title}`);
  const paths = [
    {
      name: "slots 1-3",
      inputs: { "Enable LTF entry scanner 2": true, "Enable LTF entry scanner 3": true },
      reached: (result) => [1, 2, 3].every((slot) => slotAlerts(result, slot) > 0 && result.scanners[slot - 1].fSequence > 0),
    },
    {
      name: "timeout",
      inputs: { "Maximum lower-timeframe bars per parent setup": TIMEOUT_BARS },
      // Age one past the limit, disarmed and without a pattern can only be left by the timeout branch
      // here: invalidation and expiry disarm at the start of a bar, before the age is increased.
      reached: ({ scanners: [scanner] }) =>
        scanner.direction === 0 && scanner.fPatternReady === false && scanner.ltfAge === TIMEOUT_BARS + 1,
    },
    {
      name: "scalp-only",
      transform: forceScalp,
      reached: (result) =>
        result.scanners[0].scalpOnly === true &&
        result.labels.some((label) => /COUNTERTREND SCALP-ONLY · SL .* · entry /.test(String(label.text))) &&
        result.alerts.some((alert) => /structure confirmation .*COUNTERTREND SCALP-ONLY .*\| Entry [\d.]+ \| stop /.test(String(alert.message))),
    },
  ];
  for (const [side, direction] of scenario === "scanner-paths" ? sides : []) {
    for (const { name, inputs: extra = {}, transform = (text) => text, reached } of paths) {
      const run = { minuteBars: makeScannerMinuteBars(direction), timeframe: "15", chartBars: 5000, inputs: { ...inputs, ...quiet, ...extra } };
      const prepare = (text) => transform(guard(text));
      const expected = await runSnapshot(run, prepare(canonical));
      assert.ok(expected.labels.length < 280, `${side} ${name}: labels were evicted before they could be compared`);
      assert.ok(reached(expected), `${side} ${name}: the fixture no longer reaches this path`);
      assertSame(await runSnapshot(run, prepare(indicator), prepare(library), variant.version), expected, `${side} ${name}`);
      console.log(`PASS: ${variantName} ${side.toLowerCase()} ${name} path matched canonical with test-only guards (${expected.labels.length} labels, ${expected.lines.length} lines, ${expected.alerts.length} alerts).`);
    }
  }
  for (const [side, direction] of scenario === "scanner" ? sides : []) {
    const run = { minuteBars: makeScannerMinuteBars(direction), timeframe: "15", chartBars: 5000, inputs };
    const shipped = await runSnapshot(run, canonical);
    assertSame(await runSnapshot(run, indicator, library, variant.version), shipped, `${side} shipped`);
    assert.equal(armed(shipped) + confirmations(shipped, side), 0, "shipped scanner unexpectedly armed: ADR-043 is out of date");

    const expected = await runSnapshot(run, guard(canonical));
    const actual = await runSnapshot(run, guard(indicator), guard(library), variant.version);
    assert.ok(armed(expected) > 0, `${side} fixture must arm the scanner`);
    assert.ok(confirmations(expected, side) > 0, `${side} fixture must confirm a lower-timeframe pattern`);
    assertSame(actual, expected, `${side} guarded`);
    console.log(
      `PASS: ${variantName} ${side.toLowerCase()} scanner fixture matched canonical: shipped source never arms; with the test-only na guard, ${armed(actual)} arm label(s) and ${confirmations(actual, side)} confirmation alert(s) (${actual.labels.length} labels, ${actual.alerts.length} alerts).`,
    );
  }
} else {
  assert.fail(`unknown scenario: ${scenario}`);
}
console.log("LIMIT: PineTS equivalence only; native TradingView compilation of the library and indicator remains a release gate.");
