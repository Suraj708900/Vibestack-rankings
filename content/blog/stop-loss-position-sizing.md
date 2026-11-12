title: Stop-Loss and Position Sizing for Beginners: Risk Management With Worked Examples
keyword: stop loss and position sizing
secondary: position sizing formula, how much to risk per trade, stop loss kya hai, risk management for beginners, 1% rule trading, risk reward ratio
intent: informational
cluster: Trading education
pillar: /blog/how-to-trade-stock-market-with-ai.html
description: Stop-loss and position sizing explained with worked arithmetic: the position sizing formula, the 1% risk idea, gap risk, risk-reward and drawdown maths, using hypothetical numbers only.
category: ai-apis
cover: us-heiYgqp0Tsk
cover_alt: A desk with a calculator on a smartphone, a notebook and printed financial charts
cover_credit: Photo by Jakub Żerdzicki on Unsplash
cover_source: https://unsplash.com/photos/office-desk-with-smartphone-and-financial-charts-heiYgqp0Tsk?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: Stop-Loss and Position Sizing: Beginner Risk Management Maths
seo_description: Stop-loss and position sizing with worked examples: the sizing formula, risk per trade, gap risk, risk-reward and drawdown maths. Hypothetical numbers only.
date: 2026-10-25
published_at: 2026-10-25T20:45:00+05:30
author: Suraj Kumar
updated: 2026-11-12
updated_at: 2026-11-12T14:30:00+05:30
---
**Most beginners ask "what should I buy?" The better first question is "how much can I lose on this trade?"** Stop-loss and position sizing answer that question with simple arithmetic. They do not make a trade good or bad, and they cannot guarantee anything. What they do is put a rough ceiling on the damage one decision can do to your account.

Every number in this guide is **hypothetical**. The "stock" is an imaginary company we call Practice Co. at made-up prices, and the account is a virtual ₹1,00,000, the same starting balance used in our free [AI Trading Flow](/ai-trading-flow) simulator. Nothing here is a recommendation.

## What is a stop-loss? (stop loss kya hai)

A stop-loss is a price you decide **before** you enter a trade at which you will exit if the trade goes against you. Many brokers let you place it as a stop-loss order so it triggers automatically. [Investopedia's explainer on stop-loss orders](https://www.investopedia.com/terms/s/stop-lossorder.asp) covers the order types in detail.

Two things a stop-loss is **not**:

- **Not a guarantee.** If the price jumps past your stop (a "gap", for example overnight after news), a stop-loss market order fills at the next available price, which can be much worse.
- **Not a prediction.** It is your personal "I was wrong" line. Where you put it should come from your plan (for example, below a recent low you identified on the chart), not from a hope.

For a buy trade the stop-loss sits **below** your entry. For a short-sell practice trade it sits **above** your entry.

## What is position sizing?

Position sizing means choosing **how many shares** to buy so that, if your stop-loss is hit, you lose only the amount you decided in advance. Zerodha Varsity has a full chapter on [position sizing](https://zerodha.com/varsity/chapter/position-sizing/), and Investopedia's [position sizing page](https://www.investopedia.com/terms/p/positionsizing.asp) notes a common rule of thumb that many retail traders risk no more than 2% of their capital on any one trade.

That "1% or 2% rule" is a convention, not a law or a safe number. Smaller is more cautious. You decide your own number.

## The position sizing formula

You need three numbers:

1. **Account size**: the money in the account (virtual here).
2. **Risk per trade**: the maximum you accept losing if the stop-loss is hit, as a percentage of the account.
3. **Risk per share**: entry price minus stop-loss price (for a buy).

Then:

> **Shares = (Account size × Risk %) ÷ (Entry price − Stop-loss price)**

Round **down** to a whole number of shares.

## Worked example 1: the basic calculation

All numbers hypothetical.

- Account: ₹1,00,000 (virtual)
- Risk per trade: 1%, so the maximum planned loss is **₹1,000**
- Practice Co. entry price: ₹250
- Stop-loss: ₹240
- Risk per share: ₹250 − ₹240 = **₹10**

Shares = ₹1,000 ÷ ₹10 = **100 shares**

Position value = 100 × ₹250 = **₹25,000**, which is 25% of the account.

If the stop-loss fills exactly at ₹240, the loss is 100 × ₹10 = ₹1,000, which is 1% of the account (before brokerage, taxes and other charges).

Notice that you are putting ₹25,000 into the trade but only planning to risk ₹1,000. Beginners often mix up "how much I invest" with "how much I risk". They are different numbers.

## Worked example 2: a tighter stop means more shares

Same account, same 1% risk (₹1,000), same entry ₹250, but now the stop-loss is ₹245.

- Risk per share: ₹5
- Shares = ₹1,000 ÷ ₹5 = **200 shares**
- Position value = 200 × ₹250 = **₹50,000**, half the account

The planned loss is still ₹1,000, but the position is twice as big. A tighter stop is also more likely to be hit by normal price wiggles. That is why many traders also set a **maximum position size**.

## Worked example 3: adding a position size cap

Suppose your personal rule is "no single position above 20% of the account", which here is ₹20,000.

- At ₹250 per share, ₹20,000 buys at most 80 shares.
- The formula in example 2 said 200 shares, so the cap wins: **80 shares**.
- With the ₹245 stop, the planned risk is now 80 × ₹5 = **₹400**, below your ₹1,000 limit.

The rule of thumb: calculate shares from risk, then check the cap, and **take the smaller number**.

## Worked example 4: gap risk, when the stop does not save you

Back to example 1: 100 shares, entry ₹250, stop ₹240. Imagine bad news arrives overnight and the price opens at ₹230.

- Your stop-loss order triggers, but the next available price is about ₹230.
- Loss = 100 × (₹250 − ₹230) = **₹2,000**, twice what you planned.

Investopedia's position sizing page specifically warns that you can lose more than your intended risk if a price gaps beyond your stop. This is one reason cautious traders keep risk per trade small: even a doubled loss stays survivable.

## Worked example 5: risk-reward and break-even win rate

Say your plan for Practice Co. (entry ₹250, stop ₹240) also has a target of ₹270.

- Risk per share: ₹10
- Potential reward per share: ₹20
- Risk-reward ratio: **1:2**

What fraction of trades would need to work just to break even, ignoring costs? With reward R and risk 1, the break-even win rate is 1 ÷ (1 + R).

- At 1:2, break-even = 1 ÷ 3 ≈ **33%**
- At 1:1, break-even = **50%**

This is arithmetic, not a promise. Real targets are not always reached, and costs push the break-even rate higher.

## Worked example 6: why big risk per trade gets dangerous fast

Losing streaks happen. Here is what ten losses in a row would do to a ₹1,00,000 virtual account if each loss is a fixed percentage of the remaining balance:

| Risk per trade | Balance after 10 straight losses | Total drawdown |
|---|---|---|
| 1% | about ₹90,440 | about 9.6% |
| 2% | about ₹81,700 | about 18.3% |
| 10% | about ₹34,870 | about 65.1% |

And recovery is harder than the fall:

| Drawdown | Gain needed just to get back |
|---|---|
| 10% | about 11.1% |
| 25% | about 33.3% |
| 50% | 100% |

These tables are pure maths on hypothetical numbers. They show why protecting the account comes before thinking about returns.

## A simple pre-trade risk checklist

Before every practice trade, write down:

1. **Why** you are entering (one line).
2. **Entry price** and **stop-loss price**, and why the stop is there.
3. **Risk %** of the account you accept (for example 1%).
4. **Shares** from the formula, then checked against your **maximum position size**.
5. **Target** and the risk-reward ratio.
6. **What would make you skip** the trade (for example, results day tomorrow, which raises gap risk).

AI Trading Flow builds this into its flow: **Research → Plan → Size → Place → Review**. In the Plan and Size steps you enter a stop-loss and quantity, and the rule-based AI Coach flags things like a missing stop-loss, a plan that risks more than 2% of your virtual equity, or a reward-to-risk below 1:1. It comments on your own trade only; it never predicts prices.

## Common stop-loss and sizing mistakes

- **No stop-loss at all**, or a "mental stop" that is never followed.
- **Moving the stop further away** when the price gets close to it.
- **Sizing by feel** ("I'll buy 500 shares") instead of by the formula.
- **Averaging down** on a losing trade, which quietly increases risk.
- **Forgetting costs.** SEBI's [September 2024 F&O study](https://www.sebi.gov.in/reports-and-statistics/research/sep-2024/study-analysis-of-profits-and-losses-in-the-equity-derivatives-segment-fy22-fy24-_86905.html) found individuals spent more than ₹50,000 crore on transaction costs in F&O over FY22 to FY24.
- **Using leverage you do not understand.** Futures and options can move far faster than the cash market.

Our article on [beginner stock trading mistakes](/blog/stock-trading-mistakes-beginners.html) goes deeper into these habits.

## Practising risk management safely

The best place to make sizing mistakes is somewhere they cost nothing. Use a simulator, keep a journal, and review every trade against your checklist. If you are new to virtual trading, start with our guide on [paper trading in India](/blog/paper-trading-india.html). For chart levels used to place stops, see [how to read candlestick charts](/blog/how-to-read-candlestick-charts.html). For a broader view of where AI fits, read [how to trade the stock market with AI](/blog/how-to-trade-stock-market-with-ai.html).

<div class="card" style="border-left:4px solid #22c55e;padding:12px 16px;margin:1.5em 0"><p><strong>Practise the maths:</strong> open <a href="/ai-trading-flow">AI Trading Flow</a>, set a stop-loss and size a position on a fictional stock with a virtual ₹1,00,000, then let the AI Coach review your plan. Simulated prices only, no real money.</p></div>

## Sources

- [Investopedia: Position Sizing in Investing](https://www.investopedia.com/terms/p/positionsizing.asp)
- [Investopedia: Stop-Loss Orders](https://www.investopedia.com/terms/s/stop-lossorder.asp)
- [Zerodha Varsity: Position Sizing](https://zerodha.com/varsity/chapter/position-sizing/)
- [SEBI study: profits and losses in equity derivatives, FY22 to FY24 (Sep 2024)](https://www.sebi.gov.in/reports-and-statistics/research/sep-2024/study-analysis-of-profits-and-losses-in-the-equity-derivatives-segment-fy22-fy24-_86905.html)
- [SEBI investor education portal](https://investor.sebi.gov.in/)

**Related reading:** [ChatGPT for Stock Research: Safe Prompts + Checklist](/blog/chatgpt-for-stock-research.html).

## FAQ

### What is the position sizing formula?

Shares = (Account size × Risk %) ÷ (Entry price − Stop-loss price), rounded down. For example, with a hypothetical ₹1,00,000 account, 1% risk, entry ₹250 and stop ₹240, that is ₹1,000 ÷ ₹10 = 100 shares.

### How much should a beginner risk per trade?

There is no official number. A common rule of thumb is no more than 1% to 2% of the account on any one trade. Smaller is more cautious, and it is your own decision.

### Does a stop-loss guarantee my maximum loss?

No. If the price gaps past your stop-loss, for example overnight after news, the order can fill at a much worse price, so the loss can be larger than planned.

### What is a good risk-reward ratio?

There is no universally good ratio. A 1:2 risk-reward means you need to be right about one trade in three to break even before costs; a 1:1 ratio needs about half. Costs and missed targets change the real result.

### Should I move my stop-loss if the price gets close?

Moving a stop further away to avoid a loss is a common beginner mistake because it increases your risk after the fact. Decide the stop before entering and review the trade afterwards.

### Can I practise position sizing without real money?

Yes. AI Trading Flow gives you a virtual ₹1,00,000 and simulated prices on fictional companies, and its AI Coach flags missing stop-losses and plans that risk more than 2% of virtual equity.
