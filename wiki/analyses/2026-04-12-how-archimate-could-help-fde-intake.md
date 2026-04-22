---
title: How ArchiMate Could Help the FDE Intake Process
type: analysis
status: active
created: 2026-04-12
updated: 2026-04-12
source_count: 3
source_files:
  - ../sources/2026-03-10-the-need-for-human-in-the-loop-ai-driven-architecture.md
  - ../sources/2026-04-12-bny-fde-role-description.md
  - ../sources/2026-04-12-forward-deployed-playbook.md
related_pages:
  - ../concepts/human-in-the-loop-ai-architecture.md
  - ../concepts/forward-deployed-engineering.md
  - ../entities/bny.md
tags:
  - analysis
  - archimate
  - fde
  - intake
confidence: medium
---

# Question

How could ArchiMate help the creation of the FDE intake process?

## Answer

ArchiMate could help by giving the FDE intake process a shared, structured way to describe a candidate engagement before delivery starts.

That matters because FDE intake is not just a request queue. It is the point where BNY needs to decide:

- what business problem is actually being solved
- which stakeholders and owners are involved
- what capabilities, systems, data, and processes are affected
- where risk and control boundaries sit
- whether the engagement should be accepted, reframed, deferred, or rejected

ArchiMate helps by turning that early ambiguity into a common model rather than a loose collection of notes and opinions.

The practical benefits are:

1. It creates a common language across business, architecture, platform, and control teams.
Instead of every intake being described differently, ArchiMate gives a standard way to capture actors, processes, applications, data objects, interfaces, and dependencies.

2. It makes scope visible earlier.
An intake can be mapped as:
- business capability affected
- business process being changed
- application and data dependencies
- control and ownership boundaries
- handoff targets for day-2 ownership

That helps FDE distinguish a good lighthouse engagement from a vague or structurally blocked request.

3. It improves regulated-environment governance.
In a regulated enterprise, the intake process should surface risk, control points, and architecture implications early. ArchiMate can make those relationships visible without forcing teams to wait for a heavyweight document pack.

4. It helps define entry criteria.
A good FDE intake should answer questions like:
- Is there a real business sponsor?
- Is the target workflow clear enough?
- Are affected systems and data objects known?
- Is there a plausible owning team after handoff?
- Are the control and architecture implications understood well enough to begin?

ArchiMate can give those questions a consistent structure.

5. It supports reuse and pattern harvesting.
If multiple engagements are modeled consistently, the FDE team can compare them more easily, identify recurring delivery patterns, and feed those patterns back into platform design.

So the best use of ArchiMate here is not as a documentation burden. It is as a lightweight intake scaffold that helps FDE decide:

- what this engagement touches
- who needs to be involved
- what kind of delivery shape it has
- whether it is a good candidate for forward deployment

The danger would be using ArchiMate too heavily. If intake turns into a slow architecture exercise before any discovery begins, it defeats the purpose of FDE. The sweet spot is a minimal, repeatable modeling layer that sharpens discovery and governance without freezing momentum.

## Evidence used

- [[../sources/2026-03-10-the-need-for-human-in-the-loop-ai-driven-architecture]]
- [[../sources/2026-04-12-bny-fde-role-description]]
- [[../sources/2026-04-12-forward-deployed-playbook]]
- [[../concepts/human-in-the-loop-ai-architecture]]
- [[../concepts/forward-deployed-engineering]]

## Gaps and uncertainties

- The corpus does not yet define a concrete ArchiMate viewpoint or template for FDE intake.
- This answer is strongest as an operating-model interpretation, not a formal ArchiMate implementation guide.

## Follow-up questions

- What would a minimal ArchiMate-based FDE intake template actually include?
- Which ArchiMate viewpoints are most useful for intake versus handoff?
