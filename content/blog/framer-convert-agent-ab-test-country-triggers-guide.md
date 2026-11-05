title: Framer Convert + Agent: Run an A/B Test by Prompt and Add Country Triggers
keyword: framer convert a/b test
description: Framer's Agent can now create and analyze A/B tests and funnels in Convert and add country-based triggers. A step-by-step plan, limits and what is unconfirmed.
category: no-code
cover: us-KNQUEQwTCY4
cover_alt: Woman typing on a laptop whose screen shows pie and bar charts in an office, illustrating reviewing A/B test results for a Framer website
cover_credit: Photo by Apex Virtual Education on Unsplash
cover_source: https://unsplash.com/photos/woman-working-on-laptop-with-charts-and-graphs-KNQUEQwTCY4?utm_source=aiuseflow&utm_medium=referral
seo_title: Framer Convert Agent: A/B Tests and Country Triggers Guide
seo_description: Framer's Agent can create and analyze A/B tests and funnels in Convert and add country triggers. Step-by-step plan, limits and what is unconfirmed.
schema_type: Article
---
*Also available in Hindi: [यह लेख हिंदी में पढ़ें](/blog/hi-framer-convert-agent-ab-test-country-triggers-guide.html)*

**On 3 November 2026 [Framer](/t/framer.html) updated Convert, its add-on for A/B tests, funnels and on-page triggers. You can now ask the Framer Agent to create, edit and analyze funnels and A/B tests, or to add and edit triggers, and triggers can target visitors by country or region. This guide turns that short announcement into a practical plan: how a test works in Framer, how to use the Agent without handing it the verdict, and what we could not confirm. We have not run a test with the new Agent features, so treat our steps as a checklist to try.**

## What changed on 3 November

Framer's update post says the Agent can create, edit and analyze funnels and A/B tests, and add and edit triggers. It also adds country-based triggers: Framer's example shows a banner for an event in Barcelona to visitors in Spain. A day earlier, Framer's "Harness 2" post (2 November) said it rebuilt the Agent so it handles whole workflows in one program, using, in Framer's words, 2x fewer tool steps and 39% fewer cached input tokens per message, and that the same capabilities reach external agents through MCP. Those are vendor-reported numbers. Framer's post does not say whether the MCP route includes Convert, so we do not claim that. If you want background on MCP, see our [MCP explained](/blog/mcp-explained.html) guide.

## How a Framer A/B test works

![Six-step flow: write a hypothesis, ask the Agent to create the test, review variants, start and publish, read results, stop and replace control](/img/blog/framer-ab-test-agent-loop.svg)

These details come from Framer's A/B testing help article, which was last updated on 15 September 2026, before this update:

- Right-click a page and choose **New A/B Test**. You can have up to five variants in total.
- You need a conversion event, such as a link click, form submission or later page view, set by adding the same tracking ID to the link or form on every variant.
- Click **Start** and publish. Framer splits visitors evenly between variants.
- Framer reports conversion rate, lift and "Probability of Being Best". It can declare a winner when that passes 90% and enough data has been collected; otherwise the test can end as inconclusive.
- Do not edit variants while a test runs. Stop it, change them and start a new test.

## A safe way to use the Agent

The new feature saves setup time, but the decision is still yours. Our suggested routine:

1. **Write the hypothesis first**, for example "A shorter hero headline will raise sign-ups." Then prompt the Agent with that question rather than "improve my page".
2. **Review every variant yourself** for brand, wording and accessibility. Framer's announcement does not say the Agent checks any of that.
3. **Check the tracking ID** exists on the link or form in every variant before you start.
4. **Ask the Agent to analyze, then open the results yourself.** Look at the lift and the credibility bands before you put numbers in a client report.

## Know the limits before you start

![How to read a Framer test result: conversion rate, lift, probability of being best and credibility bands](/img/blog/framer-read-results.svg)

| Topic | What Framer says |
|---|---|
| Plan and billing | Convert is an add-on for Pro or Enterprise sites, billed by monthly analytics events (page views, tracked link clicks, tracked form submits) |
| Cookies | Tests work without cookies. An anonymous identifier resets daily, so conversions can only be measured within the same day |
| Duration | No fixed length; it depends on traffic, and Framer shows an estimate in days |
| Unconfirmed | Whether Agent work on tests uses AI credits, and which plans get country triggers; the update does not say |

Country triggers need care too. If a banner depends on a visitor's country, keep the page useful when the trigger does not fire, and test on a staging copy first. For site-builder comparisons, see [best AI website builders](/blog/best-ai-website-builders.html), and for design tools, [best AI UI design tools](/blog/best-ai-ui-design-tools.html).

## Sources

- [Convert Update, Framer Updates (3 Nov 2026)](https://www.framer.com/updates/convert-update)
- [Harness 2, Framer Updates (2 Nov 2026)](https://www.framer.com/updates/harness-2)
- [Run an A/B test on your Framer site, Framer Help](https://www.framer.com/help/articles/how-to-run-an-a-b-test-on-your-framer-site/)
- [Framer's Agent can now set up and read your A/B tests and funnels, The Only (3 Nov 2026)](https://theonly.bemosu.com/articles/framer-agent-convert-ab-tests-funnels/)
- [Ask Framer to split-test the page, then ask which half won, Art Direction Daily (3 Nov 2026)](https://artdirectiondaily.com/issues/2026-11-03-framer-split-test-which-half-won.html)

## FAQ

### Can the Framer Agent run an A/B test for me?
According to Framer's 3 November update, you can ask the Agent to create, edit and analyze funnels and A/B tests, and to add or edit triggers. Review the variants and results yourself.

### Is Convert free?
No. Framer's help center says Convert is an add-on for sites on the Pro or Enterprise plan, billed by monthly analytics events.

### What are country-based triggers?
They show an overlay to visitors based on their country or region. Framer's example is a banner for an event in Barcelona shown to visitors in Spain.

### When does Framer declare a winner?
Framer's help article says a variant can be declared a winner when its Probability of Being Best exceeds 90% and enough data has been collected.
