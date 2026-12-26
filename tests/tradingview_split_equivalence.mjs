/**
 * PineTS equivalence check for the generated TradingView indicator + core
 * library against the canonical single-file source (ADR-042).
 *
 * It is not TradingView compilation, chart validation or a strategy test.
 */
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { BaseProvider, PineTS } from "pinets";

const SYMBOL = "EURUSD";
const CHART_TIMEFRAME = "60";
const HISTORY_DAYS = 90;
const CHART_BARS = 120;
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
  constructor() {
    super({ requiresApiKey: false, providerName: "SyntheticForex" });
    const minuteBars = makeMinuteBars();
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
// PineTS 0.13.1 and require identical labels, lines and boxes. This runs in its
// own process: a third full-strategy run inside the smoke process exceeded the
// GitHub runner's V8 heap. It is not TradingView compilation.
function drawingSnapshot(context) {
  const fields = ["x", "y", "x1", "y1", "x2", "y2", "left", "top", "right", "bottom", "text", "extend", "style", "textcolor", "color", "bgcolor", "border_color"];
  const pick = (key) =>
    (context.plots?.[key]?.data?.[0]?.value || []).map((item) => {
      const row = {};
      for (const field of fields) if (item && item[field] !== undefined) row[field] = item[field];
      return row;
    });
  return { labels: pick("__labels__"), lines: pick("__lines__"), boxes: pick("__boxes__") };
}

async function runSnapshot(source, library) {
  const pine = new PineTS(new SyntheticForexProvider(), SYMBOL, CHART_TIMEFRAME, CHART_BARS);
  if (library) {
    pine.setImportResolver((path) => (String(path).endsWith("/LiquidityStructureEngineCore/1") ? library : null));
  }
  const context = await pine.run(source);
  assert.ok(context?.data?.close?.length > 0, "chart bars must be processed");
  return drawingSnapshot(context);
}

const canonical = await readFile(new URL("../pine/liquidity_structure_engine.pine", import.meta.url), "utf8");
const indicator = await readFile(new URL("../pine/liquidity_structure_engine_tradingview.pine", import.meta.url), "utf8");
const library = await readFile(
  new URL("../pine/liquidity_structure_engine_tradingview_core_library.pine", import.meta.url),
  "utf8",
);
assert.match(indicator, /^import \S+\/LiquidityStructureEngineCore\/1 as core$/m, "indicator must import the core library");
assert.match(library, /^library\("LiquidityStructureEngineCore", overlay=true\)$/m, "library declaration must match the import");

const canonicalSnapshot = await runSnapshot(canonical, null);
globalThis.gc?.();
const splitSnapshot = await runSnapshot(indicator, library);
assert.ok(canonicalSnapshot.labels.length > 0, "canonical run must draw labels for a meaningful comparison");
assert.deepEqual(splitSnapshot, canonicalSnapshot, "TradingView indicator + library must draw exactly what the canonical source draws");
console.log(
  `PASS: TradingView indicator + core library matched the canonical run exactly on ${CHART_BARS} synthetic ${CHART_TIMEFRAME}-minute bars (${splitSnapshot.labels.length} labels, ${splitSnapshot.lines.length} lines, ${splitSnapshot.boxes.length} boxes; coordinates, text, styles and colours).`,
);
console.log("LIMIT: PineTS equivalence only; native TradingView compilation of the library and indicator remains a release gate.");
