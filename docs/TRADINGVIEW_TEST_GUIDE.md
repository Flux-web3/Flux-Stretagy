# TradingView manual test guide

For the owner, testing by hand. Nothing here has been done on TradingView yet. Offline checks (Python tests, PineTS) pass, but they do **not** prove TradingView accepts the code.

Work in order and stop at the first compiler error. Send back the evidence listed for that step.

## Files

| Build | Library (compile first) | Indicator | Import version |
|---|---|---|---|
| **Main** | `pine/liquidity_structure_engine_tradingview_core_library.pine` | `pine/liquidity_structure_engine_tradingview.pine` | `/1` |
| **Fallback**, only if step 6 says so | `pine/liquidity_structure_engine_tradingview_fallback_core_library.pine` | `pine/liquidity_structure_engine_tradingview_fallback.pine` | `/2` |

Do not paste any other file from `pine/` into TradingView. In particular, `liquidity_structure_engine.pine` is known to exceed the size limit, `..._vela.pine` is for Vela, and `..._library_draft.pine` and `library_candidate_*.pine` are old experiments.

Never commit your TradingView username. Change it only inside TradingView.

## Step 1. Compile the main library, unpublished

1. Open a chart, then the Pine Editor. Create a **new** script and delete everything in it.
2. Paste the whole **main library** file. Its first line is `//@version=6`. The line starting `library(` must read `library("LiquidityStructureEngineCore", overlay=true)`, and the word `FALLBACK` must not appear.
3. Save it as `LMS Core Library MAIN`. Saving is private to your account and does not publish.
4. Click **Add to chart**. This compiles the script. Do **not** click Publish.

**Success:** no red error in the editor console. The library draws nothing, so an unchanged chart is normal. Yellow warnings are not failures, but copy them.

**Failure:** copy the full error text, including code (such as `CE10117`), line number and any token count. Go to step 6.

This step answers **R3**: `f_emit_double_leg_setup` has 106 parameters. TradingView documents no parameter limit, so only this compile can tell.

## Step 2. Decide about private publishing

An indicator can only import a *published* library, so the next step needs a publication. Before you do it, know that:

- A **private** publication is not in search or public feeds, but **anyone with the link can open it**. Do not share the link.
- Library source code is always open to anyone who can open the page.
- Private/public cannot be changed after publishing. Check it is **Private** before confirming.
- You can delete a private publication later.

If you are not comfortable with that, stop here and report step 1 only.

If you go ahead: with the main library still on the chart, choose **Publish script**, then **Private**, then publish. Write down the **version number** TradingView shows. For a first publication it should be 1.

## Step 3. Compile the main indicator

1. Create another **new** script. Paste the whole **main indicator** file.
2. Find line 5:

   ```
   import YOUR_TRADINGVIEW_USERNAME/LiquidityStructureEngineCore/1 as core
   ```

   Replace only `YOUR_TRADINGVIEW_USERNAME` with your exact TradingView username. If step 2 showed a version other than 1, change `/1` to that number. Change nothing else. (Line 3 also contains the placeholder, but it is a comment.)
3. Save as `LMS Indicator MAIN`. Open **EURUSD**, **15-minute**, then click **Add to chart**.

**Success:** no red error, and drawings appear on the chart under the name `LMS Engine`.

**If it fails:** an error about the import usually means a wrong username or version; fix that and retry. For any other error, copy the full text and go to step 6.

## Step 4. Check the known risks on the 15-minute chart

Use default settings unless told otherwise. If a red **!** appears by the indicator name, click it and copy the message.

| Risk | What to do | Pass | Fail |
|---|---|---|---|
| **R1** history buffer | Scroll left until no more bars load, then wait for the indicator to recalculate. Next start **Bar Replay** a few hundred bars back, press **Forward** about 20 times, then exit replay. Finally leave the chart open while at least two live 15-minute bars close. | No runtime error at any point | `The requested historical offset (X) is beyond the historical buffer's limit (Y)`, or any other runtime error |
| **R2** drawing limits | With default settings, count or estimate the labels. Then set **03 · Resource Limits → Maximum managed labels** to 280. | Clearly more than 50 labels at default, and more, older labels at 280 | Labels stop at about 50 and the setting makes no difference |
| **R3** 106 parameters | Already answered by steps 1 and 3 | Both compile | Error about arguments, parameters or token count |
| **R4** `request.security()` | In group **08A**, check slot 1 is on (240). In groups **09**, **10** and **11**, check HTF 1 (240) and HTF 2 (D) are on. Look for higher-timeframe levels, structure labels and FVG zones. Reload the page. | Compiles, HTF items appear, and historical ones are the same after reload | Compile error naming `request.security`, no HTF items at all, or historical items that move after reload |

R2 note: TradingView may remove the oldest drawings a little above or below a limit, so exact counts do not matter.

**Do not expect lower-timeframe entry signals.** "LTF scan armed" labels and "lower-timeframe structure confirmation" alerts will not appear in the current source, in any build. This is a known defect, not a TradingView problem (see `docs/DECISIONS.md`, ADR-043).

## Step 5. Check alerts

1. Open **Create alert**, choose `LMS Engine` as the condition, and check the list offers both **Any alert() function call** and named conditions such as *Internal bullish close BOS*.
2. Create one alert with **Any alert() function call** and one with *Internal bullish close BOS*. Use in-app notification only. Do not add a webhook or connect a broker.
3. Leave them running until something fires, or for a day. Note the alert time, message, and whether the matching event is on the chart. No alert in a quiet market is inconclusive, not a failure.
4. Delete both alerts when finished.

## Step 6. Fallback, only if needed

The fallback has the same features. It moves five functions back into the indicator, including the 106-parameter one.

| Problem | Action |
|---|---|
| R1 history error, or R3 parameter error | Use the fallback |
| R4 error naming `f_confirmed_htf_context` | Use the fallback |
| R4 error naming `f_confirmed_htf_bias`, or R2 failure | The fallback will **not** fix this. Stop and report |
| `CE10117` (too many tokens) in the **library** | Use the fallback; its library is smaller |
| `CE10117` in the **indicator** | Do **not** use the fallback; its indicator is larger. Stop and report |
| Anything else | Stop and report |

To switch without touching the main build:

1. Create a **new** script. Never paste over `LMS Core Library MAIN` or `LMS Indicator MAIN`.
2. Paste the **fallback library** file. Check `FALLBACK BUILD, library version 2` appears near the top. Save as `LMS Core Library FALLBACK`, then **Add to chart** to compile it.
3. If the main library **was published**: choose **Publish script → Update existing script**, select `LiquidityStructureEngineCore`, and publish. TradingView should number it **2**. Version 1 stays available, and `LMS Indicator MAIN` keeps using it because it imports `/1`.
   If the main library **was never published** (step 1 failed): publish the fallback as a new **Private** script after re-reading step 2. TradingView should number it **1**, not 2.
4. Create another **new** script and paste the **fallback indicator** file. On line 5 replace the username, and make the version match the number TradingView showed: `/2`, or `/1` if the main library was never published. Leave line 6 as it is.
5. Save as `LMS Indicator FALLBACK` and add it to the chart. It shows as `LMS Engine FALLBACK`. Remove the main indicator from the chart, then repeat steps 4 and 5.

The version numbers above assume no other library updates. If TradingView shows a different number, use the number it shows.

If you mix a library from one build with the indicator from the other, you should get a compile error about a missing function (`f_fallback_build_marker` or `f_emit_double_leg_setup`). Fix the version number or the pasted file; do not delete the line.

To go back, put `LMS Indicator MAIN` on the chart again. Nothing needs to be republished.

## Later: live scanner check (blocked for now)

Skip this until the ADR-043 fix is approved and new files are generated. Before that, it cannot show anything. It cannot be replaced by an offline test.

1. Use the regenerated indicator on EURUSD 15-minute with default settings and an **Any alert() function call** alert.
2. Watch a chart bar in which price returns to an open entry order block. Before that bar closes, no "LTF scan armed" label or confirmation alert should appear.
3. After it closes, screenshot any "LTF scan armed" label. On later bars, record each confirmation alert's time, scanner slot and parent setup number. Each should come at a bar close, once per slot and setup.
4. Reload the page and screenshot the same bars. The labels should be unchanged. Lower-timeframe history is limited, so note the date if older ones disappear.

## What to send back

- [ ] Which build (main or fallback) and the library version number TradingView showed.
- [ ] Step 1 and step 3: "compiled", or the **full** error text and line number. Copied text is better than a screenshot. Include warnings.
- [ ] Your TradingView plan, the symbol, and the date of the oldest bar loaded.
- [ ] Screenshots: the whole 15-minute chart with the indicator name visible; the oldest part of the chart with drawings; the chart with labels at 280; one HTF level or FVG zone.
- [ ] R1: "no error" or the exact message, and whether it came from scrolling, replay or a live bar.
- [ ] R2: roughly how many labels at 120 and at 280.
- [ ] R4: HTF items present or not, and the same or different after reload.
- [ ] Alerts: whether both kinds are listed, and the time and text of any that fired.

Hide your username and the private script link in anything you may share more widely.
