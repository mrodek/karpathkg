---
title: "Designing AI Systems with Judgment: When to Stay Deterministic and When to Go Agentic"
source: "https://medium.com/@martin_rodek/designing-ai-systems-with-judgment-when-to-stay-deterministic-and-when-to-go-agentic-597d2922bcfb"
author:
  - "[[Martin Rodek]]"
published: 2026-02-04
created: 2026-04-11
description: "Explore how to design AI systems that go beyond automation—blending deterministic structure with agentic judgment. Learn when goal-directed behavior matters in investment workflows like signal filtering and portfolio rebalancing."
tags:
  - "clippings"
---
## A pragmatic lens on agentic AI for investment management

![](https://miro.medium.com/v2/resize:fit:1400/format:webp/1*_aYKgxGMe-qYavFKjq8M4g.png)

Goal Based Workflows’26: Rodek (featuring OpenAI)

I recently had an agentic AI design interview. We spent about thirty minutes at a whiteboard, sketching out a workflow that mixed deterministic decision gates, a few probabilistic calls (think XGBoost-style classifiers), and some content generation that got handed off to a foundation model. It all felt reasonable.

When we wrapped up, the interviewer asked a question that caught me flat-footed.

“So what makes this *agentic*?”

I fumbled. Not because I hadn’t thought about it before, but because I hadn’t been forced to draw the line out loud. I walked away realizing I’d described *how* the system worked, not *why* it deserved that label.

This is the answer I wish I’d given.

A lot of what gets called “agentic AI” today is really just automation with better language models. YAML with vibes. Using investment management as an example, that distinction matters more than people like to admit.

## Deterministic workflows, they still have a home

Let’s start with the unglamorous stuff.

Deterministic workflows have their place. If a system follows a predefined sequence, evaluates known conditions, and has no discretion over what to do next, it’s deterministic, even if it calls an LLM midstream. That’s not a weakness. For many processes, especially ones tied to compliance or simple alerts, that’s often the right choice.

A common example might look like this: on a fixed schedule, pull earnings transcripts, classify them with a fine-tuned model, flag anything that exceeds a sentiment threshold, and alert an analyst. Done. It’s predictable, explainable, and auditable which is critical in regulated domains like finance.

But here’s the line to watch: just because a workflow runs reliably doesn’t mean it’s making sound investment judgments.

Take portfolio rebalancing. On paper, it seems like a perfect candidate for deterministic logic: check weights, compare to targets, trade if drift exceeds a threshold. But that only works in theory, or in the narrow world of retail robo-advisors and benchmark-hugging ETFs.

In practice, rebalancing is anything but mechanical:

- What if volatility just spiked and rebalancing increases downside risk?
- What if transaction costs are unusually high this week?
- What if two signals conflict? One says “buy,” the other says “wait”?

A fixed rule can’t navigate those questions. That’s where determinism breaks down, and where judgment needs to take over.

So, here’s the better framing: deterministic workflows are stable scaffolding. But core investment actions, rebalancing, thesis revision, conviction scoring all require systems that can weigh tradeoffs, defer decisions, and adapt based on context and memory. That means giving the system more discretion and therefore, more responsibility. Which leads to the real question:

*Where in your stack does judgment matter most, and who (or what) should be responsible for it?*

## What actually makes a system agentic

The line gets crossed when you introduce discretion under uncertainty.

An agent isn’t step-directed; it’s goal-directed. Instead of “run A, then B, then C,” the system operates toward something like maintaining an accurate and current investment thesis. That framing allows it to decide which data sources matter *right now*, whether new information adds signal, and when it’s worth acting at all.

Once a system can choose to wait, gather more evidence, down-rank a weak signal, or escalate based on context rather than thresholds, you’re no longer describing a workflow. You’re describing judgment.

That judgment shows up in degrees, not gates. One signal weakens assumption two but strengthens assumption four. The net impact is modest. Another arrives later and tips the balance. At that point, the interesting logic isn’t in if/else blocks anymore.

## Memory, adaptation, and explanation (the parts people underestimate)

Agentic behavior depends on memory that actually matters: how often similar signals turned out to be noise, how an analyst tends to react, how sensitive the firm is to false positives, how frequently an assumption has been questioned before.

That context lets the system adapt. Maybe it lowers severity because this pattern has burned the team twice already. Maybe it temporarily increases monitoring during earnings season. A deterministic workflow can only do that if you predicted it ahead of time; an agent can respond.

What makes this viable in investment management is that agents don’t just act, they explain. The output isn’t just an alert. It’s a justification: why something was escalated, deferred, or ignored. Without that, governance falls apart quickly.

## A simple litmus test (and a realistic recommendation)

Here’s the heuristic to remember: Can you fully describe the system as a flowchart without it becoming absurdly complex? If yes, it’s a workflow. If no, if the core logic lives in prompts, memory, and reasoning, it’s agentic.

Neither is inherently better.

Most firms should start deterministic, add LLMs inside individual steps where interpretation helps, and introduce agentic discretion only where it clearly pays for itself. “Agentic” isn’t a badge of maturity; it’s a design tradeoff. You gain flexibility, but you also take on opacity and a heavier governance burden.

In investment management, the first place that tradeoff makes sense isn’t trading. It’s deciding what’s worth paying attention to. Filtering noise. Remembering context humans forget. Knowing when *not* to act.

That’s not flashy. But it’s realistic. And it’s where judgment, not automation actually belongs.

***I also share lighter, more time-sensitive research notes in my newsletter,*** [***The Research Gap — Field Notes***](https://www.linkedin.com/build-relation/newsletter-follow?entityUrn=7430246292540272641)***. Subscribe on*** [***LinkedIn***](https://www.linkedin.com/build-relation/newsletter-follow?entityUrn=7430246292540272641)