# NFL shadow test: the gate, written before the first number

**Status: pre-registered, not started.** This file was committed before the model's first frozen
forecast. The commit that adds it is the timestamp: if any frozen forecast in the log predates
that commit, this test is void and says so. Nothing below gets edited after the first forecast;
a change is a new dated section at the bottom, with its reason, and the original wording stays.

## What is being tested

A baseline NFL model built on public data: team ratings, quarterback value above replacement,
rest, stadium wind and newly-out regulars. It prices two markets: the moneyline (chance the
home team wins) and the game total (chance the game goes over the market's line).

Each game gets up to two numbers, frozen to an append-only log and never edited:

- **open**: the first run of the week, after openers settle
- **final**: the first run within 4 hours of kickoff, after the inactive lists

Between open and final, only the model's named terms can move the number: the starting
quarterback, newly-out regulars, rest and forecast wind. A story read on game day is a note,
never an adjustment.

No money is placed on these numbers. This is a shadow test of the model, not of anyone's bets.

## What the backtest already says

Fit on 2020 to 2023 and scored on 2024 to Week 13 of 2026 (735 games), the model **loses to
the closing line** on every measure: moneyline log-loss 0.620 against the close's 0.602, total
error 10.42 points against 10.15. On totals, when the model is 3 or more points off the close,
the result lands on its side 42.8% of the time (173 games).

So the expected result of this test is a fail. It is pre-registered anyway, because a
backtest is one look at the past and a forward test with the bar set first is the only
version that can't be tuned after the fact.

## The bar

The test population is every **open-stage moneyline forecast** for a completed game from 2026
Week 14 on, regular season and playoffs, ties excluded. The open number is the primary test
because it stands longest before the close, which gives the market the most time to agree or
disagree with it. Final-stage numbers are reported beside it.

The model **passes**, and graduates from "second opinion" to a signal worth acting on, only if
all three hold once **N ≥ 200** open-stage forecasts with a market price at freeze time are
graded:

1. **Closing line value.** Among forecasts where the model disagreed with the no-vig market
   price at freeze time by at least 3 points of win probability, the closing no-vig price
   moved toward the model's side on average: mean signed move > 0, with the lower end of a
   95% bootstrap interval (resampled by game) above 0.
2. **Independent information.** In a logistic regression of the result on the logit of the
   market's freeze-time probability and the logit of the model's, the model's coefficient is
   positive with z ≥ 2. Same test as the MLB shadow test.
3. **Calibration holds.** Across all N forecasts the model's mean probability for the side it
   favored is within 3 points of how often that side won, and no 10-point probability band
   with 30 or more forecasts is off by more than 8 points.

Profit is not a criterion. Whether a side won is noise at this sample; whether the close moved
toward the model is not.

**If it fails:** the model stays what the backtest says it is, a calibrated second opinion and
a template, and is never described as an edge. Falling short is a finding, not a reason to
change the bar.

## Timeline

About 90 games remain in 2026 (Weeks 14 to 18 and the playoffs), so **N = 200 will not arrive
this season**; at about 16 games a week it should land around Week 8 of 2027. After the 2026
Super Bowl an **interim report** publishes everything graded so far, labelled interim, with no
pass or fail called.

## Secondary tests, reported but not gating

- **Totals.** Same closing-line measure on open-stage total forecasts (the line moving toward
  the model, or the price when the line holds). Expected to fail: no version of the totals
  model has shown an edge on the close.
- **Wind.** Found by looking at 2022 to 2026, not tested forward: when the stadium wind
  forecast at kickoff was 10 to 18 mph, the under beat the closing total in 61% of 202 games.
  From here on, every such game is logged and scored forward. Expect a dozen or so a season;
  no claim will be made from fewer than 60.

## Rules for the log

- Rows are append-only. A grade is computed from the frozen row, the final score and the close;
  no row is edited.
- A new model version is a new version string on every row it writes. Results are pooled
  across versions for the gate and broken out by version beside it. A version change is listed
  in the changelog below with its date and its out-of-sample backtest.
- A game with no closing price is voided and counted. Postponed games are voided.
- The close is the closing moneyline and total in the nflverse schedule data, with the margin
  removed. Its original source is not confirmed; that is a limit of this test.

## What gets published

The frozen log: game, stage, freeze time, model version, model probability, the no-vig market
probability at freeze time, and the result. The model's code stays in a private repo, as with
the MLB test. Raw sportsbook prices are not published.

## Changelog

- 2026-12-11: written, before the first frozen forecast. Model version at registration:
  v1.2.1.
