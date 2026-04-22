---
title: "From Jira to Agents: Rethinking the Operating System of Software Delivery"
source: "https://medium.com/@martin_rodek/from-jira-to-agents-rethinking-the-operating-system-of-software-delivery-528ac597f003"
author:
  - "[[Martin Rodek]]"
published: 2026-04-07
created: 2026-04-11
description: "Jira may be becoming a tax on software delivery as agents, Git workflows, and live reporting absorb more of the work it once managed."
tags:
  - "clippings"
---
![](https://miro.medium.com/v2/resize:fit:1364/format:webp/1*l0Kpt-VMq9Fc519sbKxs8Q.png)

Jira -> Agents — Rodek featuring OpenAI

This piece is intentionally provocative because the safer version of the argument now feels too polite.

Here is the thesis up front: Jira is increasingly a tax on software delivery, and in an agent-assisted engineering model I can see a credible future where it becomes unnecessary for many teams. That is a stronger claim than saying Jira is merely “no longer sufficient,” and I mean it. Jira was built for a world where the main bottleneck was coordinating human work through meetings, handoffs, sprint rituals, status updates, and management reporting. In that world, a central planning and tracking layer made sense. In the world now emerging, where agents can participate in planning, coding, testing, documentation, review preparation, and status publication, Jira often starts to look less like an operating system and more like a second administrative surface that engineering has to keep feeding.

That does not mean Jira has no remaining value. It means its costs are getting harder to ignore. Every time engineers have to restate work that already exists in code, pull requests, tests, evals, runbooks, and agent traces, the organization is paying a coordination tax. Every time status depends on a human remembering to update a ticket after the real evidence already changed elsewhere, the organization is creating drift. Every time the backlog layer becomes more trusted than the evidence layer, the organization is rewarding narrative over reality.

That is why I think this debate needs to get less polite. The question is no longer whether agents can help engineers move faster. The real question is whether the ticket-centric management layer is still worth its overhead once the systems that generate engineering truth are becoming more connected, more inspectable, and more automatable. My answer is increasingly no.

## What I Mean By “Operating System”

I am using “operating system of software delivery” as a practical metaphor, not a product category. I mean the collection of surfaces that actually govern how work enters the system, what context and permissions shape execution, what counts as completion, how current state is observed, and how truth is published outward to the rest of the organization.

That definition matters because many teams still act as if Jira is that operating system. In practice, it is usually only one layer in it. The real operating model already spans the repository, pull requests, CI, tests, evals, architecture notes, production telemetry, deployment controls, approvals, and reporting views. Jira often sits above that system as a management interface. The more those underlying systems become connected and machine-readable, the less obvious it is that the extra ticket-management layer is still pulling its weight.

## The Old Logic Behind Jira

Jira succeeded because it solved a real problem. Large software organizations needed a place to capture intent, assign ownership, sequence dependencies, and give leaders a visible planning surface. When the underlying delivery workflow was driven almost entirely by humans, that central coordination layer mattered a lot.

But it also succeeded because the supporting systems underneath it were less connected than they are becoming now. The repo knew about code. CI knew about builds. Monitoring knew about runtime behavior. Documents knew about decisions. None of those systems naturally composed into a live delivery picture, so Jira filled the gap.

That gap is starting to narrow. Once repositories, pull requests, CI, evals, automation, agent traces, and reporting layers can work together more directly, the value proposition changes. The same tool that once solved fragmentation can start to preserve it by forcing teams to maintain a second narrative about work that is already legible elsewhere. That is the core of the argument. Jira solved a fragmentation problem. It may now be preserving one.

## Why Jira Starts Feeling Like Friction

This is the part many engineering teams already feel, even when they do not say it so bluntly. Jira often adds manual inefficiency because it asks people to maintain an administrative model of work in parallel with the systems where the work is actually happening. The code changes in the repo. The review happens in the pull request. The evidence appears in tests, evals, and CI. The operational truth shows up in dashboards, incidents, and runbooks. Then someone has to go back and summarize that reality into ticket transitions, comments, fields, links, swimlanes, and reporting states.

The friction gets even harder to justify once agents can help draft and maintain the planning artifacts themselves. If an agent can turn a spec, a recurring request, or a detected gap into an epic, break that epic into stories, propose acceptance criteria, connect the work to the relevant code paths, and keep the surrounding context current as implementation evolves, then the value of a separate manually curated ticket layer starts to look much less obvious. At that point Jira is not just competing with Git as a place where work is tracked. It is competing with a workflow in which the planning artifacts are generated, refined, and kept current much closer to the evidence.

Sometimes that extra layer is justified. Often it is just institutional habit. Agents make this more obvious because they reduce the cost of updating the evidence-rich systems while making the manually maintained overlay look even slower by comparison. If an agent can inspect the codebase, propose a change, update tests, open a pull request, attach logs, summarize what happened, and publish evidence-backed status, the obvious question becomes: what exactly is Jira still doing that could not be handled by a better-connected Git-centric workflow and a reporting layer on top?

That question makes many organizations uncomfortable because it exposes how much of their delivery process is really clerical reconciliation.

## A Concrete Example

Take a simple cross-team work item: add role-based export controls to an internal reporting feature used by finance and support.

In a conventional Jira-centered workflow, the work is represented through an epic, one or more stories, acceptance notes, sprint assignment, status fields, linked dependencies, and a series of comments explaining what changed. Engineers still have to read the code, inspect the service boundaries, write and review the implementation, run tests, and coordinate rollout. Jira helps people keep track of that, but it also requires people to keep translating the real state of the work into ticket state.

Now imagine the same workflow in a more Git-centric, agent-assisted model. The work still has intent and ownership, but the center of execution moves closer to the repo. The agent reads the issue or spec, follows repo-native instructions, inspects the authorization paths, proposes a plan, updates the code, adds tests, opens a pull request, and leaves an execution trail. CI runs. Evals run where needed. Review happens against the code and the evidence. Reporting views update from repository and pipeline events.

Cross-project dependency reporting can work the same way. A shared service change, a dependent application pull request, an open blocking issue, and a missed validation gate can all be linked through repositories, issues, ownership metadata, CI signals, and generated dashboards so leaders see dependency state from live engineering events rather than from manually maintained ticket choreography.

In that second model, you may still choose to expose some of the state through a planning interface. The crucial point is that the planning interface no longer needs to be the place where engineering truth is manually maintained. It can become a projection of the evidence rather than the authority above it. That is the future I find more plausible and, frankly, more desirable.

## The Stronger Claim

The safe version of this argument says Jira is no longer sufficient. I think that is true, but it is too careful. The stronger version is this: for many engineering organizations, Jira is on the path from necessary coordination layer to optional reporting overlay, and in some cases to pure friction.

That is happening because the functions Jira historically bundled together are separating. Planning can live in lighter-weight issue systems, Git-native workflows, or generated views. Execution already lives in the repo, the pull request lifecycle, CI, tests, evals, and deployment systems. Cross-project dependency tracking can increasingly be modeled through linked work items, repos, service ownership metadata, generated status views, and reporting layers that read from actual engineering events rather than manual card movement. Leadership reporting can be generated from the same underlying evidence instead of hand-maintained in a parallel project-management surface.

Once those functions are unbundled, Jira starts looking less like infrastructure and more like legacy middleware for management visibility.

## Why Git-Centric Workflows Get More Interesting

I can absolutely see a future where Git, or more precisely the Git-adjacent ecosystem of repositories, pull requests, issues, CI, evaluations, automations, and dashboards, absorbs more of what Jira once mediated. That does not require Git alone to do everything. It requires the Git-centered workflow to become the place where engineering truth is created, linked, evaluated, and published.

In that model, ==issues or specs hold intent close to the code, pull requests hold implementation and review, tests and evals hold quality evidence, automation handles status transitions and notifications, service metadata and ownership models hold dependencies, and dashboards or portfolio views hold reporting.== The interesting question is not whether one vendor literally replaces Jira feature-for-feature. The interesting question is whether a Git-centered stack can remove enough manual reconciliation that Jira becomes economically hard to justify. I think that is where this is heading.

## What Agents Change

Agents matter here because they do not just write code. They make it cheaper to maintain the artifact layer around code.

Historically, one defense of Jira was that ==somebody had to keep the planning layer current because the evidence layer underneath was too fragmented to tell a coherent story.== Agents weaken that defense. They can update issue context, generate tests, summarize pull requests, maintain docs, publish change notes, connect related artifacts, and push structured status outward from the systems where the work actually happened.

That shifts the economic balance. The old model assumed humans were the integration layer across fragmented systems. The newer model increasingly allows software to do more of that integration. Once that happens, the remaining burden of ticket maintenance looks less like governance and more like duplicate data entry.

## The Case Against My Own Argument

There are still serious objections to this view, and some of them are valid. Large enterprises really do need cross-functional coordination surfaces. Non-code work really does matter. Finance, compliance, support, legal, and operations do not all live in pull requests. Many organizations also lack the discipline, automation, metadata quality, and reporting maturity required to replace Jira with a thinner projection layer today.

That means the transition will be uneven. Some teams are nowhere close to this model. Others are already drifting toward it without explicitly naming what is happening. So I am not arguing that every organization should delete Jira tomorrow. I am arguing that many teams should stop assuming Jira deserves to remain central by default. That is a very different claim, and I think it is the one worth debating.

## Where Jira Still Helps

Jira still helps when the organization genuinely needs a shared planning surface across many teams, many quarters, and many non-engineering stakeholders. It still helps when change governance is heavily process-bound, when dependency management is mostly organizational rather than technical, and when the company has not yet built trustworthy reporting from engineering evidence directly.

But those are reasons Jira may remain useful. They are not reasons it should remain sacred. A tool can remain useful while becoming less central. A layer can remain necessary in some environments while still representing unnecessary friction in others. The problem with many software-delivery conversations is that they treat continued usefulness as proof of architectural centrality. Those are not the same thing.

## What A Better Model Looks Like

A better model starts with a harder principle: engineering truth should be created once, as close as possible to the systems where the work actually happens, and projected outward from there.

That means intent, implementation, validation, review, and operational evidence should stay tightly linked. It means status should be derived where possible instead of manually narrated. It means cross-project dependency views should be built from live engineering metadata and linked artifacts rather than from a second hand-maintained layer whenever possible. It means leadership reporting should consume engineering evidence rather than asking engineers to recreate it administratively.

In practice, that leads toward a model where repositories and issues hold the primary engineering context, pull requests, tests, evals, and CI define progress and completion, agents maintain more of the connective tissue automatically, dashboards and reporting layers publish outward from live signals, and planning overlays exist only where they add real coordination value. That is not a no-process worldview. It is a lower-friction, lower-drift worldview.

## The Debate Worth Having

So yes, this paper reads more aggressive now because I think the safe version of the argument understates the real issue. Jira is not just becoming insufficient. In many environments it is becoming a source of friction, duplication, and false certainty.

I can see a future where Git-centered workflows, agent-maintained artifacts, live dependency models, and generated reporting make Jira irrelevant for large parts of engineering. Not every organization is there yet. Some may never get all the way there. But the direction is credible enough that treating Jira as untouchable infrastructure now seems harder to defend than questioning it.

The debate we should be having is not whether Jira can survive as a product. It probably can. The debate is whether engineering organizations still need a manually maintained ticket-centric operating layer at the center of delivery once the surrounding systems become better connected and more automated.

That is the operating-system question now.

## Selected References

- [Google Cloud: Architecture Decision Records overview](https://cloud.google.com/architecture/architecture-decision-records)
- [AWS: Operational Readiness Reviews](https://docs.aws.amazon.com/wellarchitected/latest/operational-readiness-reviews/wa-operational-readiness-reviews.html)
- [OpenAI: Evaluation best practices](https://platform.openai.com/docs/guides/evaluation-best-practices)
- [GitHub: About GitHub Copilot coding agent](https://docs.github.com/en/enterprise-cloud@latest/copilot/concepts/agents/coding-agent/about-coding-agent)
- [Atlassian: Auto-complete your backlog with Rovo Dev in Jira](https://www.atlassian.com/blog/announcements/rovo-dev-in-jira)
- [Linear: AI Agents](https://linear.app/docs/agents-in-linear)

[![Martin Rodek](https://miro.medium.com/v2/resize:fill:48:48/1*Wlojo0nAadQbu0h8bp20bQ.png)](https://medium.com/@martin_rodek?source=post_page---post_author_info--528ac597f003---------------------------------------)[Edit profile](https://medium.com/me/settings/account?source=post_page---post_author_info--528ac597f003---------------------------------------#profileInformation)

[23 following](https://medium.com/@martin_rodek/following?source=post_page---post_author_info--528ac597f003---------------------------------------)

Data & AI architect with 20+ years in financial services, spanning data platforms and applied AI. Building PromptLedger, an open-source prompt governance system[Edit profile](https://medium.com/me/settings/account?source=post_page---post_author_info--528ac597f003---------------------------------------#profileInformation)