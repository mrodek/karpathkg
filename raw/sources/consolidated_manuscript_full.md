# From Pilot to Production: The Forward Deployed Playbook for Enterprise AI

Consolidated manuscript assembled from the latest chapter drafts currently available in the repository, including Appendix I.

## Contents

- Chapter 1
- Chapter 2
- Chapter 3
- Chapter 4
- Chapter 5
- Chapter 6
- Chapter 7
- Chapter 8
- Chapter 9
- Chapter 10
- Chapter 11
- Chapter 12
- Chapter 13
- Chapter 14
- Chapter 15
- Chapter 16
- Appendix I

<div style="page-break-after: always;"></div>

# Chapter 1

## The Last-Mile Failure of AI Transformation

Enterprise AI has not suffered from a shortage of ambition. Large firms have spent the last several years building strategies, launching centers of excellence, investing in model experimentation, expanding platform capabilities, and creating governance structures to manage risk and control concerns. In most major institutions, the debate about whether AI matters is already settled. What remains unsettled is why so much visible activity still fails to produce durable operating results. The gap between ambition and outcomes is not a side issue. It is becoming one of the defining weaknesses of modern enterprise transformation.

The easiest explanation is that the technology is still maturing, the data is not ready enough, or risk and compliance requirements make deployment slower than executives want. Those explanations are not false, but they are not sufficient. The more important problem is structural. Enterprise AI initiatives often struggle not because firms lack strategy, models, or intent, but because they cannot reliably carry value across the last mile, from technical capability into workflow change, adoption, and measurable business effect. That last mile is where promising programs lose force.

Current industry evidence supports that diagnosis. McKinsey's 2025 State of AI survey reports broad AI use across organizations, yet only a minority of respondents say generative AI is producing meaningful enterprise-level EBIT impact.^[SRC-001] The strongest differentiators are not simply access to models or experimentation volume. They include workflow redesign, KPI discipline, governance ownership, and dedicated adoption mechanisms.^[SRC-001] That should change how leaders frame the problem. Many firms do not have an AI activity problem. They have a value-conversion problem.

Most executives have seen some version of this pattern already. A sponsor funds a use case with clear strategic appeal. A platform team provides capability. Architecture defines a viable technical path. Risk and control functions raise reasonable concerns that must be worked through before deployment. Delivery teams try to absorb the work into an already crowded roadmap. Users are told that a better tool is coming. Months later, the organization can still point to pilots, working sessions, architecture diagrams, and steering meetings, yet it cannot point with equal confidence to changed workflows, lower cost, higher revenue, improved cycle time, or measurable risk reduction. The initiative has motion, but it does not yet have consequence.

One reason this is so damaging is that many AI initiatives do not fail in a dramatic or visible way. They survive. They remain active enough to keep appearing in updates and committee discussions, but not decisive enough to alter the economics of the business. Delay consumes leadership attention. Sponsors lose confidence. Teams duplicate work while waiting for decisions, approvals, or integration paths. Local workarounds emerge because the formal path is too slow or too ambiguous. Over time, the institution pays a less visible price than outright project failure. It starts to lose confidence in its own ability to convert transformation intent into operating reality.

This distinction between platform maturity and adoption success is central to the chapter. Firms can invest heavily in modern infrastructure, model tooling, reusable components, cloud environments, and approved patterns, yet still fail to create meaningful change in day-to-day execution. OECD work makes the point indirectly but clearly by emphasizing that AI benefits depend on complementary assets such as management quality, workforce capability, leadership, and organizational readiness.^[SRC-003] Technical capability is therefore necessary, but not sufficient. A platform can exist without being operationally absorbed. A tool can be available without becoming habitual. A pattern can be approved without being used at scale. Capability presence is not the same thing as value realization.

The same lesson appears in platform adoption itself. Even platform-oriented implementation guidance acknowledges that rollout and adoption are separate problems requiring sponsorship, governance, metrics, onboarding, and behavior change.^[SRC-008] That matters because enterprises often treat capability creation as the hard work and adoption as the softer downstream concern. In reality, adoption is where value is either captured or lost. When leaders assume that a new platform or shared capability will naturally pull users into a better future, they mistake technical readiness for organizational readiness.

The problem becomes sharper inside large and highly matrixed operating models. Responsibility is distributed across many rational actors, each with a legitimate mandate. Business leaders own outcomes. Platform teams own shared capability. Architecture owns standards and integration posture. Risk, compliance, and control functions own safety and regulatory obligations. Delivery teams own execution against live constraints. Data teams own pipelines, lineage, and quality concerns. Procurement, legal, and third-party management may shape what can be acquired, integrated, or deployed. No single group is necessarily behaving irrationally. The problem is that locally rational ownership does not automatically produce coherent end-to-end execution.

That is where last-mile failure tends to live. It sits in the seams between functions rather than within any single function. The business assumes the platform organization will make the solution real. The platform organization assumes adoption belongs to the business. Architecture assumes intended patterns will be carried through delivery. Delivery teams assume sponsor priorities will remain stable long enough to complete the work. Control functions assume accountability is clearer than it is. As the initiative crosses queues, approval paths, and funding constraints, value begins to dissipate. By the time the work is ready to land, scope has drifted, urgency has faded, or the organization has normalized delay as the cost of doing business.

That normalization is one of the most damaging habits in enterprise transformation because it encourages leaders to explain poor outcomes in the language of complexity rather than design. Innovation is slow because the firm is large. Adoption is hard because the environment is regulated. Production takes time because controls are necessary. Some of that is true, but some of it is simply unmanaged coordination cost. A meaningful share of AI underperformance comes from operating models that were not designed to move new capability through the final distance between technical possibility and practical use.

Regulated institutions feel this more acutely because the coordination burden is both real and layered. Financial services firms, for example, are not managing technology complexity alone. They are also managing model risk expectations, accountability requirements, third-party concentration risk, legacy process dependencies, and multiple forms of control oversight. FCA and Bank of England work in this area reflects the same underlying pattern. AI use is growing, named accountability exists in many firms, and governance arrangements are present, yet deployment constraints, monitoring challenges, and uneven understanding of deployed AI remain material concerns.^[SRC-007] The point is not that such institutions are too cautious. The point is that safe deployment depends on a more demanding coordination environment, which makes execution weakness more costly.

This chapter is not arguing that every large-firm operating model is broken or that every AI initiative is doomed. It is making a narrower and more practical claim. When an institution cannot align capability, accountability, adoption, and execution around a live use case, transformation stalls regardless of how compelling the strategy may be. NIST's AI Risk Management Framework is useful here because it treats AI as a socio-technical domain shaped not only by technical components, but also by human behavior, governance practice, institutional culture, and deployment context.^[SRC-004] NIST's own explanatory material makes the point even more directly by linking trustworthy AI to organizational practice and culture change, not just model controls.^[SRC-006] Once that framing is taken seriously, enterprise disappointment becomes much easier to explain.

The problem is structural.

That statement is the hinge for the rest of the book. It does not mean technology is unimportant. It means technology is insufficient. It does not mean platforms do not matter. It means platforms do not land themselves. It does not mean governance should be weakened. It means governance without an execution model leaves the last mile exposed. If leaders diagnose the problem incorrectly, they will fund the wrong remedies. They will buy better models, build more platform, modernize more data, or hire more specialists while still failing to resolve the gap between capability and realized value.

It is helpful to make that gap operational. A leadership team can usually tell whether an initiative has momentum, but it often struggles to tell whether the initiative is producing value. The distinction matters enough that it is worth stating explicitly.

### Motion Metrics Versus Value Metrics

Signals of motion:

- number of pilots launched
- number of models in test
- number of working groups or steering meetings
- number of platform capabilities released
- number of teams expressing interest

Signals of value:

- workflow step reduction
- time-to-decision reduction
- adoption depth in the target user population
- measurable cost avoided or revenue enabled
- cycle-time improvement in a live process
- reduction in manual review effort or exception load

Large firms often over-report the first category and under-govern the second. That imbalance creates the illusion of progress even when the enterprise has not crossed the threshold into real operating change.

A simple example makes the pattern clearer. Imagine a high-profile AI initiative in operations or risk review. The sponsor is engaged, the technical team produces a workable model, and the platform can host the solution. Early demos look strong. Yet production readiness is delayed for reasons that are only partly technical. Workflow ownership is unclear, but the deeper problem is that the organization has not built enough trust to change live behavior. Control partners are not convinced that exception paths, accountability, and escalation mechanisms are robust under real operating pressure. Delivery teams may have the technical capability to continue building, but still lack experience taking this class of AI-enabled change into production inside a tightly governed environment. At the same time, institutional resistance pulls people back toward familiar processes, familiar controls, and familiar decision paths. Six months later, the initiative is still discussed as strategically important, but front-line work continues largely unchanged. No major technical failure has occurred. The failure is in the inability to align execution around the final mile of adoption.

In some cases, the organization is not merely hesitating to adopt a good new workflow. It is reacting to the fact that what has been built only automates a process that was already fragmented, exception-heavy, or poorly designed. The technical layer may improve speed at one step, but if the broader process has not been rethought end to end, the institution experiences the change as local optimization rather than true transformation. That is one reason workflow redesign matters so much. AI rarely creates durable value by sitting on top of a broken operating path and accelerating it.

The same pattern can appear in developer-facing initiatives. A platform team builds a shared capability that is technically sound and strategically sensible. Documentation exists. Leadership is supportive. Yet usage remains shallow because the platform does not eliminate enough of the underlying developer-experience inefficiencies to justify a behavioral shift. Teams retain local workarounds, migration creates a split operating model, and the new path introduces more friction than relief in the near term. In that situation, the platform is real, but its value is still hypothetical, and adoption can increase complexity rather than reduce it.

There are usually early signs when an organization is entering this failure pattern. Executive enthusiasm is high, but workflow change remains vague. Platform investment is visible, but usage depth is shallow. Multiple groups are accountable, but no one owns the outcome from end to end. Pilots continue without a credible production path. Success is described in technical terms rather than operating or economic terms. Teams depend on repeated escalation to move ordinary delivery decisions. When those symptoms repeat, the issue is no longer local. It is structural, and a structural problem does not yield to another isolated project.

What is missing is a delivery model that can concentrate force precisely where enterprise complexity is greatest and value is most vulnerable. That is the opening for Forward Deployed Engineering. The chapters that follow will define that model, show where it should be applied, explain how engagements should run, describe how value should be proven, and show how the capability can evolve from targeted intervention into institutional muscle. None of that will make sense unless this opening diagnosis is accepted. Enterprise AI does not mainly fail because firms lack ideas, tools, or ambition. It fails because too many organizations still do not know how to carry AI across the last mile and make it land in production, in workflow, and in value.

<div style="page-break-after: always;"></div>

# Chapter 2

## Why Forward Deployed Engineering Exists

If the failure described in Chapter 1 is structural, the response cannot be rhetorical. It cannot be another steering forum, another transformation memo, or another broad demand for improved collaboration. Structural problems require structural responses. Forward Deployed Engineering exists because the institution needs a mechanism that can intervene precisely where platform capability, business urgency, and execution friction collide. Without such a mechanism, the enterprise falls back on diffuse coordination across groups whose individual mandates are valid, but whose combined motion is often too slow, too fragmented, or too politically constrained to produce timely outcomes.

The simplest way to define FDE is this: it is a forward-deployed, outcome-aligned execution capability that concentrates the right mix of technical, architectural, delivery, and organizational force at the point where value is getting stuck. That is the base definition. It explains why FDE is not just another forum for coordination and not just another static org chart answer.

In an AI-native enterprise, however, the role becomes more specific than that. FDE does not only bridge business urgency and technical execution. It also brings deep familiarity with how AI and machine-learning solutions are actually built, shipped, and improved in production, along with a close working relationship to the enterprise AI platform team. That matters because many domain teams may contain strong operators, capable engineers, and people with excellent judgment, but still lack the specialized AI-native implementation skill and platform connection needed to translate workflow friction into reusable platform-enabled solutions.

That distinction changes how the model should be understood. FDE is not simply embedded in the domain. It is also tightly coupled to the platform. In practice, the forward-deployed team becomes a broker between live domain demand and platform evolution, funneling user feedback, recurring implementation gaps, and missing reusable capabilities back to the AI platform team and, when necessary, contributing directly to the platform itself. That feedback loop is one of the reasons the model creates compounding value rather than just local delivery acceleration.

That domain alignment is not a minor detail. In an enterprise services business, value rarely lives inside one isolated project. What matters is not only whether a specific engagement lands, but whether the people closest to execution are learning enough about the domain, the adjacent workflows, the operational constraints, and the recurring friction points to create compounding value over time. A forward-deployed model becomes more powerful when learning does not reset every time the work shifts. That is one reason FDE cannot be described only as a temporary intervention capability. It is a deployment model whose intensity changes over time, but whose relevance is tied to customer outcomes, growing domain expertise, and a feedback loop into the platform that makes later delivery easier.

This also explains why the problem persists even in well-staffed institutions. The issue is not a lack of intelligent roles or good intentions. It is that the work stalls in the gap between them, while no one function is designed to combine domain execution, AI-native solution judgment, live workflow redesign, institutional trust-building, and platform feedback in one embedded motion at the moment where the enterprise is losing time and value.

This is the mistake many firms make when they first confront the bottleneck. They identify a persistent execution problem and ask existing organizations to collaborate harder, coordinate more often, or absorb the responsibility into their current charters. The instinct is understandable, but it often fails because diffuse accountability is one of the underlying causes of the problem. Asking the same groups to solve the problem through better intentions rarely removes the bottleneck. It more often adds meetings, dependencies, and decision delay.

Organizational-design literature points in the same direction. Team Topologies frames team design around flow of value rather than static structure and distinguishes between stream-aligned, platform, and enabling roles.^[SRC-009] That distinction is useful because it suggests that not every execution problem is solved by moving ownership into a new box on the org chart. Some problems are solved by providing concentrated enabling capacity at the point where another team is blocked. The same body of work also argues that enabling support should be facilitative and should avoid becoming an unthinking permanent transfer of ownership.^[SRC-010] That logic is highly relevant to FDE. The goal is not to create an immortal intervention layer, but neither is it to impose an artificial disengagement model that abandons customer outcomes too early. The goal is to deploy concentrated capability where the flow of value is being obstructed and to stay aligned for as long as that alignment materially improves the chance of success.

The natural objection follows quickly. Why should the institution create or deploy another capability at all? The answer is that enterprise execution often fails at the exact point where several valid concerns must move together under live conditions and no existing structure is empowered to carry the whole burden. PMI's work on PMO and change integration is useful because it shows how organizations can strengthen reporting, coordination, and change management while still leaving the real implementation seam unresolved.^[SRC-014] FDE exists for that seam. It is the capability that stays close enough to the customer problem to do what is necessary to make the work useful, even when that reveals that the platform is incomplete, the architecture is too rigid, or the surrounding organization is moving too slowly.

What Makes FDE Distinct

- It combines technical depth with workflow proximity.
- It combines soft skill, delivery judgment, and domain fluency with deep AI/ML-native solution-building capability.
- It is embedded close enough to the work to see where value is actually getting stuck.
- It carries enough delivery pressure to move from analysis into shipment.
- It has the architectural judgment to make pragmatic tradeoffs under live constraints.
- It maintains a tight working relationship with the AI platform team rather than treating the platform as a distant dependency.
- It brokers feedback, missing capabilities, and reusable patterns from live engagements back into the platform roadmap.
- It can contribute directly to the platform when the work exposes gaps that must be closed for the domain to succeed.
- It can build trust across business, platform, delivery, and control functions.
- It is flexibly deployed and outcome-oriented rather than static and diffuse.
- It stays aligned long enough for domain knowledge to compound across related work.
- It exists to clear bottlenecks and sustain outcomes, not to create a new standing bureaucracy.

That list is the positive case for the model. FDE is not uniquely valuable because it is composed of smarter people or because it works harder than existing functions. It is uniquely valuable when the institution needs all of those qualities to move together in one place and with enough continuity to carry outcomes through changing project conditions. The bottleneck is usually mixed. It is not purely technical, purely organizational, or purely behavioral. It sits at the intersection of implementation, adoption, decision rights, institutional trust, workflow redesign, domain understanding, and platform enablement. FDE works because it concentrates the same capability mix that the bottleneck itself demands and keeps it close enough to the work for learning to compound instead of resetting every time the initiative shifts shape.

FDE should not be framed as a rival function, but neither should it be reduced to a polite coordination layer. Its purpose is to make the customer successful under real conditions. That means it will sometimes expose where the platform is incomplete, where architecture has optimized for elegance over use, or where the surrounding organization cannot move quickly enough to close the gap. A mature institution should not experience that as a political problem to be smoothed over. It should experience it as valuable signal from the point where the work meets reality.

This is where the language of force concentration remains useful, but only with the right nuance. A firm may not need a permanent additional organization to own every transformation problem, but it may need a highly credible embedded capability that can bring technical judgment, architectural pragmatism, delivery orchestration, workflow sensitivity, sponsor-facing credibility, and AI-platform fluency to a specific bottleneck and remain aligned as the work evolves. Concentrated intervention matters because the enterprise often does not fail for lack of intelligence. It fails because too many necessary capabilities are scattered across too many groups, each operating with partial context, partial authority, and partial incentives. In practice, an FDE may move from project to project while still maintaining enough continuity with earlier work to protect customer success, preserve domain understanding, and ensure that gains are not abandoned once the first implementation hurdle is cleared. That continuity matters because true forward deployment is not primarily about preserving internal comfort. It is about doing whatever the situation requires to make the work land, then turning what was learned into something the institution can reuse.

This has a direct relationship to time-to-value. McKinsey's more recent transformation work emphasizes that successful transformations rely on cross-functional teams with the right mix of skills, explicit metrics, and strong attention to change management.^[SRC-012] Its work on organizational redesign also shows that redesign success depends not simply on structure, but on how work actually gets done, how decision rights are clarified, and how implementation moves in practice.^[SRC-011] That supports a central FDE idea: if value is being lost in the seams, then concentrated cross-functional intervention can be economically rational. It can shorten decision cycles, reduce waiting, and convert a strategically important initiative from endless coordination into live execution.

[Example placeholder: insert a real BNY or client-facing case where product, TPM, platform, architecture, delivery, and control functions all had partial involvement, but progress still stalled until someone carried the technical, workflow, organizational, and platform-broker burden together.]

A related idea appears in what McKinsey describes as implementation sprints.^[SRC-013] The basic logic is straightforward. Instead of finalizing a broad future-state design and only then handing it off for execution, organizations use short, focused bursts of cross-functional work to test, implement, and refine the model under real conditions. McKinsey's argument is that redesigns often fail because too many stakeholders fragment the model before it is operationalized and because design and implementation are treated as separate exercises.^[SRC-013] FDE should be read through that lens. It is not an abstract design office. It is a way of concentrating capability around real implementation conditions so the organization can learn, ship, and adapt faster than diffuse coordination would allow.

This logic is not limited to the most visible strategic programs. In some cases, the issue is more tactical. A project may matter enough to justify concentrated intervention, but not enough to support a dedicated TPM or product layer of its own. In other cases, the budget is simply not there to create a full standing structure around the work. The bottleneck does not disappear just because the work is smaller or less visible. The institution still needs a practical way to bring the right mix of capability to the point of friction without overbuilding the organizational response. FDE can therefore be useful not only when the stakes are high, but also when the work is important, time-sensitive, and too cross-functional to land cleanly through ordinary coordination alone.

It is important to say plainly that FDE is not a silver bullet. It is not a universal substitute for PMOs, TPMs, product teams, architecture, platform maturity, or change leadership. It is effective in a narrower and more specific way. It works when the institution faces a meaningful execution bottleneck, when the work has real strategic or operational value, when platform leverage exists or is within reach, when sponsorship is strong enough to support boundary-crossing intervention, and when the role stays aligned to outcomes rather than drifting into generic permanent ownership. Outside those conditions, the model can be unnecessary, ineffective, or even counterproductive.

That is also why the anti-patterns matter so much. If FDE turns into a standing rescue team for every struggling initiative, it becomes a crutch. If it becomes a substitute for improving platform quality, governance clarity, or adoption capability in the wider organization, it creates dependency instead of leverage. If its charter is vague, it invites politics. If its alignment to customer success becomes a pretext for permanent fuzzy ownership, it can blur responsibility rather than strengthen it. The logic of the model depends on concentrated contribution, flexible continuity, and eventual institutional strengthening. It exists to close bottlenecks and sustain outcomes, not to become a shadow organization that owns everything indefinitely.

The capability mix behind the model only needs to be introduced here at the right altitude. FDE usually requires technical credibility, architectural judgment, delivery discipline, workflow understanding, and the ability to build trust with sponsors, operators, and control functions. In an AI transformation model, it also requires deep familiarity with AI-native solution design and a working relationship with the enterprise AI platform team strong enough to close the gap between what the domain needs and what the platform can reliably support. That combination matters because the bottleneck itself is mixed, and because the model becomes more valuable as domain knowledge accumulates, begins to generate adjacent insight, and feeds reusable learning back into the platform instead of leaving it trapped inside a single engagement. The full talent model behind that combination will be treated later, in Chapter 13, when the book turns to how the founding team should be built.

The central claim of this chapter is straightforward. FDE solves a firm-level execution bottleneck while staying aligned to customer success and to the domain context that allows value to compound across the life of the work. In an AI-native enterprise, it also connects live delivery to platform evolution in a way most adjacent functions are not designed to do on their own. That is not a slogan and not a rebranding exercise. It is a statement about organizational design under pressure. When the institution needs to turn capability into outcomes across a difficult set of seams, it benefits from concentrated, embedded, flexibly deployed execution force. The next chapter will turn from why the capability exists to where it should actually be applied, because a model like this only creates leverage when it is aimed at the right value bottlenecks.

<div style="page-break-after: always;"></div>

# Chapter 3

## Value Arenas for Forward Deployment

If Chapter 2 explains why Forward Deployed Engineering exists, Chapter 3 has to answer a more strategic question: where should that force actually be applied? This is where many firms begin to lose precision. Once an institution accepts that it has a last-mile execution problem, it becomes tempting to deploy its scarce intervention capacity wherever there is visible demand, executive sponsorship, or local enthusiasm for AI. That instinct is understandable, but it leads to weak target selection. FDE is too scarce and too important to be deployed according to organizational convenience. It has to be aimed at value.

That requires a more disciplined unit of selection than a team name, a line-of-business request, or an isolated use case. The most useful unit is a value arena: a repeatable class of work in which meaningful economic or operational value is being constrained by workflow friction, execution complexity, and the absence of integrated delivery pressure. A value arena is larger than a single use case and smaller than a vague transformation aspiration. It is broad enough to matter and narrow enough to attack. It usually contains multiple related workflows, multiple adjacent decisions, and enough recurring friction that local improvements can compound rather than remain trapped in one-off heroics.

This distinction matters because enterprises are often much better at naming opportunities than selecting the right terrain. They can produce long lists of AI ideas, process candidates, client pain points, or platform aspirations. What they struggle to do is separate isolated possibility from concentrated leverage. A value arena is where that leverage lives. It is where repeated work, repeated decisions, and repeated friction create the conditions for meaningful improvement. In those environments, an FDE engagement does not only solve a local problem. It learns the terrain, exposes patterns, and creates the possibility that one successful intervention can inform the next.

That is why FDE should target economic bottlenecks rather than organization-chart convenience. The right question is not which team is asking for help most loudly. It is where the institution is already losing time, quality, scalability, revenue opportunity, or operating efficiency in a repeatable way. McKinsey's recent work on transformation domains is useful here because it argues that firms create more value when they prioritize domains according to value potential and feasibility, rather than scattering effort across disconnected opportunities.^[SRC-015] The same work also reinforces that a domain should be large enough to matter and small enough to transform without becoming trapped in excessive dependency.^[SRC-016] That logic maps cleanly to FDE. A value arena should be meaningful enough to justify concentrated deployment and bounded enough that progress can be made under real delivery conditions.

The contrast with a use-case mindset is important. A use case can be interesting, visible, and even technically impressive while still being a poor target for forward deployment. It may sit in a workflow that does not matter economically. It may depend on too many unresolved upstream conditions. It may improve one task without changing the surrounding process. It may deliver novelty without compounding leverage. McKinsey's more recent writing on domain approaches makes the point directly: interrelated use cases create stronger technical, data, and change-management synergies than disconnected ones.^[SRC-018] Most firms do not suffer from too few AI ideas. They suffer from spreading attention across ideas that never combine into transformed operating performance.

For this reason, the best value arenas usually share four characteristics. First, the economics matter. There is enough revenue impact, client impact, cost impact, risk impact, or productivity impact to justify concentrated intervention. Second, the workflow repeats. The organization is not solving a bespoke problem once, but confronting the same class of operational or decision friction again and again. Third, the friction is real. Delivery delay, exception handling, control complexity, low straight-through processing, poor adoption, or unclear ownership is already degrading outcomes. Fourth, there is room for platform leverage. The work is not so idiosyncratic that every solution must remain local. These are the conditions in which an FDE can create disproportionate value, because local progress has a chance to become reusable progress.

This is also why arena selection is a strategic act rather than a staffing act. The institution is not merely deciding where to place a strong technical team. It is deciding where to concentrate scarce integrative force so that value can move. McKinsey's work on business domains suggests that a meaningful share of transformation value often comes from a small number of deeply transformed domains rather than a long tail of shallow initiatives.^[SRC-017] That point should not be reduced to consulting rhetoric. It is a hard portfolio lesson. The most successful interventions are often not the ones attached to the greatest initial excitement. They are the ones attached to the clearest concentration of value, friction, and repeatability.

For BNY, this lens becomes especially useful because the firm is not a loose collection of unrelated businesses. Its public reporting, solution taxonomy, and recent operating-model language all point to a company whose major businesses are adjacent, complementary, and increasingly intended to work as connected platforms.^[SRC-021] That matters for Chapter 3 because it means value arenas should not be chosen as though they live inside isolated silos. They should be chosen where BNY's real economic streams, client workflows, and platform opportunities intersect in ways that can compound. In other words, the chapter should think in terms of the firm's value streams, even if it does not read like an org chart.

At the highest level, the strongest BNY opportunities fall into two classes. The first is primary value-stream arenas tied to major firm-level businesses. The second is cross-cutting execution arenas that span multiple streams and become strong candidates only when the drag is systemic enough to justify concentrated intervention. That distinction matters because not every valuable FDE target looks the same. Some are anchored in major external businesses. Others sit horizontally across the firm and become worthwhile only when the workflow is large enough, repeated enough, and consequential enough to create shared leverage.

The landscape can be introduced compactly before the chapter goes deeper:

| Arena class | Arena | Representative value | Typical friction | Why FDE fits |
| --- | --- | --- | --- | --- |
| Primary value-stream arena | Asset servicing operational intelligence | Service quality, operating efficiency, exception reduction | Handoffs, reconciliation, fragmented operational visibility | Repeated workflows create room for workflow redesign, exception triage, and reusable patterns |
| Primary value-stream arena | Issuer-services workflow acceleration | Transaction execution quality, lifecycle speed, client reliability | Document handling, multi-party coordination, lifecycle complexity | Technical integration and workflow redesign can materially improve speed and reliability |
| Primary value-stream arena | Payments and treasury decision automation | Cycle time, liquidity flow, client responsiveness | Manual confirmation, exception pressure, time-sensitive routing | High-frequency decisions and repeated friction reward embedded execution and redesign |
| Primary value-stream arena | Collateral and markets optimization | Funding efficiency, margin optimization, operational resilience | Cross-system complexity, poor visibility, optimization latency | Dense operational flows and economic stakes make better orchestration highly valuable |
| Primary value-stream arena | Wealth and client insight enablement | Client growth, advisor productivity, service quality | Disconnected tools, fragmented insight, uneven workflow support | Decision support and workflow unification can improve both commercial and operating outcomes |
| Cross-cutting execution arena | Regulatory reporting acceleration | Control quality, resilience, operating confidence | Fragmented lineage, validation loops, manual exception review | Systemic control friction can justify integrated technical and workflow intervention |
| Cross-cutting execution arena | Enterprise productivity transformation | Internal operating leverage, cycle-time reduction, scaled workflow efficiency | Repetitive internal work, knowledge friction, inconsistent process execution | Shared workflow patterns can create compounding value across multiple streams |

The boundary between an FDE arena and a platform roadmap item is also worth clarifying. In practice, the same terrain may reveal both unmet reusable capability and unmet execution capacity. The difference is not that one is strategic and the other is tactical. The difference is where the immediate burden sits. A platform roadmap item is centered on building reusable capability. An FDE arena is centered on unlocking value in a live, high-friction domain where capability, workflow, adoption, and delivery pressure all have to move together. In practice, one often informs the other. A forward-deployed engagement may expose what the platform should build next, just as a stronger platform may expand what FDE can land efficiently. The categories are related, but they are not identical.

The first primary arena is asset servicing operational intelligence, which sits inside the broader securities-services stream. This is exactly the kind of terrain where FDE can matter. The workflows are high-volume, operationally dense, and deeply exposed to handoffs, exceptions, reconciliations, and control obligations. The economic relevance is clear because these are core franchise operations. A representative use case would be an exception-heavy middle-office workflow in which performance reporting, compliance monitoring, and risk analytics still depend on too much manual coordination across systems and teams. BNY's own middle-office materials emphasize real-time analytics, compliance monitoring, and end-to-end operating-model transformation designed to reduce manual work and improve transparency.^[SRC-024] That is a useful signal. The opportunity is not simply to automate one isolated task, but to improve how information moves, how decisions are surfaced, how exceptions are triaged, and how service quality and productivity improve together. This is fertile territory because repeated operational friction creates both measurable gains and reusable patterns.

A second primary arena sits in issuer-services workflow acceleration. This deserves to be more visible than it sometimes is because BNY positions issuer services as a core platform with structured debt, conventional trust, and cross-border equity capabilities supported by AI-assisted processing and real-time analytics.^[SRC-025] A representative use case here would be the onboarding and ongoing administration of complex structured-debt or trust transactions, where document handling, lifecycle events, reporting, and multi-party coordination all create delay and operating drag. This is a strong FDE arena because the work is operationally complex, high-volume, and directly tied to client execution quality. It sits in the zone where better workflow design, better data handling, and better technical integration can materially change both speed and reliability.

A third primary arena sits in payments and treasury decision automation. BNY is a major player in dollar clearing, payments, cash management, and related treasury workflows.^[SRC-019][SRC-021] These environments combine time-sensitive execution, repeated decision-making, exception pressure, and direct client impact. A representative use case would be a trade-finance or payment workflow that still relies on slow document exchange, fragmented confirmation, and too much manual handling before funds can move. BNY's own trade-finance digitization example is useful precisely because it shows that the friction is not only transactional volume but workflow architecture.^[SRC-026] Where information has to be checked, matched, confirmed, escalated, and funded under time pressure, FDE has real room to improve routing, exception handling, and overall cycle time.

A fourth primary arena is collateral and markets optimization, especially across liquidity, financing, clearance, and collateral management. Here the case for forward deployment is different but equally strong. These workflows are dense, cross-system, and operationally unforgiving. They are also highly exposed to regulatory pressure and economic efficiency. BNY publicly positions collateral, financing, and clearance as major offerings, which suggests that the workflow terrain is not marginal but central.^[SRC-021][SRC-022][SRC-023] A representative use case would be collateral allocation and mobility across multiple venues, obligations, and funding constraints, where faster visibility and better optimization materially reduce cost and friction. BNY's collateral materials explicitly describe this as a real-time data, API, and optimization problem rather than a back-office clerical one.^[SRC-027] These are the kinds of domains where better orchestration, better exception handling, and better decision support can materially change operational performance and client value.

A fifth primary arena is wealth and client insight enablement. The argument here is not simply that personalization is attractive. It is that wealth and advisory environments combine repeated client-facing workflows, measurable commercial outcomes, and strong opportunities for decision support. McKinsey's work on analytics transformation in wealth management is helpful because it shows that better insight and targeting can produce real business outcomes, not just nicer dashboards.^[SRC-020] For BNY, this arena spans more than one surface, especially through Pershing and wealth services, advisor tooling, and broader client-growth workflows. A representative use case would be an advisor workflow that still forces users to move across disconnected tools to manage alternatives alongside traditional holdings or to coordinate proposals, servicing, and monitoring in one motion. BNY's Wove and Alts Bridge alliance is a useful concrete signal because it frames this as a streamlined advisor experience and a holistic workflow problem, not just a product-access problem.^[SRC-028] That breadth matters because it turns insight from an isolated analytics ambition into a domain where workflow, commercial value, and platform reuse can meet.

Regulatory reporting acceleration belongs in a different class. It is not a primary stream in the same sense as payments or servicing. It is a cross-cutting execution arena that becomes an FDE candidate when the drag is systemic enough to affect multiple businesses, multiple control surfaces, or the firm's ability to scale with confidence. A representative use case would be a controls-heavy reporting process that depends on fragmented lineage, repeated validation, manual exception review, and multiple handoffs before submission is trusted. That is exactly the kind of bottleneck that forward-deployed work can unlock. Still, the case for FDE here has to be stronger than "regulation is painful." It becomes compelling when reporting friction creates material operating drag, resilience risk, or repeated cross-stream delays that cannot be solved through local cleanup alone.

Enterprise productivity transformation should be qualified in a similar way. It is not a primary external business stream, but it can become a powerful cross-cutting execution arena when the workflows are common enough, costly enough, and standardized enough to create shared operating leverage. BNY's annual reporting explicitly emphasizes repeatability, interoperability, velocity, digitized workflows, and AI-enabled productivity across the firm.^[SRC-021] In many institutions, internal productivity is treated as an opportunistic layer of copilots and local efficiency tools. That is too weak a frame here. At a company like BNY, enterprise productivity becomes a real FDE target when it addresses repeated internal workflows that are large enough to matter and common enough to standardize. A representative use case would be an internal service or controls workflow where digital employees can remove repetitive work, accelerate knowledge retrieval, or reduce cycle times across a high-volume process. BNY's own AI reporting shows that the firm is already operating digital employees and embedding AI directly into daily workflows at scale.^[SRC-029] The real threshold is not whether a tool is interesting. It is whether the workflow is consequential enough to justify concentrated intervention and broad enough to produce shared patterns across the firm.

Taken together, these arenas reveal an important pattern. The best FDE targets are not random business requests and not generic AI categories. They are points of concentrated friction inside major value streams or across major execution surfaces. They sit where operational repetition meets economic importance, where workflow redesign meets delivery difficulty, and where local improvement can later become platform influence. That is why the chapter's unit of analysis needs to remain the arena rather than the use case. A use case is too small to carry the logic. A line of business is too broad. The arena is where the work becomes strategically legible.

This is also the right moment to say what does not yet qualify. Not every interesting technology surface deserves forward deployment. Emerging domains such as digital assets may become major arenas over time, but if the workflow base is still immature or the repeatability is not yet clear, they may be better treated as strategic adjacencies than as early FDE priorities. The same caution applies to isolated experiments that produce local enthusiasm without concentrated value. Chapter 3 should not imply that FDE belongs wherever AI seems promising. It belongs where the institution has enough value at stake, enough repeated friction, and enough room for compound learning to justify concentrated force.

That is the strategic payoff of thinking in arenas. It allows the institution to direct FDE where it can do more than rescue an isolated project. It can accelerate a stream of work, sharpen a domain, influence a platform, and produce learning that travels. This is especially important at BNY, where the firm's own public strategy increasingly emphasizes connected platforms, repeatability, interoperability, and speed across adjacent businesses.^[SRC-021] Arena selection is therefore not just about where the first wins will come from. It is about where those wins can become franchise-strengthening patterns.

The next chapter takes the argument one level deeper. Once the institution knows which arenas deserve concentrated attention, it still has to choose the right first engagements inside them. That is a different question from identifying the terrain. One is about where the value lives. The next is about which entry points can create credibility, learning, and momentum fast enough to prove the model.

<div style="page-break-after: always;"></div>

# Chapter 4

## Selecting Lighthouse Engagements

If Chapter 3 defines the terrain, Chapter 4 has to answer a harder operational question: which engagement should come first? This is where many otherwise sensible strategies weaken. A firm may correctly identify a high-value arena and still choose the wrong first engagement inside it. That is because a strong arena and a strong lighthouse are not the same thing. One tells you where meaningful value may exist. The other tells you whether the first visible intervention is likely to land well enough to build mandate, trust, and momentum.

A lighthouse engagement should be defined plainly. It is a first-wave FDE engagement chosen not only for its local value, but for its ability to prove the model through shipped outcomes, visible adoption, and usable institutional learning. It is important enough to matter, bounded enough to land, and credible enough to strengthen the case for the work that follows. That definition matters because the term can otherwise drift into meaning any prestigious project, any early pilot, or any symbolically visible piece of work. This chapter should resist that drift. A lighthouse is not simply the first thing the institution notices. It is the first thing that proves the model under real operating conditions.

This distinction matters because the first few engagements carry disproportionate weight. They do not just create local outcomes. They teach the institution what FDE is, what it is not, and whether it should be taken seriously. If the early work looks like exploratory theater, the model will be dismissed as another innovation overlay. If the early work is technically impressive but operationally unused, the function will gain attention without gaining trust. If the early work is overambitious and drifts, the institution will remember the drag longer than the intent. A lighthouse engagement therefore has to do more than matter. It has to land visibly enough to prove that concentrated forward deployment can convert opportunity into changed operating performance.

This is why engagement selection should be treated as one of the most important design decisions in the whole model. The wrong first work can weaken the franchise before it forms. The right first work can make later sponsorship, staffing, and scaling materially easier. McKinsey's banking work is useful here because it makes clear that many institutions remain stuck in experimentation precisely because they do not move quickly enough from proofs of concept to efforts with a credible path to value.^[SRC-030] The issue is not the shortage of interesting ideas. It is the absence of disciplined choices about which ideas are mature enough, bounded enough, and operationally relevant enough to justify real execution pressure.

For that reason, Chapter 4 has to narrow the logic of Chapter 3. A value arena can be attractive while a specific engagement inside it is still the wrong first choice. An arena may be economically large but politically immature. It may have obvious friction but weak sponsorship. It may have abundant technical opportunity but no believable adoption pathway. It may be strategically important but too entangled to serve as an early credibility builder. This is one reason the first portfolio should not be assembled by simply ranking use cases inside the most exciting arena. A lighthouse engagement has to satisfy a different standard.

It should also be capable of generating real commitment as the work progresses. That point does not need to dominate the chapter, but it does matter. A strong first engagement should not require the institution to make one giant leap of faith. It should create a sequence of believable signals that cause sponsors, users, and partner teams to lean in further because the work is proving itself in practice. Barry McCardel â€” a practitioner and writer on forward-deployed engineering whose essays on commitment mechanics and FDE culture are cited across several chapters of this book â€” offers a useful framing here: good early work earns progressively stronger commitment by asking for the next level of investment only after the prior step has become real.^[SRC-051] For lighthouse selection, that means preferring work that can create escalating institutional belief through use, not just through presentation.

The goal here is not to create analysis paralysis. The point of the filters is to improve decision quality, not to multiply hesitation. A useful selection method should help teams decide faster and say no more confidently. It should narrow the field, expose weak candidates early, and keep the first portfolio from becoming a mix of enthusiasm, politics, and anecdote. The chapter should therefore become more decisive as it introduces the criteria, not less. The reader should come away with clearer conviction about what qualifies and what does not.

### The Lighthouse Filters

Sponsor strength is one of the most important early filters because first-wave work rarely succeeds on economics alone. Strong sponsorship does not simply mean a senior person says the work is important. It means there is a leader with enough authority, clarity, and persistence to protect the work across organizational seams. Early FDE engagements often cut across business, platform, risk, architecture, and operations. Without sponsor strength, even obviously valuable work can degrade into waiting, debate, and partial commitment. McKinsey's work on agility and operating-model transformation supports this directly. Unstructured exploration without clear direction and leadership commitment lowers the odds of success, while decisive leadership materially improves the institution's ability to align around real change.^[SRC-031] That does not mean sponsor strength outweighs economics in every circumstance. It means weak sponsorship is often disqualifying for a first lighthouse, even when the opportunity itself is attractive.

Bounded ambition matters just as much. The first engagement has to matter, but it also has to land. That sounds obvious, yet many first-wave transformation efforts fail because the institution chooses work that is too large, too diffuse, or too dependent on unresolved conditions elsewhere. McKinsey's lighthouse work is useful because it reinforces that the strongest early transformations are not yearlong pilots striving for conceptual perfection. They are shorter waves of minimum viable progress that prove value, generate learning, and create the conditions for scaling.^[SRC-032] For FDE, this means the best lighthouse engagements are ambitious enough to command attention but bounded enough to produce a visible outcome on a credible timeline. The right question is not whether the work is bold. It is whether it is bold enough to matter and disciplined enough to finish.

Adoption pathway quality has to be treated as a gating condition, not a secondary consideration. Technical feasibility is easy to celebrate because it is visible in architecture diagrams, prototypes, and model performance. Adoption pathway quality is less glamorous, but it matters at least as much. Can the workflow actually change? Are the users identifiable? Are the control partners engaged? Is there a realistic route from new capability to altered behavior? McKinsey's work on scaling digitally transformed services is useful here because it highlights how senior attention, adoption, and aligned structures are all required for value to be realized at scale.^[SRC-033] A technically viable initiative without a believable adoption pathway is not a lighthouse. It is a demonstration waiting to disappoint.

Visibility has to be calibrated, but that should not be turned into a vague balancing exercise. Early engagements should be visible enough to matter, but not so exposed that the function becomes fragile before it has learned how to work. If the first work is too obscure, the institution may not notice the value even if the engagement succeeds. If the work is too politically charged, too symbolically important, or too broad in consequence, the FDE team may inherit a burden that exceeds what a new model can reasonably absorb. Good lighthouse selection therefore requires calibrated visibility. The engagement should be important enough that success creates legitimacy, but bounded enough that the function is not betting its entire reputation on an impossible first proving ground.

Research risk belongs in the filter set as well, but the chapter should be careful here. The goal is not to reject learning. The goal is to reject engagements selected primarily for exploratory learning when the function still needs to prove its operating value. Research is not bad. Exploration is not bad. Some organizations need both. But research-heavy efforts are usually poor lighthouse choices for a new model that still needs to prove that it can ship and land outcomes. McKinsey's banking work and broader transformation research both point to the same pattern: organizations get trapped when they confuse experimentation with scalable impact.^[SRC-030][SRC-031] A good first engagement should contain learning, but it should not be selected mainly for learning. It should be selected because it can plausibly ship, land, and create visible institutional confidence in the model.

The same logic applies to commitment. If the first engagement requires too much belief before the work has produced anything visible, it is probably too fragile to serve as a lighthouse. Better first engagements create confidence in stages. They invite the next level of sponsorship, adoption, and platform attention because the work is already becoming useful, not because the team is asking the institution to trust an abstract future state.^[SRC-051]

The relationship to platform work should also be made explicit. Some candidate engagements reveal both a live delivery opportunity and a reusable platform gap. That overlap is normal. The question is where the immediate burden sits. If the first engagement depends mainly on building a large reusable capability before any domain outcome can be reached, it is probably too platform-heavy to serve as an early lighthouse. If the work can produce a visible domain outcome while also surfacing reusable platform needs, it may be exactly the right kind of FDE engagement. The issue is not whether platform implications exist. The issue is whether the first proof point is still a shipped outcome in a live domain rather than a roadmap promise.

Taken together, these filters suggest the shape of a practical selection method. It should not pretend to automate judgment, but it should make judgment more disciplined. The lightest useful version is probably a structured heuristic rather than a falsely precise formula. A team selecting lighthouse work should ask, at minimum:

- Is the sponsor strong enough to protect the work across seams?
- Is the engagement important enough to matter but bounded enough to land?
- Is there a believable path from technical delivery to real workflow adoption?
- Is the visibility level high enough to build credibility without creating impossible first-step pressure?
- Is the engagement primarily oriented toward shipped outcomes rather than exploratory learning?

If the answer to several of those questions is no, the decision should get easier, not harder. That may later become a scorecard, weighted rubric, or stage-gate process. The exact form matters less than the discipline it creates. The point is not to replace judgment. It is to prevent the first portfolio from drifting toward indecision, prestige bias, or endless comparison.

### What To Reject Early

This also means that some attractive opportunities should be rejected, at least at first. A use case may sit in a powerful value arena and still be the wrong lighthouse because it depends on too many other groups, lacks a committed sponsor, requires too much unresolved platform work, or has no credible adoption path. The function should be comfortable saying no to technically exciting work that is not yet institutionally ready. This is one of the places where a mature FDE leader earns trust. They do not just chase high-prestige problems. They choose the work most capable of proving the model honestly.

The chapter should also say plainly that early lighthouse selection is partly about trust-building. The first portfolio is not only a set of projects. It is a statement about how the function intends to operate. If the first work shows discipline, visible value, and real adoption, the institution begins to understand FDE as a serious execution capability. If the first work looks diffuse, endlessly exploratory, or politically inflated, the institution will map the model to prior failures and move on. This is one reason the first few engagements matter more than their local economics alone would suggest.

The strongest first portfolio therefore tends to have a recognizable shape. It includes work in serious arenas, but not the hardest possible versions of those problems. It includes sponsor-backed opportunities with credible adoption pathways. It includes enough visibility to matter and enough boundedness to land. It avoids work that is still mostly research, still mostly platform backlog, or still too institutionally immature to convert into outcomes. In short, the first portfolio should be designed to build confidence in the model while also generating real learning about how the institution actually changes.

That final point is important. A lighthouse engagement should not only prove that FDE can deliver one outcome. It should reveal which sponsors accelerate progress, which workflows resist change, which platform gaps slow execution, and which adoption barriers matter most. Good first engagements therefore generate both visible value and usable institutional knowledge. That is what makes them lighthouses rather than merely successful projects.

The next chapter turns from selection to entry. Once the right engagement has been identified, the real work begins: framing the outcome hypothesis, aligning stakeholders, setting the architecture posture, and establishing what success will mean before the work starts. Choosing the right first engagement is essential, but it is only the start of how the model earns its mandate.

<div style="page-break-after: always;"></div>

# Chapter 5: Engagement Entry and Sponsor Alignment

Chapter 4 argued that lighthouse selection is one of the most important design choices in the model because the first engagements teach the institution what FDE really is. Chapter 5 turns to the next question: once the right engagement has been chosen, what has to be true before the work is genuinely ready to begin? That shift matters because a strong candidate can still enter badly. By the time a team is visibly blocked, under-scoped, politically confused, or drifting between incompatible success measures, much of the damage has already been done. Weak starts create a kind of execution debt. The work still moves, but it moves through ambiguity, repeated clarification, and preventable misalignment.

An FDE engagement should not begin with a generic kickoff. It should begin with disciplined entry. That does not mean heavy process, ceremonial intake, or a large up-front design phase. It means establishing the few conditions that must be true if the work is going to move with credibility once it enters live execution. Those conditions are not administrative details. They are operating conditions for trust, speed, and eventual value realization.^[SRC-034]^[SRC-036]^[SRC-037]

The most common mistake at this stage is to confuse motion with readiness. A sponsor is interested. The problem sounds important. Some technical ideas already exist. A few teams have been named. The engagement appears active. Yet nobody can state the intended outcome in a way that would help a delivery decision. The sponsor's commitment is broad but not specific. Decision rights remain fuzzy. Stakeholders are present, but their dependencies and likely objections have not been surfaced. Architecture is either absent or overbearing. Nothing has been decided about what evidence the work will leave behind once it starts moving. In that condition, the engagement is not truly underway. It is only socially acknowledged.

FDE needs a stricter standard than that because its value depends on compressing execution without losing coherence. The goal at entry is not to answer every question. It is to remove the kinds of ambiguity that later force the team into avoidable loops. A good engagement start creates enough clarity that technical work, workflow redesign, stakeholder alignment, value measurement, and later transition can all begin from the same premise rather than from competing assumptions.

It should also create real commitment. At the start of an engagement, verbal support is not enough. The sponsor has to make time for decisions. The operating team has to expose the current workflow honestly. Dependent teams have to show where they can support the work and where they will resist it. Control partners have to engage with the actual shape of the change. In that sense, good entry is not just a matter of alignment. It is a matter of turning interest into a small set of concrete commitments that can support execution once pressure arrives.^[SRC-051]

## What Engagement Entry Means

Engagement entry is the phase in which a selected lighthouse project becomes a real piece of work. In a conventional program environment, this moment is often treated as startup administration. In an FDE model, it is closer to mobilization design. The purpose is not to produce paperwork. The purpose is to establish a credible operating frame for execution.

This is also where the boundary with Chapter 4 should be made explicit. Lighthouse selection is about confidence that the engagement is worth taking. By the end of that phase, the team should already see enough signal to believe the work has a credible sponsor, a plausible outcome, a bounded scope, and a believable path to value. Engagement entry is the next step. It turns that selection confidence into execution clarity. The work no longer needs to look promising in principle. It needs to become governable, alignable, and actionable in practice.

That frame has six parts:

- outcome hypothesis
- sponsor alignment
- stakeholder mapping
- early architecture posture
- initial success definition
- artifact and evidence design

None of these needs to be perfect before work begins. All of them need to be clear enough that the engagement does not enter delivery carrying unresolved confusion at its center.

The outcome hypothesis is the anchor. A weak engagement begins with a broad aspiration such as improving service quality, reducing manual effort, or modernizing a workflow. A stronger engagement begins with a sentence or two that explains what result should change, where it should change, and why that change matters economically or operationally. This does not need to look like a formal benefits case on day one. It does need to be concrete enough to shape tradeoffs. If the team cannot tell whether a decision brings the engagement closer to the intended outcome, then the work has not yet been framed well enough.^[SRC-034]

Sponsor alignment is different from executive awareness. Many initiatives have visible supporters. Fewer have sponsors who can actually move the work when it hits a seam. In an FDE context, sponsor alignment means the sponsoring leader understands the intended outcome, agrees on the importance of the work, and is prepared to resolve cross-functional friction when the engagement encounters resistance, ambiguity, or institutional delay. The test is not whether the sponsor is enthusiastic. The test is whether the sponsor can convert support into decisions, escalation, and organizational clarity when the work needs it.^[SRC-036]^[SRC-037]

That is also why sponsor alignment should be judged through behavior, not declarations. A strong sponsor agrees to a concrete escalation path, names the tradeoffs they are willing to support, and stays engaged when the work encounters resistance. A weak sponsor expresses support in kickoff language, then disappears into periodic status consumption. The difference matters because execution depends less on broad endorsement than on a sequence of specific commitments that keep the engagement moving when the easy part is over.^[SRC-051]

Stakeholder mapping matters for the same reason. The point is not to produce an influence diagram for its own sake. The point is to understand whose behavior, approval, expertise, or operational cooperation the engagement depends on once delivery begins. Some stakeholders control formal decisions. Others control whether the workflow will actually change in practice. Some will be obvious from the org chart. Others will only appear when exception handling, control review, operational readiness, or customer impact comes into view. Good stakeholder mapping therefore has to surface not only who matters, but who can approve, who can block, who will absorb the change, and where resistance is likely to matter in practice. If those realities are discovered only after technical work is already underway, the engagement begins paying delay costs almost immediately.^[SRC-035]

The map should also point toward the first real asks the engagement will make of each party. One stakeholder may need to expose a hidden exception path. Another may need to accept a temporary workflow burden in exchange for later simplification. Another may need to review a control-sensitive change earlier than usual. Those are the moments where alignment becomes real. A good entry process identifies them early enough that the team can test commitment through action rather than discovering too late that everyone supported the work only in the abstract.^[SRC-051]

The early architecture posture should also be clear. That does not mean completing design in advance. It means establishing enough directional clarity to keep the team from oscillating between incompatible paths. What systems are likely in scope? Where do we expect the most difficult constraints? Is this work leaning toward reuse of existing platform capability, extension of it, or a temporary bridge around something that does not yet exist? Those questions do not need final answers at entry. They do need enough shape that the engagement is not pretending architectural neutrality where strong constraints already exist. This is not architecture review theater. It is a way to avoid starting live delivery under false assumptions about the technical terrain.

The final element most organizations recognize is success definition. This is where many either become overly abstract or overly procedural. A useful success definition should be formal enough to matter and light enough to survive contact with reality. It should name the outcome to be improved, the signal that will indicate movement, and the rough time horizon in which progress should become visible. It does not need to turn the engagement into a reporting bureaucracy. It does need to prevent the familiar pattern in which activity rises while accountability remains vague.^[SRC-034]^[SRC-036]

Success definition also helps convert support into commitment. Once a sponsor, operator, or partner has agreed on what change should become visible and by when, the conversation becomes more concrete. The engagement is no longer asking people to endorse a general ambition. It is asking them to back a specific result and accept the decisions needed to reach it. That clarity is one reason good entry tends to create better follow-through later.

There is one more piece that is easy to ignore at the beginning because it feels secondary until it is suddenly expensive: the artifact and evidence trail. If the team does not decide early how the work will be decomposed, what decisions will be recorded, which workflow boundaries matter, how progress will be seen, and what evidence will exist later, then the engagement starts creating a second kind of debt. Delivery may still happen, but the institution will later struggle to explain why certain choices were made, prove how value became visible, hand the work off cleanly, or harvest reusable lessons without asking people to reconstruct the story from memory.

This should not be framed as a documentation program running beside the real work. The point is to shape the work so that useful artifacts are emitted as a byproduct of doing it well. A bounded work breakdown makes progress easier to see. A lightweight decision trail makes later architecture choices easier to understand. Clear workflow definitions and baseline signals make value proof more credible. Known exception patterns and operating assumptions make transition easier. For the practical mechanics of maintaining that artifact layer with coding assistants, Appendix I will return to the question directly. Chapter 7 will take up the architecture side of decision traceability in more depth. At the point of entry, the requirement is simpler: the team should know what evidence the engagement is supposed to leave behind once execution begins.

That requirement is more realistic now than it used to be. Coding assistants make it easier to keep decomposition notes, decision records, and status artifacts current inside the normal engineering flow rather than through a separate weekly reporting ritual. The principle matters more than the tooling choice. If the only way to understand what happened later is to ask the team to replay historical memory, the engagement was not structured well enough at the start.

## Why FDE Entry Is Not Ordinary Project Startup

A fair challenge at this point is whether any of this is really specific to FDE. On the surface, much of it resembles competent engagement setup. That is not accidental. FDE does not reject good operating discipline. What makes its entry phase different is the kind of ambiguity it has to compress at the outset.

An ordinary startup sequence can often separate business framing, delivery planning, architecture shaping, and change preparation into adjacent stages. FDE usually cannot. The work begins at the intersection of workflow friction, technical constraints, platform dependencies, sponsor expectations, and institutional seams. Now it also has to begin with enough structural discipline that later measurement, transition, and pattern harvest do not depend on heroic reconstruction. That means the team is not simply standing up a project. It is reducing the ambiguity that would otherwise prevent cross-functional execution from ever cohering. In that sense, engagement entry is one of the places where FDE becomes visibly different from a conventional delivery overlay. It has to make the work executable across several dimensions at once.

It also has to make the work testable through action. That is one reason a good FDE entry looks more disciplined than a generic kickoff. The team is not just aligning vocabulary. It is looking for the first set of concrete decisions, disclosures, approvals, and operating behaviors that show whether the institution is truly prepared to move. That does not require drama. It does require enough honesty to distinguish real backing from ambient encouragement.

## Why Weak Starts Stay Expensive

The cost of a weak start rarely appears all at once. It shows up as clarification loops, delayed escalation, late stakeholder discovery, widening scope, and arguments about what the work was supposed to accomplish in the first place. Each one seems manageable on its own. Together they create the feeling that the engagement is working hard without ever gaining leverage.

This is one reason transformation work loses value so early. Weak target setting, unclear ownership, and under-specified mobilization conditions do not stay neatly contained in the first phase. They get amplified by execution. Delivery then inherits ambiguity rather than resolving it.^[SRC-034]^[SRC-036] FDE is supposed to reduce last-mile failure, not recreate it in a more technical form. That is why engagement entry has to be treated as an execution discipline.

There is also a more political cost. When a new FDE function begins work without clear sponsor backing, vague outcomes, or unresolved stakeholder conditions, it teaches the institution the wrong lesson. The lesson becomes that FDE is another capable group that still cannot move the seams. That is especially damaging early, when the model is still establishing its legitimacy. Strong engagement entry is therefore not just about helping one project start well. It is about protecting the credibility of the operating model itself.

Weak starts also create a subtler problem. They allow everyone to remain broadly supportive while deferring the specific commitments that execution will eventually demand anyway. That may feel politically easier at the beginning, but it usually makes the later conflict worse. A better entry process pulls some of that reality forward. It asks for enough concrete commitment early that the engagement can tell whether the institution is actually ready to move.

And once the work begins, weak starts keep charging interest. Poor decomposition turns status into opinion. Missing decision records force the team to relitigate old tradeoffs. Vague workflow boundaries make later metrics feel negotiable. Thin operating artifacts make transition slower and pattern harvest weaker. In other words, the cost is not only that the team enters delivery confused. It is that the engagement leaves behind less usable evidence than it should have, which makes several later chapters of this book harder in practice than they need to be.

## Engagement Entry Checklist

Before an FDE engagement is considered truly underway, the following conditions should be visible:

| Entry Condition | What must be clear | Why it matters |
| --- | --- | --- |
| Outcome hypothesis | The engagement has a concrete statement of the result to be changed, where it should change, and why it matters. | Keeps technical and workflow decisions tied to a real objective rather than general aspiration. |
| Sponsor alignment | A named sponsor agrees on the intended outcome, the escalation path, and the specific decisions they are expected to make when the work hits friction. | Prevents the team from negotiating mandate and escalation authority from scratch. |
| Stakeholder map | The engagement has identified the critical operators, approvers, control partners, dependent teams, the main decision rights affecting the work, and the first material asks likely to test commitment. | Surfaces likely delay points and authority gaps before they become live blockers. |
| Early architecture posture | The likely technical path and major constraints are clear enough to guide initial execution choices. | Reduces oscillation between incompatible implementation assumptions. |
| Initial success definition | The team has agreed on a small set of meaningful signals that would indicate progress and value. | Creates accountability without turning the start of the engagement into reporting theater. |
| Artifact and evidence design | The work is decomposed clearly enough to track progress, the first decision and workflow artifacts have an obvious home, and the team knows what evidence later chapters will rely on. | Makes measurement, transition, architecture traceability, and pattern harvest more credible without adding a parallel reporting burden. |

Some of these conditions should already be visible in selection form by the end of Chapter 4. They do not need to be fully operationalized there. That is the work of entry. The purpose of this checklist is not to repeat lighthouse selection. It is to make explicit what now has to become execution-ready.

The checklist is not meant to delay work until every cell is perfect. It is meant to prevent work from starting under avoidable ambiguity. If one condition is still weak, that does not always mean the engagement should stop. It does mean the weakness should be named, understood, and either resolved quickly or consciously carried as a risk.

## Sample Stakeholder Mapping Table

The most useful stakeholder maps are not long. They are pointed enough to show where the engagement will slow down if alignment is left vague. A practical first-pass map might look like this:

| Stakeholder | Role In The Workflow | Why They Matter | Decision Right Or Control | Likely Concern | First Commitment Test | Engagement Approach |
| --- | --- | --- | --- | --- | --- | --- |
| Business sponsor | Owns target outcome and escalation path | Sets urgency and resolves cross-functional friction | Can force priority and unblock seams | Initiative drifts into technical activity without visible business value | Agrees to a standing escalation path and named decision cadence | Keep aligned on outcome, tradeoffs, and escalation triggers |
| Operations lead | Owns current-state process and absorbs workflow change | Determines whether the change can land in live operations | Can shape or resist operational adoption | New path adds friction, exceptions, or staffing burden | Exposes current exception paths and commits operators to workflow design review | Engage early on exception handling and transition design |
| Control or compliance partner | Reviews policy, control, and regulatory implications | Can slow or clear the path to production readiness | Approval or review authority over control-sensitive changes | Accountability and exception paths are not robust enough | Agrees to early review of control-sensitive assumptions rather than waiting for a late handoff | Surface constraints early and clarify ownership boundaries |
| Platform lead | Owns reusable capability or shared technical dependencies | Determines reuse, extension, and integration choices | Can prioritize or delay critical platform support | Engagement becomes bespoke in ways that harm reuse | Clarifies what can be reused now and what would require a temporary bridge | Align on what is reusable now versus what must be bridged |
| Delivery or domain engineering lead | Owns engineering execution in the local domain | Carries practical delivery feasibility and technical constraints | Can redirect sequencing and implementation shape | Scope, sequencing, or technical assumptions are unrealistic | Pressure-tests the first implementation stance and names the likely blocker path | Use to pressure-test feasibility and identify likely blockers |

The value of a table like this is not completeness. It is that it forces the team to identify who can actually move, block, absorb, or redirect the work before delivery discovers that the answer was unclear.

## Good And Weak Success Definitions

Success definition is easiest to understand through contrast.

**Weak**

> Improve onboarding efficiency and user experience.

This sounds directionally positive, but it does not tell the team what should change, where it should change, or how progress would be recognized. It leaves too much room for activity without accountability.

**Stronger**

> Reduce average onboarding cycle time for commercial clients by 25 percent within two quarters while maintaining current control-review quality and reducing manual exception handling in the highest-friction step.

This version is better because it points to a specific workflow, names the intended improvement, establishes a rough horizon, and avoids trading away an important control condition in the name of speed.

Another weak pattern is to define success in delivery terms only.

**Weak**

> Launch the new workflow and migrate teams to the platform.

That may be necessary, but it is not enough. Launching and migrating are actions. They are not, by themselves, proof that the engagement created value.

**Stronger**

> Launch the new workflow for the target segment, achieve sustained usage by the operating team, reduce average manual touchpoints per case, and demonstrate that the new path can run without increasing exception backlog.

The lesson is simple. Good success definitions are concrete enough to guide decisions, bounded enough to be testable, and practical enough to survive real operating conditions.

They should also make later evidence easier to collect. If the team cannot tell what workflow is in scope, what the baseline is, or which signal would count as real movement, then no scorecard in Chapter 9 will rescue the engagement after the fact. Strong entry does some of that work early, while the problem is still easy to define.

## Example Architecture Posture Snapshot

The early architecture posture does not need to be elaborate. It does need to be explicit enough to keep the engagement from drifting. A lightweight snapshot might capture only:

| Posture Element | Example |
| --- | --- |
| Systems likely in scope | Existing workflow system, case-management layer, platform APIs, reporting controls |
| Expected constraints | Control approvals, data lineage requirements, integration latency, exception handling complexity |
| Delivery stance | Reuse current platform services where possible, extend one shared service if needed, use a temporary bridge only where no viable reusable option exists |
| Questions to validate early | Which dependency is critical-path, which exception path is highest risk, and where operational readiness may fail even if the technical path works |

That level of clarity is usually enough for entry. The full execution rhythm, technical shaping, and deeper delivery tradeoffs belong later. What matters here is that the engagement enters delivery with enough shape to avoid false neutrality. As Chapter 7 will argue, the next step is not exhaustive architecture. It is making sure important choices remain legible once pressure starts to reshape them.

## What Good Entry Looks Like

A good start is not necessarily elegant. It may still contain uncertainty, political friction, and unresolved technical detail. What makes it good is that the uncertainty is now bounded. The team knows what outcome it is pursuing, who matters to the work, where the likely constraints are, what evidence it expects to leave behind, and how to tell whether the engagement is moving in the right direction. That is enough to begin with discipline.

Just as importantly, a good start creates a shared understanding of why the work exists. That sounds obvious, but it is often missing. Delivery teams may think they are building a capability. Sponsors may think they are solving a business problem. Platform teams may think they are testing reuse. Operations may think they are being asked to absorb process change. All of those perspectives can be partially true. Engagement entry is the moment where those truths must be aligned into one operating premise rather than allowed to diverge in parallel.

It is also the point where broad support becomes something more durable. The sponsor has agreed to real decisions. Stakeholders have accepted real asks. The team has named the first places where the institution will have to prove its seriousness. The work is decomposed clearly enough that progress can become visible. The first decision and workflow artifacts have an obvious home. That is why good entry matters so much. It does not just make the work clearer. It makes the work more real.

This is also why the chapter stops short of prescribing a full first-week execution rhythm. That rhythm matters, but it belongs to the next chapter, where embedded delivery begins in earnest. The responsibility of this chapter is narrower and more foundational. Before FDE can execute well, it has to enter well.

The institutions that do this well are not the ones with the most elaborate intake rituals. They are the ones that take the first phase seriously enough to remove ambiguity without replacing it with ceremony. FDE should do the same. Its advantage is not that it avoids structure. Its advantage is that it uses just enough structure to make execution real, legible, and easier to compound later.

The next chapter turns from how an engagement starts to how it runs. Once the frame is set, the real work begins: establishing the operating rhythm, surfacing blockers before they harden, building co-delivery trust with the domain team, and staying close enough to the work that the gap between technical capability and live workflow change actually closes.

<div style="page-break-after: always;"></div>

# Chapter 6: Embedded Delivery Operating Model

Chapter 5 defined the conditions under which an engagement is ready to begin. Chapter 6 is about what happens next. Once a forward-deployed engagement enters live delivery, the model either proves itself in practice or collapses into one of several familiar substitutes. It becomes advisory support. It becomes a shadow delivery team. It becomes a high-status coordination layer that still cannot move the seams. The difference is not determined by intent. It is determined by the operating model the team uses once the work is underway.

This is where the word embedded has to become concrete. In this context, embedded does not simply mean present, available, or invited to meetings. It means close enough to the work to shape real decisions in real time. It means operating with enough proximity to the domain, the workflow, and the technical path that ambiguity can be reduced before it hardens into delay. It also means staying close enough to institutional friction that blockers are surfaced while they are still manageable, rather than after they have already become program-level problems.

That kind of proximity is what turns FDE from informed support into execution leverage. Palantir's own public description of Forward Deployed Engineering is helpful here because it emphasizes engineers getting as close as possible to the problem while working in concert with core engineering rather than apart from it.^[SRC-043] That is a useful way to understand the model. Embedded delivery is not field isolation, and it is not headquarters control. It is close-range execution joined to a broader engineering and platform system. In an AI-native enterprise, that also means the FDE is not only embedded in the domain. It is simultaneously acting as a broker to the AI platform team, translating live domain friction into platform feedback, reusable capability requests, and, when necessary, direct contribution back into the platform.

The Barry McCardel essays sharpen this point in a useful way.^[SRC-050]^[SRC-051] Real forward deployment is not valuable because it is polite, highly responsive help. It is valuable because it stays close enough to reality to make the work useful under live conditions, even when that exposes product gaps, platform incompleteness, or organizational habits that are slowing the customer down. That can create friction. It is supposed to. What matters is whether the friction produces usable progress instead of drifting into local heroics or bespoke chaos.

## What Embedded Delivery Actually Means

Embedded delivery works best when the FDE team is inside the problem, but not pretending to own the whole world around it. The point is to join the domain team closely enough to accelerate delivery, workflow change, and decision quality, while still preserving clarity about who owns the surrounding systems, the long-term platform, and the institutional context that will remain after the engagement changes shape.

This is why co-delivery is a better phrase than takeover. In a healthy model, the forward-deployed team and the domain team are not running in parallel. They are working on one piece of live work from different positions of strength. The domain side carries business context, operational reality, and long-term local ownership. The forward-deployed side carries concentrated execution energy, cross-functional compression, and the ability to push through seams that are otherwise left unmanaged. In an AI transformation setting, it also carries the AI-native and platform-aware judgment that helps the team see which delivery problems are merely local and which ones are signaling a reusable platform gap. When that partnership works, the engagement moves faster without becoming detached from the institution that has to live with the result.

Team Topologies is useful here because it gives a clean language for interaction modes.^[SRC-038]^[SRC-039] Some work requires close collaboration for a defined period because the problem is still being shaped under live conditions. Some work can later shift toward a lower-friction service relationship once the boundary becomes clearer. Facilitation also matters, especially when a team needs help overcoming a specific obstacle rather than permanent assistance. That logic fits FDE well. High-bandwidth collaboration is often necessary early. It should not remain vague forever. If it does, embedding decays into confusion about ownership and dependency.

That is one reason bad embedding feels so expensive. The team stays close to everything, but without a clear operating stance. Domain engineers stop knowing which decisions are truly theirs. Platform teams cannot tell whether the forward-deployed work is exposing a reusable pattern or merely creating a local exception. Sponsors see activity, but accountability becomes blurry. The work may still move for a while, but it moves in a way that quietly creates dependence on the very model that was supposed to unlock capability.

## The Early Delivery Rhythm

Chapter 5 deliberately stopped before defining the first-week execution rhythm. This is where it belongs. Once the engagement has entered delivery, the team needs a rhythm that is fast enough to surface blockers early and stable enough to keep the work from fragmenting into disconnected streams of technical effort, stakeholder management, and workflow redesign.

The first week should not be consumed by ceremonial kickoff activity. It should be used to establish working contact with the live problem. The team needs to verify the outcome hypothesis against reality, confirm where the main delivery dependencies sit, pressure-test the architecture posture that was set at entry, and determine where decision friction is likely to emerge first. That usually means moving quickly into a short first delivery loop rather than waiting for a fully resolved future-state design.

The value of that first loop is not only technical progress. It is diagnostic progress. The team learns which assumptions survive contact with the domain, which stakeholders need more direct involvement, and which constraints are truly limiting versus merely anticipated. It also learns which issues are specific to the engagement and which ones are really platform questions in disguise. This is one reason agile organizations benefit from fast learning and decision cycles rather than waiting for full certainty before acting.^[SRC-040] FDE depends on the same principle, but in a more cross-functional and institutionally constrained setting.

That first loop should also create visible commitment. A sponsor should have to make at least one real decision. An operating team should have to expose at least one inconvenient workflow truth. A dependent team should have to clarify at least one meaningful boundary. If the first week produces only enthusiasm and status language, the engagement is still socially supported more than operationally real. Useful progress matters partly because it teaches the institution that the work is worth leaning into.^[SRC-051]

After that, the operating rhythm needs a dependable unblock cadence. Some blockers are technical. Some are workflow-related. Some are architectural. Some are organizational. The important point is that they cannot all be handled in the same place or at the same speed. A healthy embedded model creates regular moments where the team can distinguish:

- what should be solved inside the delivery loop
- what should be escalated to the sponsor or another decision maker
- what should be routed to platform or architecture partners
- what should be treated as a risk that needs explicit monitoring rather than immediate resolution

The rhythm matters because institutions do not naturally move at the pace required by high-friction delivery. Small, independent teams are effective partly because they can make many local decisions without waiting for a larger hierarchy, while still escalating what genuinely needs broader authority.^[SRC-041] FDE should work in the same spirit. If every material decision waits for a large meeting, the model loses its point. If nothing is escalated and everything is improvised locally, the model loses institutional trust. The operating discipline sits between those failures.

That same discipline should also shape the relationship to the platform team. Not every friction point belongs on the platform roadmap. Some should be solved locally inside the engagement. Some justify a temporary bridge because the reusable answer is not yet worth the cost. Others are the clearest signal the enterprise will get that a missing platform capability is now slowing real work. One of the practical jobs of an FDE is to help make that distinction in real time and to broker the right feedback back into the platform team before local workaround logic hardens into permanent fragmentation.

In practice, that brokering should happen on a regular cadence rather than as an ad hoc escalation. A healthy embedded delivery rhythm includes a standing moment â€” weekly or at the cadence of each delivery loop â€” where the team explicitly sorts friction into three categories: local problems to be solved within the engagement, temporary bridges to be documented and bounded, and genuine platform gaps to be surfaced upstream. Platform gaps should be communicated with enough specificity that the platform team can evaluate them as potential roadmap items rather than as field complaints. That means naming the workflow step, the expected reuse pattern, the workaround currently in place, and the cost of leaving the gap unresolved. When that signal is consistent and well-formed, the platform team gains a reliable mechanism for learning what the field actually needs. That is how repeated engagements can compound into a better platform rather than leaving each domain team to rediscover the same missing capability on its own.

## A Real Example Of Embedded Unblocking

Palantir's payments-processor repricing and collections case shows how a forward-deployed intervention can bring model-enabled decision support into a live operational workflow.^[SRC-047] The original problem was not simply that the organization needed more data or better reporting. The workflow was blocked because the decisions that mattered most depended on fragmented information spread across merchant activity, pricing, terminals, billing, fraud, and credit systems. Collections teams could not reliably determine where to focus internal effort, when to route accounts to third parties, or how to connect retention decisions to pricing risk.

What the forward-deployed team brought to the table was not just integration work. It connected the fragmented inputs into a usable decision surface and made model-driven judgment part of the operating path itself. Analysts could use models to route work more intelligently between internal collections teams and third parties, while sales teams could use the same environment to make repricing decisions tied to merchant retention.^[SRC-047] In other words, the intervention did not stop at exposing data. It brought model-supported decision-making into a workflow that had previously depended on fragmented human judgment.

What changed after that intervention was operationally significant. Collections teams could prioritize work with model support instead of relying on incomplete local views. Accounts could be routed more intelligently between internal and external channels. Sales teams could act on repricing and retention decisions inside the same environment rather than through disconnected judgment calls. The workflow moved from fragmented, manual prioritization to model-assisted operational execution.^[SRC-047] That is what good embedding looks like in practice. In this case, the differentiator appears to be the combination of domain embedding, platform-connected execution, and the ability to turn models into usable operational decisions.

The example also shows why embedded delivery earns more room only when it proves useful. A team that helped restructure the live decision path in that way would likely be trusted with deeper questions afterward. A team that only produced another analytic layer without changing the operating path would not. That distinction matters. In real institutions, mandate is usually earned one useful loop at a time.^[SRC-051]

## How To Measure Whether The Unblock Rhythm Is Working

A regular unblock rhythm creates a place for judgment instead of leaving every blocker to be handled as a separate improvisation. That should be measurable. The goal is not to create a reporting burden around blockers. It is to understand whether the operating model is actually reducing execution drag.

The most useful signals are usually:

| Measure | What it tells you |
| --- | --- |
| Blocker age | How long meaningful blockers remain unresolved after they are surfaced |
| Time to decision | How quickly the team gets a usable decision once a blocker requires escalation |
| Escalation conversion rate | Whether escalated issues produce a real owner, decision, or resolution path rather than more discussion |
| Blocked work-in-progress | How much active work is stalled by unresolved dependencies at any given time |
| Repeat blocker frequency | Whether the same class of blocker keeps recurring, which suggests the seam is being surfaced but not actually fixed |
| Unplanned idle time | How much delivery time is lost waiting for clarity, approvals, or cross-team coordination |

Those measures matter because they distinguish activity from flow health. A team can be extremely busy and still have a weak operating model if blockers linger, escalations fail to convert into decisions, and the same unresolved seams keep coming back. The unblock rhythm is working when blockers are surfaced early, routed clearly, and resolved fast enough to preserve delivery momentum, including the moments when a blocked workflow finally becomes usable enough to absorb model-supported decisions in practice rather than only in theory.

## How Co-Delivery Avoids Shadow Ownership

One of the easiest ways for embedded delivery to go wrong is for FDE to become a parallel organization around the work. This usually does not happen because anyone says that out loud. It happens because the forward-deployed team is capable, responsive, and unusually willing to absorb ambiguity. Over time, more and more unresolved problems stick to it. The team becomes the easiest place to route anything difficult. That may feel productive in the short term. It is usually corrosive over time.

The answer is not distance. The answer is clearer interaction design. The forward-deployed team should be close enough to move the work, but explicit about when it is collaborating, when it is facilitating, and when it is leaning on a more stable service or ownership model.^[SRC-038]^[SRC-039] That distinction matters because collaboration is expensive. It should be used where shared shaping is genuinely needed, not as a permanent default for every dependency. The same principle applies to the platform relationship. Good embedded delivery does not treat the platform as a magic dependency that should solve every local problem, but it also does not allow obviously reusable gaps to remain trapped inside one engagement simply because the local team found a workaround.

This is one place where Barry's culture essay is especially helpful.^[SRC-050] It pushes against the temptation to define FDE as a lower-friction coordination service whose job is to keep everyone comfortable while the customer waits. True forward deployment is more demanding than that. It sits close enough to the work to discover what the product, platform, or operating model is actually failing to handle. That does not justify endless exception-making. It does mean the team has to be willing to surface uncomfortable truths rather than quietly absorb them.

Palantir's public role descriptions are also helpful here. They present forward-deployed engineers as working side by side with customers on urgent operational problems and carrying end-to-end execution in live settings.^[SRC-046] That supports the idea that FDE has to be deeply engaged. At the same time, Palantir's broader platform and operating documentation makes equally clear that this work happens in concert with larger engineering and operational systems, not outside them.^[SRC-043]^[SRC-044] The lesson is not that FDE should own everything temporarily. It is that FDE should move hard problems through delivery without severing them from the teams and systems that make them durable, including the platform team that has to absorb reusable learning from the work.

## Decision Velocity and Unblock Mechanics

Embedded delivery only works if the team can compress the time between discovering a problem and getting a meaningful decision on what to do next. That is one of the most practical reasons to care about co-location, proximity, and direct stakeholder access. The goal is not speed for its own sake. The goal is to reduce the idle time created by uncertainty and fragmented authority.

McKinsey's work on agile organizations is useful here because it emphasizes empowered teams, fast decision cycles, and the idea that decisions should sit as close as possible to relevant information, with escalation reserved for what truly requires broader alignment.^[SRC-040]^[SRC-041] In an FDE context, that translates into a simple principle: let the embedded team solve whatever it can with the people closest to the work, and escalate only the decisions that cross a real seam of authority, risk, or institutional constraint.

That principle sounds obvious, but it requires discipline. Teams under pressure often drift toward one of two extremes. Either they escalate too much and slow everything down, or they escalate too little and discover later that local progress was built on assumptions no one else agreed to. The operating model has to make both extremes less likely. That is why cadence matters. A regular unblock rhythm creates a place for judgment instead of leaving every blocker to be handled as a separate improvisation.

Apollo's documentation is useful as operating context because it reflects a world in which software must move across mission-critical and regulated environments through compliance-aware change management rather than through idealized engineering shortcuts.^[SRC-044] The implication for FDE is straightforward. Embedded delivery has to be fast, but it also has to remain legible to the institution around it. Good unblock mechanics do not bypass reality. They move through it more deliberately. That includes being explicit about which blockers are local execution issues, which are institutional seams, and which are evidence that the platform itself now needs to evolve.

## Trust As An Operating Behavior

Trust is easy to describe badly in chapters like this. It can become a vague appeal to collaboration, empathy, or alignment, all of which may be true and still fail to explain why some embedded teams earn trust quickly while others do not. In practice, trust is usually built through repeated evidence. The team is reliable. It understands the problem. It makes sound tradeoffs. It does not hide risk. It resolves issues visibly. It makes the surrounding teams better rather than merely busier.

That is why trust in an FDE model is operational, not rhetorical. Domain teams trust the forward-deployed team when it proves technically credible and useful under pressure. Sponsors trust it when it tells the truth about progress and blockers rather than managing optics. Platform teams trust it when live delivery feedback improves the platform instead of turning into a standing excuse for careless exceptions or bespoke local demands. Control partners trust it when accountability is clearer after the team arrives, not blurrier.

Commitment matters here too, but in a grounded way. Teams do not earn deeper access, faster decisions, or broader latitude because someone announces the importance of the engagement. They earn it by being useful repeatedly enough that the surrounding institution starts leaning into the relationship. That is one of the clearest practical lessons from Commitment Engineering.^[SRC-051] The team proves something small, then something harder, then something more consequential. Over time, trust becomes not just an emotional judgment, but an operating shortcut. People involve the team earlier. Escalations convert faster. More of the institution is willing to move with less defensive delay.

Co-ownership is part of this. McKinsey's work on agile change highlights that close collaboration between business and technology can accelerate decision speed when teams are organized around real delivery rather than handoffs.^[SRC-042] That is relevant here because embedded trust is often built when people can see decisions being made in the same room as the problem, rather than disappearing into sequential queues of review and interpretation.

Trust also has an anti-pattern. Some teams try to build it through accommodation alone. They avoid conflict. They say yes to every local request. They quietly absorb every ambiguity rather than forcing clarity. That may look collaborative for a while. It usually ends with the team carrying too much, saying too little, and losing credibility when the work inevitably slows. Real trust is built by being dependable and useful, not by becoming a low-friction place to hide unresolved problems.

## What Good Embedded Delivery Feels Like

When embedded delivery is working, the engagement does not feel calm in the abstract. It feels coherent under pressure. People know where decisions should go. The team is close enough to the workflow that issues are seen early. Sponsors are involved when needed rather than constantly. Domain teams do not feel displaced, but they also do not feel abandoned to work through every seam on their own. Platform and architecture partners are engaged in ways that create progress rather than endless translation loops.

Most importantly, the work begins to develop its own forward motion. Not because the institution suddenly becomes simple, but because the operating model is finally strong enough to keep ambiguity from multiplying faster than the team can reduce it. That is the real promise of embedded delivery. It is not heroics. It is disciplined proximity applied at the point where execution usually breaks down.

As embedded work accelerates, it inevitably surfaces a different class of decision: not whether to move, but how to make technically sound choices under delivery pressure. Should the team reuse an existing platform service that does not quite fit, or extend it? Should it build a temporary bridge because the right answer is not ready in time? Should it defer an architectural concern that is real but not yet critical? Those questions are not afterthoughts. They are the decisions that determine whether the gains of embedded delivery hold or quietly fragment into bespoke local complexity. That is the problem the next chapter addresses.

<div style="page-break-after: always;"></div>

# Chapter 7: Architecture Philosophy: Production Over Purity

Chapter 6 described how forward-deployed work moves once an engagement is live. The next question is what happens when that work runs into architecture. In theory, architecture is where coherence, reuse, resilience, and long-term maintainability are protected. In practice, it is also where a meaningful share of transformation work slows down. The issue is not that architecture is unnecessary. The issue is that architecture can become detached from delivery conditions and start optimizing for a future-state neatness that arrives too late to matter.

That is the problem this chapter addresses. Forward Deployed Engineering needs an architecture philosophy that is serious enough to protect long-term value and pragmatic enough to get important workflows into production while the opportunity still matters. That philosophy is what I mean by production over purity. It does not mean cutting corners as a matter of style. It means judging architecture partly by whether it helps real work become usable, governable, and durable under live conditions.

This matters because architecture is not just a technical design exercise in an FDE model. It is part of the execution path. A workflow stalls because the cleanest reusable component does not exist yet. A control-sensitive change cannot wait for a future platform milestone. A domain needs a bridge into a shared service that was designed for a different context. A team can see the long-term right answer, but the time required to reach it would cost the institution too much near-term value. Those are architectural moments, not just delivery inconveniences.

The mistake is to pretend there are only two respectable responses. One is purity: refuse to move until the reusable, elegant, future-state solution is ready. The other is recklessness: ship whatever works locally and let the mess accumulate later. Neither response is good enough. FDE needs a third posture, which is disciplined architectural pragmatism. That posture accepts tradeoffs explicitly, uses temporary structures when necessary, and keeps local decisions legible enough that they can either be retired, absorbed, or generalized later.^[SRC-054]^[SRC-055]^[SRC-056]

Chapter 5 already argued that serious engagements should enter delivery with some idea of how important decisions and evidence will remain visible later. This chapter picks up the architecture side of that promise. The point is not to bolt governance onto delivery after the fact. The point is to make architectural judgment traceable enough that speed does not quietly turn into institutional amnesia.

## What Production Over Purity Actually Means

Production over purity does not mean that architecture stops mattering once delivery pressure rises. It means that architectural judgment must remain accountable to business value, workflow reality, and time. Fowler and Cartwright's argument that business value should itself be treated as an architectural attribute is especially useful here.^[SRC-059] If that is true, then architecture cannot be judged only by internal coherence, elegance, or anticipated reuse. It must also be judged by whether it protects and accelerates the workflows where value is actually concentrated.

That changes the center of gravity. A good architectural choice is no longer just the one that looks most orderly in a long-range target diagram. It is the one that best balances present value, future reuse, technical integrity, and institutional constraints. Sometimes those considerations point in the same direction. Often they do not. Architecture then becomes a tradeoff problem, not a purity test.^[SRC-058]

This is one reason forward-deployed work should be uncomfortable for institutions in the right way. It exposes where the existing platform is insufficient, where standards are too rigid for the actual shape of the work, and where the cost of waiting for the ideal answer is not abstract but operational. Barry McCardel's FDE-culture essay is useful on this point because it pushes against the polite fiction that field teams exist only to translate customer need into existing product pathways.^[SRC-050] Sometimes the field is where the platform learns what it is still missing.

That does not mean local pressure should always win. It means local pressure is evidence. The question is whether that evidence points to a reusable gap, a bounded temporary bridge, or a local demand that does not deserve to reshape the platform. Good architecture judgment is what makes those distinctions visible.

It also means the reasoning cannot disappear the moment the meeting ends. In this model, pragmatic architecture includes a lightweight record of what choice was made, what tradeoff justified it, what constraints were accepted, and what would cause the team to revisit the decision later. Without that trace, even a sensible tradeoff becomes harder to govern once the engagement speeds up or the people involved change.

## The Four Decision Modes

In practice, most forward-deployed architecture decisions fall into four broad modes:

- `Reuse`
- `Extend`
- `Bridge`
- `Defer`

These are not a scoring model. They are a decision lens for reasoning about what kind of architecture move the work actually requires.

| Mode | When it fits | Main advantage | Main risk | Discipline required |
| --- | --- | --- | --- | --- |
| Reuse | Existing platform capability is close enough to support the workflow with limited adaptation | Preserves coherence and reduces bespoke complexity | Teams force a poor fit because reuse feels politically safer | Be honest about whether the capability truly fits the workflow |
| Extend | Shared capability is real but missing something material that would help this and future use cases | Converts field pressure into platform improvement | The extension becomes too engagement-specific to generalize cleanly | Define the reusable shape of the enhancement clearly |
| Bridge | A bounded temporary structure is needed because the right reusable answer is not ready in time | Preserves delivery momentum without pretending the platform is complete | The bridge quietly becomes permanent and fragments the architecture | Make the bridge explicit, time-bounded, reviewable, and easy to revisit |
| Defer | The architectural move is not yet worth the complexity or is not on the critical path to value | Prevents overbuilding and premature abstraction | Teams ignore a real constraint until it becomes expensive later | Record the decision and the conditions under which it should be revisited |

This lens works because it prevents architecture conversations from collapsing into vague arguments about whether a team is being too fast or too rigid. The better question is what mode the decision actually belongs to. Once that is clear, the tradeoffs become easier to reason about.

Thoughtworks' evolutionary architecture work is helpful here because it argues that many architecture decisions should be made at the last responsible moment, when the team has the best available information, provided the important architectural characteristics are being protected explicitly.^[SRC-056] That principle maps well to FDE. Delaying a decision is not the same as avoiding a decision. It is often the right move when the team can name what must be preserved and what can still evolve.

## Reuse, Extend, Bridge, and Defer in Practice

`Reuse` should be the default instinct, but not the default theater. Institutions often reward the language of reuse more than the reality of fit. Teams say they are reusing the platform when they are actually forcing a workflow into the wrong abstraction because it is politically easier than admitting the current platform does not yet support the work well. True reuse is valuable because it shortens delivery and strengthens coherence. False reuse creates hidden friction that reappears later as exception handling, user workarounds, or quiet resentment from the operating team.

`Extend` is appropriate when the field is revealing a real platform gap that is likely to recur. This is one of the places where FDE and platform teams should form a productive partnership. The forward-deployed team brings evidence from live work. The platform team decides how that evidence should become a reusable capability. The danger is that every engagement starts describing its own needs as reusable. Good extension discipline therefore requires the team to articulate what pattern is actually general and what remains local to the current domain.

`Bridge` is the most sensitive mode, and often the most necessary. Fowler's technical debt quadrant is useful here because it gives a disciplined way to talk about temporary compromise.^[SRC-054] A bridge is justified when it is a prudent response to real delivery conditions, not a reckless attempt to dodge architecture altogether. Fowler's sacrificial-architecture thinking is also useful because it reminds us that something can be intentionally temporary without being carelessly built.^[SRC-055] A bounded bridge should still have internal quality. It should still be legible. It should still make later replacement possible. What makes it temporary is not sloppiness. It is the explicit understanding that the current value of speed outweighs the immediate cost of perfect reuse.

`Defer` is underrated. Teams under pressure often feel they must resolve every visible architecture concern immediately. That instinct can create needless drag. Some issues are real, but not yet decisive. Some abstractions are imaginable, but not yet worth the cost. Some integrations will matter later, but not on the current path to value. Deferment is healthy when it is explicit, recorded, and tied to conditions for revisiting it. Google's ADR guidance is useful here because it makes architecture decisions traceable rather than conversationally disposable.^[SRC-057]

## Why Decision Traceability Matters

Production-over-purity thinking becomes harder to trust if every architectural compromise survives only in memory. A team may know why it chose a bridge, why it deferred a larger redesign, or why reuse was judged "good enough" in the moment. Six months later, another team inherits the result without the reasoning. The bridge looks arbitrary. The extension looks bespoke. The deferred issue looks forgotten. At that point even a disciplined tradeoff can be misread as sloppiness.

That is why lightweight decision traceability belongs inside good architecture judgment rather than outside it. An architecture decision record is not valuable because it satisfies process. It is valuable because it keeps the reasoning attached to the artifact. It tells the next reader what options were considered, what tradeoff was chosen, what conditions made that choice sensible, and what should cause the decision to be reopened later.^[SRC-057]

The record can stay light. In most cases it does not need a heavyweight review packet. It needs enough structure that the decision remains legible under pressure. For a bridge, that usually means naming the constraint that forced it, the intended lifespan, the review trigger, and the likely destination: retire, absorb, or replace. For a defer decision, it means recording what concern was postponed and what signal would make postponement no longer acceptable. For an extension, it means being explicit about the reusable pattern the team believes it is seeing rather than merely calling the work strategic.

This is one of the places where coding assistants can change the economics of discipline. A few years ago, many teams would have agreed with the logic and still quietly skipped the practice because the maintenance cost felt too high. That excuse is weaker now. Assistants make it easier to draft, update, summarize, and connect these records inside normal engineering flow. The important point is not that the assistant writes the architecture. It is that the cost of keeping the reasoning visible has fallen enough that more institutions can insist on it. Appendix I will cover practical implementation patterns. The chapter's point is narrower: if the team cannot see its own architectural reasoning later, it is moving faster than it can govern.

## Why Temporary Bridges Need Discipline

Temporary bridges are where this chapter can go wrong if it is read carelessly. A bridge is not permission to accumulate random debt and call it pragmatism. It is a bounded response to a mismatch between delivery timing and platform readiness. That is why the discipline around a bridge matters as much as the bridge itself.

A justified bridge should meet at least four conditions. It should solve a real delivery constraint that is blocking meaningful value. It should be explicit that the structure is temporary rather than silently normalized. It should preserve enough modularity that replacement is possible. And it should have a visible review point where the team decides whether to retire it, absorb it into the platform, or replace it with something stronger.

AWS's phased modernization guidance is helpful here because it normalizes staged change and interim states as part of responsible modernization rather than as proof of architectural weakness.^[SRC-060] The institution does not need every target-state element on day one. It needs a credible path from today's constraints to tomorrow's stronger architecture. A good bridge lives inside that path. A bad bridge becomes a substitute for having one.

The same logic applies to enforcement. "Enforcement" here should not suggest a bureaucratic gate designed to slow delivery down. It means that a few architecture commitments should have a visible way to resurface later. A bridge should have a review trigger. A defer decision should have a revisit condition. A locally accepted exception should have an owner. Without those mechanisms, even a well-recorded decision can quietly become permanent through neglect.

## Anti-Patterns To Avoid

The easiest way to clarify this philosophy is to contrast it with the failure modes it rejects.

| Anti-pattern | What it sounds like | What it causes |
| --- | --- | --- |
| Purity | "We should wait until the future-state reusable architecture is ready." | Valuable work misses its window while coherence is protected in theory |
| Shortcutting | "We can clean this up later if it becomes a problem." | Reckless debt accumulates without bounded ownership or replacement logic |
| Bespoke drift | "This is just a special case for this engagement." | Local exceptions quietly become a fragmented shadow architecture |

These are different problems, but they share a common weakness. Each one breaks the link between architecture and responsible execution. Purity ignores the cost of waiting. Shortcutting ignores the cost of disorder. Bespoke drift ignores the cost of failing to generalize useful learning.

What the chapter is arguing for instead is a discipline of explicit tradeoffs. Microsoft's Well-Architected guidance is helpful here because it treats tradeoffs as normal and unavoidable across architecture qualities, rather than as a sign that something has gone wrong.^[SRC-058] That is the mature posture FDE needs. Architecture is not the art of avoiding tradeoffs. It is the art of making them consciously enough that value, integrity, and future adaptability are all visible in the decision.

## Architecture As A Learning System

One reason this chapter should stay generally enterprise-architectural rather than narrowly AI-platform specific is that real initiatives rarely sit on one platform alone. They cross workflow systems, case-management tools, control layers, data products, AI services, and operational interfaces. The architecture problem is therefore larger than any single platform team. What FDE brings is not loyalty to one platform. It brings a habit of making architecture answerable to the live path from fragmented system reality to usable production outcome.

That also means architecture should be treated as a learning system. The field reveals where standards are strong, where abstractions are premature, where reuse is real, and where the platform is still missing a capability that the organization now clearly needs. Palantir's architecture-center framing and Barry's FDE-culture argument converge here.^[SRC-043]^[SRC-050] Both imply that the point of staying close to the work is not simply to deliver around the platform, but to help the broader engineering system learn what it should become.

This is why architecture decisions should be recorded, revisited, and, when necessary, reversed. An architecture decision record is not enough on its own, but it is useful because it forces the team to name the options it saw, the tradeoff it chose, and the conditions under which that decision should be reopened.^[SRC-057] That is a much better discipline than relying on institutional memory and post hoc justification.

And this is also why artifact discipline should not be treated as a sidecar to architecture. A team that can retrieve prior bridge decisions, compare extension patterns across engagements, and see which deferred issues later became expensive has a much better chance of evolving the platform intelligently. A team that relies on recollection and folklore does not. Appendix I will cover the practical operating patterns behind that discipline. The architectural point is simpler: traceability is one of the ways the institution learns.

When that learning remains visible, it can start to compound. Bridges become easier to retire because the institution remembers why they existed. Repeated extensions become easier to recognize as genuine platform patterns rather than one-off demands. Deferred concerns are easier to revisit before they become expensive. Over time, that creates a useful flywheel: better traceability improves platform learning, better platform learning reduces avoidable local workaround, and the next engagement begins from a stronger architectural baseline than the last one did.

## What Good Judgment Feels Like

Good architectural judgment in an FDE model does not feel doctrinaire. It feels precise. The team knows what must remain stable, what can evolve, and what is being temporarily tolerated for the sake of speed. It can explain why a reusable component is good enough, why an extension is worth making, why a bridge is justified, or why a decision can safely wait. It does not hide behind purity language when the real issue is delay. It does not hide behind urgency language when the real issue is a lack of discipline.

That is what production over purity is trying to protect. Not speed at any cost. Not architecture at any cost. The aim is a stronger form of technical judgment, one that understands that architecture only creates value when it helps the institution reach usable, durable outcomes before the opportunity has passed.

That connection between architecture and usability is not incidental. The shape of the system that reaches production, whether the happy path was designed for a demo or for the friction of real work, whether exception handling has a real home or routes people back to manual processes, directly determines whether users can rely on it in practice. Architecture that is technically coherent but operationally mis-fitted creates the conditions for adoption failure as reliably as bad engineering does. That is the problem the next chapter takes on directly.

<div style="page-break-after: always;"></div>

# Chapter 8: Adoption Engineering

By the time an enterprise says an AI initiative is "in production," two very different realities may exist at once. In one reality, the technical system is live, reachable, and functioning. In the other, the actual path of work has barely changed. People still rely on older judgment loops. Exceptions still route around the new path. Managers still interpret usage as success while operators quietly preserve the familiar workflow underneath it. This is why technical delivery and adoption so often diverge. A system can launch successfully and still fail to matter.

That is the problem this chapter addresses. Adoption is too often treated as a downstream concern, something to be handled after the system is built through communications, training, or visible rollout activity. That framing is too weak. In enterprise AI, adoption is not just a persuasion problem. It is a workflow-design problem, a trust problem, an exception-handling problem, and a behavioral problem. It has to be engineered into the delivery path itself.

This is why I use the term adoption engineering. The point is not to rebrand change management. The point is to name a harder discipline. Traditional change-management activity often begins after the system or workflow is largely defined. It works on understanding, buy-in, communication, and readiness. Those are real needs. They are simply not enough if the operating path itself is still badly designed. Adoption engineering begins earlier. It asks whether the system actually fits the work, whether users know when to rely on it, whether exceptions have a real home, whether incentives support the new path, and whether the operating environment makes new behavior more viable than old behavior.

This distinction matters because adoption work is often structurally under-served even when many capable functions are already involved. Product may define the intended outcome. Delivery may move the build. Change teams may support understanding and readiness. Operations may describe the current-state pain. Platform teams may deliver the technical capability. Yet the work of redesigning the live operating path often still falls between them. No one role is clearly mandated to carry workflow redesign, exception-path redesign, trust calibration, and technical adjustment together under delivery pressure. That is why adoption work so often sounds obvious in hindsight and still remains incomplete in practice.

The practical answer is a tighter build-feedback-iterate loop. Someone has to stay close enough to the live workflow to see whether the technical layer is actually changing the path of work or merely sitting on top of it. If a user has to leave the system to complete the most important step, if the exception path is still manual, if the new tool imposes more explanation cost than it removes, or if the institution still rewards the old behavior, adoption has not really begun. The system may exist. The workflow has not yet moved.

## Why Technical Success And Adoption Diverge

The easiest way to misunderstand adoption is to assume that once a technically sound system is launched, adoption becomes a matter of exposure and messaging. That assumption breaks down quickly in enterprise environments because work does not happen in the abstract. It happens through habits, handoffs, decision rights, and systems that people already know how to survive.

Strong and Volkoff's work on organization-enterprise system fit is useful here because it explains that systems fail not only when they lack features, but when they misfit the organization across data, usability, control, role, and process dimensions.^[SRC-061] That is the first major lesson for this chapter. Adoption is not just about whether a capability exists. It is about whether the capability fits the real shape of the work well enough to become the path people actually use.

That distinction matters. A system can look successful in coverage terms while still failing in enablement terms. It may technically support the intended workflow while making the lived work slower, more brittle, or more cognitively demanding. That is one reason so many enterprise initiatives produce surface usage without durable behavior change. The tool is present. The path is still wrong.

Resistance should also be understood more seriously than organizations usually allow. Resistance is often treated as a cultural issue or a communication problem. The ERP literature suggests a more useful framing. Resistance often comes from perceived risk, habit, interaction burden, and the real cost of changing how the work gets done.^[SRC-062] In other words, people are not always resisting because they are conservative. They are often resisting because the new path is not yet trustworthy, legible, or worth the change it demands.

## What Adoption Engineering Means

Adoption engineering means designing the conditions under which a new system becomes the preferred and reliable path of work. That includes the system itself, but it also includes the surrounding operating conditions. Does the workflow fit? Are the right exceptions handled? Does the new path reduce effort where it claims to? Are users asked to trust the system blindly, or are they given enough evidence to rely on it appropriately? Do local incentives support the new behavior, or quietly punish it?

This is why adoption engineering sits partly inside delivery, not outside it. It should influence:

- what gets built
- how the workflow is redesigned
- where the first usable boundary sits
- how exceptions are handled
- how the user learns when to rely on the system
- what signals count as real progress

That is a broader and more demanding responsibility than launch support alone. It is also why technical teams should care about it. If a system does not change behavior in the live workflow, then a large part of its intended value remains hypothetical no matter how impressive the underlying engineering is. In practice, this means adoption has to be shaped through repeated loops of delivery, observation, adjustment, and renewed use. The point is not to launch and persuade. The point is to make the workflow more usable, learn from where it still breaks, and iterate until the new path becomes easier to rely on than the old one.

## A Compact Model Of Adoption Failure

Most adoption failures in this context can be understood through five recurring breakdowns:

| Failure mode | What goes wrong |
| --- | --- |
| Workflow misfit | The system does not fit the real path of work closely enough to become the default operating route |
| Trust miscalibration | Users either distrust the system too much to rely on it or are asked to trust it without enough basis for appropriate reliance |
| Exception collapse | The main path is designed, but edge cases and exception handling still route people back to manual work |
| Incentive conflict | The institution still rewards old behavior, risk avoidance, or local workarounds more than the new path |
| Rollout theater | The organization mistakes launch activity, access, or surface usage for real behavioral change |

This model is useful because it keeps the chapter practical. Adoption failure is rarely caused by one thing alone. More often, the system launches into a workflow that still favors the old behavior, and the organization interprets weak uptake as a training or communications problem instead of a design problem.

## Trust Should Mean Appropriate Reliance

One place where this chapter needs precision is trust. Generic trust language is too vague to be useful. The automation literature gives us a better concept: appropriate reliance.^[SRC-063] People do not need to "trust the AI" in some global emotional sense. They need to know when to rely on it, when to question it, and how it behaves under the conditions that matter in their work.

That is a much better adoption frame because it ties trust to actual behavior. Lee and See argue that the central issue in automation is not trust in the abstract, but whether reliance on the automation is appropriate to the task and the context.^[SRC-063] Benda and Novak carry that logic into AI more directly and argue that we should design for appropriate reliance rather than blanket trust.^[SRC-064] That is exactly the kind of thinking enterprise AI needs.

In enterprise terms, this means operators need to know when the system is good enough to rely on, managers need to know when using it is institutionally safe, and reviewers need to know what happens when the system encounters a difficult case. Without that clarity, trust remains too vague to guide behavior, and non-adoption remains rational.

This matters because many adoption failures are really reliance failures. Users do not know when the system is dependable. They cannot see why it produced a recommendation. They do not know what happens when the system encounters an unusual case. Or they are expected to rely on it in ways that feel irresponsible given the surrounding accountability structure. Under those conditions, non-adoption is often rational.

An adoption-engineering mindset therefore asks different questions than a rollout mindset does. Instead of asking whether users have been trained, it asks whether users can tell when the system is reliable enough to use. Instead of asking whether a dashboard was launched, it asks whether the decision path has become more legible and more usable. Those are harder questions, but they are much closer to the truth.

## Rollout Signals Versus Real Adoption Signals

One of the most useful distinctions in this chapter is the difference between rollout and adoption. Chapter 1 framed this at the program level: motion metrics such as pilots launched, working groups formed, and platform capabilities released are not the same as value metrics such as workflow step reduction, adoption depth, and measurable operating improvement. The same distinction reappears here at the workflow level, where it becomes even harder to ignore because the evidence is closer to the ground.

| Rollout signal | Real adoption signal |
| --- | --- |
| Users have access to the system | Users rely on the system in the live path of work |
| Launch communications were sent | The workflow actually changes in daily operation |
| Training was completed | Users can handle normal cases and exceptions through the new path |
| Usage or logins increase | Old workarounds and shadow processes begin to shrink |
| A demo or pilot was well received | Managers and operators make decisions differently because the system is now part of the operating loop |
| Teams say the tool is promising | The tool becomes the practical default under real conditions |

This distinction is supported by the implementation-behavior literature. The move from awareness to adoption is not automatic.^[SRC-066] Exposure, sensitization, and even positive sentiment can all exist without a real shift in behavior. That is why this chapter should be careful about usage metrics. Usage can matter, but only when interpreted in the context of actual workflow change.

Executives should therefore watch for changed operating behavior, shrinking workaround volume, and increasing appropriate reliance on the new path, not just rollout completion or rising access counts. The fuller value-proof logic belongs in Chapter 9, but the measurement mistake starts here.

## Workflow, Exceptions, And Incentives

The most underrated adoption variable is often exception handling. Teams frequently design the happy path well enough to demonstrate value, then leave the awkward cases unresolved. That is partly because the happy path is always the easy path. It is the cleanest version of the workflow, the easiest one to make look successful in a demo, and the least representative of the operational reality where adoption is actually won or lost. But awkward cases are where real work often lives. If the system cannot support the exceptions people deal with daily, then the organization is quietly teaching users that the old path remains necessary.

The political reality matters too. Exception-path redesign often surfaces accountability questions that institutions prefer to leave diffuse. Someone has to decide who owns the edge case, who can override the system, who carries the risk when the system behaves unexpectedly, and who absorbs the extra burden while the new path is stabilizing. That is one reason the happy path dominates. It is not just easier technically. It is safer politically.

The same logic applies to incentives. An operating team may be told to use a new system, but if the institution still rewards speed achieved through old workarounds, or punishes visible reliance on a system whose accountability is not yet clear, then adoption will stay fragile. The implementation literature is useful here because it ties uptake not only to usability and value proposition, but also to organizational readiness and the real context in which the intervention must be used.^[SRC-065]

This is one reason adoption engineering belongs close to delivery. It takes embedded proximity to see where the new path is adding burden, where exceptions still escape, where trust is justified or undermined, and where the operating incentives still point backward. That same proximity is what makes a tight feedback loop possible. The team can see the friction, adjust the workflow or system quickly, watch how users respond, and keep iterating until the new path becomes operationally credible.

## How Commitment Relates To Adoption

Commitment engineering and adoption engineering are closely related, but they are not identical. Commitment is about whether sponsors, managers, operators, and partner teams progressively invest more belief, time, decisions, and institutional backing in the work. Adoption is about whether the path of work itself actually changes.

The relationship matters because each strengthens the other. A workflow that becomes visibly more useful can earn deeper commitment from sponsors and users. Stronger commitment can create the political and operational room needed for adoption to spread. But they should not be collapsed into one concept. A sponsor can be highly committed to a program that still has weak workflow adoption. A workflow can begin to show real adoption in one area even before the broader institution has fully committed to the model.

For this chapter, the more important point is that commitment often deepens when adoption becomes visible. Once users can rely on the system appropriately and the workflow begins to change for real, the surrounding institution starts treating the work differently. That is one reason adoption matters so much to mandate later on.

## What Real Adoption Feels Like

When adoption is real, the change is visible in operating behavior. The new system becomes the path people use under normal conditions. Exceptions have a home. Managers trust the metrics because they reflect real work, not presentation activity. Operators stop describing the system as the new tool and start treating it as part of how the work is done.

That does not mean resistance disappears. It means the balance has shifted. The new path is now more usable, more trustworthy, and more institutionally supported than the old one. That is the real goal of adoption engineering. Not a successful launch. Not a persuasive narrative. A changed path of work that holds under live conditions.

Once that change is visible, a harder question follows: how does the institution recognize it as proof? How does changed operating behavior translate into the kind of evidence that earns durable executive backing rather than just positive sentiment? That is the question the next chapter takes up directly.

<div style="page-break-after: always;"></div>

# Chapter 9: Proving Value and Securing Mandate

By this point in the book, the case for Forward Deployed Engineering should be clear. Enterprise AI programs fail less often because nobody bought models or platforms and more often because the work never fully crosses into changed operations. That is why FDE exists. But that still leaves a harder executive question unanswered. How does the model prove that it deserves durable backing?

That question matters because technical success and economic success are not the same thing. A team can ship a capable system, integrate it into production, and still leave the institution unconvinced that anything important has changed. Usage may rise. Stakeholders may speak positively about the work. A lighthouse may even look successful in delivery terms. Yet if the workflow has not changed meaningfully, if the operating metrics have not moved, or if the business effect remains ambiguous, the mandate stays fragile. The institution sees promise, not proof.

That is the core problem this chapter addresses. FDE does not earn its mandate by sounding strategically important. It earns its mandate by making value visible in a form that executives can trust. That means the chapter cannot stop at broad language about transformation impact. It has to define what should be measured, how those measures fit together, how those measures should be interpreted when attribution is messy, and why some signals justify durable backing while others merely create reporting motion.

The first discipline is to stop treating all signals as equally meaningful. Many AI initiatives are measured through the easiest available evidence: model accuracy, release dates, number of users provisioned, pilot completions, or hours saved in isolation. Some of those signals matter. None of them is sufficient on its own. Deloitte's recent work on mature AI adopters is useful here because it shows that firms capturing more digital value track broader KPI sets and look beyond narrow efficiency claims toward customer, growth, and monetization outcomes.^[SRC-067] MIT CISR makes a similar point in more structural language: AI creates value when technical assets are assembled with complementary organizational resources rather than treated as isolated tools.^[SRC-070] In other words, value proof has to connect the system to the operating environment around it.

That is also why Chapter 8 matters so much here. Adoption is not a soft afterthought to value realization. It is one of its preconditions. If the path of work has not changed, then most value claims remain hypothetical no matter how elegant the technical stack may be. BCG's 2025 AI-at-work research reinforces that point by arguing that organizations create more value when they reshape workflows rather than layer AI onto unchanged routines.^[SRC-069] The Harvard Data Science Review article on agent-centric enterprises pushes the same logic further: the largest gains appear when organizations redesign the workflow around the new capability rather than placing the capability on top of a human-centered process that still governs the real work.^[SRC-073] That means FDE needs a stronger measurement logic than ordinary project delivery. It has to prove not only that something shipped, but that the workflow changed, that the change mattered, and that useful learning traveled back into the surrounding system.

## A Hierarchy Of Value Evidence

The most practical way to organize this is as a hierarchy of evidence. The point is not to create a theoretical ladder for its own sake. The point is to help executives distinguish between early signal and credible proof.

The story usually begins with something tangible: a workflow step that is actually live, usable, and no longer trapped in design decks or pilot theater. That matters. Many AI efforts never even get that far. But shipping something real is only the opening move. A deployed system proves that the team built. It does not yet prove that the institution improved.

The next question is whether the work has entered the bloodstream of the operation. Are people relying on the new path in live conditions? Are exceptions being handled through it rather than routed around it? Is the old workaround beginning to lose its grip? This is where Chapter 8 becomes operationally important. If adoption remains weak, value proof remains weak too.^[SRC-001]^[SRC-069]

Once the workflow is genuinely being used, the burden of proof shifts again. Now the question is whether the operating path itself is improving in ways that can be observed: cycle time, exception handling, throughput, quality, decision latency, manual effort. This is the point where the chapter stops talking about the presence of a system and starts talking about the consequences of that system.

From there, the conversation moves into economics. Has the operational improvement translated into something a business leader would recognize as meaningful: reduced cost, avoided loss, faster revenue capture, lower risk exposure, better margin protection? Not every engagement will express that value in the same way, and early estimates will often remain directional for a while. Still, without some credible economic interpretation, the work remains vulnerable to being treated as promising infrastructure rather than measurable transformation.

Then comes a form of value that many organizations undercount. Did the engagement leave the surrounding platform stronger than it found it? Did it create a reusable component, a measurement method, a workflow pattern, or a clearer platform capability that makes later work faster, cheaper, safer, or easier to adopt? Some of the most important returns in an FDE model do not stop at the boundary of the first engagement. They surface later, when field friction has been converted into shared capability.

Only after enough of those results accumulate does the mandate question truly come into view. At that point, the institution is no longer judging one successful project. It is judging whether a pattern has emerged: repeated adopted workflow change, credible economics, stronger shared capabilities, and evidence that the model deserves to be funded and governed differently across a portfolio.

This hierarchy matters because it creates discipline around what different metrics are actually proving. A model-improvement metric may help explain shipped capability. Adoption penetration may help prove that the workflow is moving. Cycle-time and quality metrics may help prove operating change. Revenue enablement, cost avoidance, or loss reduction may help prove economic effect. Reuse and platform-adoption measures may help prove shared platform value. Cross-engagement roll-up measures may help prove portfolio mandate. The mistake is to pick one metric from one layer and let it stand in for the whole story.

## Why Activity Metrics Are Not Enough

The easiest way to lose the mandate argument is to confuse activity with value. This happens constantly in AI programs because activity is visible early and value is often visible later. Leaders can count pilots, demos, launches, and attendance in training sessions long before they can confidently count changed economics. That creates a temptation to over-read early evidence.

OECD's work on AI adoption in firms is useful here because it highlights why organizations struggle to move from interest to value. Managers often struggle to map AI to real workplace problems, uncertainty around return on investment remains high, and many firms underestimate the enterprise-wide changes required for AI to matter in practice.^[SRC-072] Those are not minor obstacles. They are exactly the conditions under which activity metrics become seductive. If an institution is unsure how value should appear, it will often reward motion because motion is easier to recognize than operating change.

This is why target setting matters so much. If the intended change is vague, the eventual scorecard will be vague too.^[SRC-034] A team that begins with an abstract ambition such as "improve customer service with AI" will usually end up reporting generic activity. A team that begins with a concrete outcome hypothesis such as "reduce average analyst handling time in the highest-friction step without increasing exception backlog" has a much better chance of proving value in a form that survives scrutiny. Clear targets do not guarantee impact, but weak targets almost guarantee ambiguous evidence.

## Measuring Embedded Work Without Pretending Perfect Attribution

One legitimate objection to all of this is that embedded work is difficult to measure cleanly. FDE teams do not usually operate inside laboratory conditions. They work inside messy client or business environments where outcomes are co-created with domain leaders, operators, platform teams, control functions, sponsors, and sometimes parallel transformation efforts. It would therefore weaken the chapter to pretend that FDE can always prove value through strict attribution.

The better standard is credible contribution. The contribution-analysis literature is useful here because it argues that in complex environments the question is often not whether one intervention can claim exclusive causality, but whether the available evidence supports a credible account of how that intervention contributed to the observed result.^[SRC-078] That is much closer to the reality of enterprise AI delivery. FDE is rarely the sole cause of a gain. It can still be the concentrated intervention that makes the gain measurable and operationally real across seams that otherwise remain unmanaged.

In practice, that means the chapter should advocate a bounded measurement method:

- define the target workflow clearly
- baseline the key operating measures before intervention
- track the first live change in that workflow rather than a vague enterprise effect
- translate local improvement into economic terms carefully and explicitly
- record confidence levels and known confounders
- assign a business-side benefit owner rather than forcing the FDE team to claim sole ownership of realized outcomes^[SRC-075]

That last point matters. Benefits realization is strongest when accountability is clear. PMI's work on benefits ownership argues that mature organizations make business ownership explicit even when the delivery team is essential to creating the conditions for value.^[SRC-075] That is the right answer here. FDE contributes. The business owns the benefit. The scorecard should show both.

## The Metric Stack That Actually Matters

If FDE is going to prove value credibly, it needs a metric stack that matches the hierarchy of evidence above. Not every engagement will use the same exact measures, but the categories should remain stable enough that executives learn how to read them.

| Metric category | What to measure | Why it matters |
| --- | --- | --- |
| Time-to-value | Time from engagement start to first live usable outcome, first adopted workflow step, and first measurable operating improvement | Shows whether FDE is converting urgency into real progress quickly enough to justify continued backing |
| Adoption penetration | Share of target users, teams, or cases flowing through the new path under real conditions | Distinguishes surface rollout from actual workflow absorption |
| Operating improvement | Cycle time, throughput, quality, exception backlog, decision latency, or manual touchpoints in the target workflow | Shows whether the work changed how the operation performs |
| Economic effect | Cost avoidance, revenue enablement, loss reduction, margin protection, or risk-adjusted productivity effect | Connects operating change to business significance |
| Shared platform value | Reuse of a platform component, adoption of a shared capability, reduction in duplicate build, faster later delivery, or avoided workaround cost | Shows whether the engagement strengthened the surrounding system beyond the local win |
| Portfolio mandate | Cross-engagement roll-up on time-to-first-value, adoption depth, operating impact confidence, economic value confidence, and institutional leverage created | Shows whether the portfolio as a whole deserves a stronger mandate and different funding logic |

Time-to-value belongs near the top of this stack because speed is one of the most practical ways FDE proves it is different from ordinary coordination-heavy transformation work. Small, empowered, multidisciplinary teams can move local decisions faster when they are close to the work and supported by appropriate escalation paths.^[SRC-041] That does not mean speed should become vanity. It means that long delays to first useful outcome should be treated as evidence about the operating model, not just about team effort.

Adoption penetration is equally important because it tells us whether the new path is really entering the workflow. A useful measure here is rarely "number of accounts created" or "number of users with access." It is more likely to be something like percentage of targeted cases handled through the new route, percentage of operating teams regularly relying on the system, or decline in shadow-workaround volume. That is the bridge between Chapter 8 and this chapter. Without adoption depth, economic claims remain shaky.

Operating-improvement metrics are where many engagements first become convincing. If average handling time declines, exception backlog stabilizes, decision quality improves, or manual touchpoints shrink, executives start seeing the work as more than a technical experiment. Deloitte's work on mature AI adopters supports that broader frame by arguing that organizations with stronger results do not stop at narrow efficiency counting. They track business-relevant outcomes that reflect how the operating model is changing.^[SRC-067]

Economic-effect metrics should also be handled carefully. Some teams become too timid here and avoid monetization entirely. Others become too theatrical and attach inflated dollar values to immature evidence. The right answer is disciplined translation. If the workflow improvement clearly affects labor intensity, revenue capture, error cost, or risk mitigation, the team should say so and explain the basis. If the economics are still directional, the team should say that too. Credibility matters more than maximalism.

Shared platform value deserves more explicit treatment than it usually gets. A strong FDE engagement should not only create a local outcome. It should leave behind something the enterprise can reuse: a repeatable pattern, a platform enhancement, a better measurement frame, a clearer workflow design, or a stronger template for future adoption. MIT CISR's emphasis on complementary organizational resources is helpful here because it suggests value is created not simply by a tool, but by the assembled capability around it.^[SRC-070] If that assembly can be repeated more easily because of what one engagement produced, the enterprise has gained more than one project outcome.

That shared value should be measured concretely. Useful measures include:

- whether a new component or pattern was reused in a second engagement
- whether a centrally owned platform gap was closed because field work exposed it
- whether later engagements reached first usable value faster because that capability now existed
- whether use of the shared platform increased because the local team made it more usable or more adoptable in practice

Those are not soft signals. They are evidence that the surrounding system became more capable because of the work.

## A Practical Dashboard Example

The most useful scorecard is therefore layered. It should show the local engagement clearly while still fitting into a portfolio view. A practical example might look like this for an FDE engagement focused on commercial-client onboarding in a large financial institution.

**Portfolio Roll-Up View**

| Portfolio dimension | Current status | Confidence | Why leaders care |
| --- | --- | --- | --- |
| Time-to-first-value | 11 weeks to first live workflow improvement | medium-high | Shows whether the model is landing quickly enough to justify repeated use |
| Adoption depth | 68% of target cases now routed through the new path | medium | Shows whether value is entering normal operations rather than staying optional |
| Operating impact confidence | high | high | Indicates whether the measured workflow change is stable enough to guide capital and governance decisions |
| Economic value confidence | medium | medium | Indicates whether the monetized value is credible, directional, or still maturing |
| Shared platform value created | high | medium | Shows whether the engagement strengthened enterprise capability beyond the local workflow |

**Engagement Scorecard**

| Section | Measure | Baseline | Current | Target / interpretation |
| --- | --- | --- | --- | --- |
| Workflow scope | Target workflow | Commercial-client onboarding, documentation and exception review | unchanged scope | Keeps the measurement boundary explicit |
| Delivery | First usable workflow step live | not live | week 7 | Good early indicator that work crossed into operation |
| Adoption | Cases processed through new path | 0% | 68% | Strong, but not yet complete workflow absorption |
| Operating | Median cycle time | 9.5 days | 6.8 days | Meaningful reduction if sustained |
| Operating | Manual touchpoints per case | 7 | 4 | Suggests real workflow simplification |
| Operating | Exception backlog older than 5 days | 180 cases | 92 cases | Improvement, but still a watch item |
| Economic | Estimated annualized labor savings | not measured | directional estimate of $1.2M | Useful but should remain labeled directional until sustained |
| Economic | Revenue acceleration from faster onboarding | not measured | directional estimate tied to faster activation | Strong strategic signal, medium confidence |
| Platform | Shared document-classification component reused elsewhere | no | yes, second engagement started with same component | Strong evidence of cross-engagement leverage |
| Platform | Time-to-first-value in later engagement using same component | n/a | 5 weeks in second engagement | Strong evidence that platform value is real, not rhetorical |
| Governance | Benefit owner | none named | Head of Onboarding Operations | Clarifies who owns sustained value after delivery |
| Attribution | Confidence note | n/a | medium: contribution-based, not exclusive causality | Makes the evidence honest without making it useless |

This kind of dashboard works because it does not force unlike value types into one number. It makes the measures visible in their own categories while still giving leaders a structured basis for judgment.

## How The Dashboard Gets Populated

A dashboard like this only helps if it can be maintained without turning FDE into a reporting function. The operating rule should be simple: automate what systems already know, assign business owners to the measures that belong to operations, and ask the FDE team to supply only the judgment that cannot be derived automatically.

In practice, most engagement scorecards should draw from four sources:

- workflow systems, for case counts, cycle times, backlog, and exception volume
- product or application telemetry, for usage, path adoption, and feature-level behavior
- finance or business operations inputs, for economic translation and benefit assumptions
- delivery notes or review cadence, for confidence levels, confounders, and platform-contribution interpretation

That means a large share of the dashboard should not be hand-populated by the FDE team at all. If the target workflow is instrumented properly, baseline and current-state operating measures should be queryable from the systems that already run the work. Adoption measures should come from workflow usage data or system-of-record activity, not from manual weekly estimates. Time-to-value should be stamped from known delivery milestones. Even some platform-value measures can be automated if reuse events, component adoption, or duplicate-build avoidance are tracked through shared repositories, platform APIs, or internal service catalogs.

The more practical governance split is:

| Dashboard field type | Best owner | Update method |
| --- | --- | --- |
| Workflow and operating metrics | Operations or business-system owner | Automated pull from source systems where possible |
| Usage and adoption metrics | Product, platform, or telemetry owner | Automated pull from application telemetry or workflow logs |
| Economic translation | Finance partner or named benefit owner | Monthly or milestone-based review using agreed assumptions |
| Platform-value signals | Platform lead plus FDE lead | Lightweight review of reuse, adoption, and follow-on acceleration evidence |
| Confidence notes and confounders | FDE lead with business owner | Short human judgment at milestone review, not weekly data entry |

This is an important design choice. FDE should not become the scribe for the institution's weak instrumentation. If the team is manually chasing operational numbers every week, the measurement model is already off track. The right role for FDE is to help define what should be measured, ensure the target workflow is instrumented early enough, and interpret what the evidence means when the work is still evolving. The surrounding business and platform systems should carry most of the recurring measurement load.

That also means the cadence should be lighter than many steering cultures expect. Most fields do not need weekly human updates. A more sensible rhythm is:

- automated refresh for operational and adoption metrics as often as systems allow
- weekly or biweekly use only for core delivery milestones and blocker visibility
- monthly or stage-gate review for economic translation and confidence updates
- cross-engagement portfolio review on a regular operating cadence rather than constant manual refresh

The principle is that reporting burden should scale down as instrumentation quality scales up. In a mature model, the scorecard is less a document people fill out and more a view over existing systems plus a few explicit interpretation fields.

This also clarifies how much can be automated. The answer is: more than many organizations assume, but not everything. The following usually can be automated or semi-automated:

- cycle time
- throughput
- backlog age
- case-routing share
- path adoption
- milestone timestamps
- reuse events in shared code or platform components

The following usually still require human judgment:

- whether the economic translation is credible enough to state externally
- whether a measured gain should be labeled directional or established
- whether platform contribution is real leverage or just a local convenience
- what confounders meaningfully qualify the current result
- whether the benefit is durable enough to treat as part of the mandate case

That is the right division of labor. Systems should produce the numbers. Leaders should own the benefits. FDE should contribute the interpretation that connects live delivery to value proof. If the chapter does not say that clearly, it risks encouraging exactly the kind of scorecard busy work that would discredit the model in practice.

## How To Aggregate Unlike Engagements

The next challenge is portfolio comparison. One project may measure cycle time, another may measure exception backlog, another may measure revenue enablement, and another may mostly generate platform reuse. A serious portfolio cannot wait for every project to become identical. It needs a way to compare unlike work without pretending it is the same.

The answer is a two-level model. Local metrics stay workflow-specific. Portfolio dimensions stay common. PMI's benefits-realization work is useful here because it argues that unlike programs and projects can still be compared if benefits criteria are carefully selected, measurement plans are explicit, and the portfolio dashboard uses consistently applied dimensions.^[SRC-076]^[SRC-077]

That means every engagement should carry its own local measures, but each should also roll up into a common portfolio frame such as:

- time-to-first-value
- adoption depth
- operating impact confidence
- economic value confidence
- shared platform value created

Those roll-up dimensions do not erase local nuance. They create comparability at the level where capital allocation and governance decisions are actually made. The portfolio leader does not need every project to measure the same operational detail. The leader needs to know which projects are producing real operating change, which ones have credible economics, which ones are strengthening the platform, and which ones are mostly consuming attention without building leverage.

## Why Thin Local Economics Do Not Automatically Invalidate The Model

A common objection at this point is that embedded field teams can look economically unattractive in isolation. If a deployment-heavy team is measured like billable delivery labor, it may appear expensive, margin-thin, or even loss-making. That objection should be taken seriously. It should not be waved away.

Palantir's own annual-report language is useful here because it shows how account economics in this kind of model can mix deployment, operation, and expansion activity rather than separating them cleanly into distinct boxes. The filing states that software engineers working with existing customers often both manage deployments and identify new ways the platforms can be used.^[SRC-074] That does not prove every FDE function is economically identical to Palantir's. It does support a crucial inference: the local cost line of deployed engineering may understate its enterprise contribution if that same work also expands platform use, exposes reusable gaps, and creates new downstream value.

That is why FDE should not be judged only as a delivery P&L line. It should be judged at least partly as a field-capability function. The right question is not "does the embedded team look cheap?" It is "does the embedded team create enough adopted operating value, shared platform value, and portfolio leverage to justify its place in the model?" Some engagements will not. That should be visible. But a team that looks expensive locally and repeatedly creates downstream leverage may still be economically rational.

## How Local Proof Becomes Mandate

The mandate question is larger than any single scorecard. One successful engagement may earn trust. Two or three successful engagements, measured credibly and interpreted consistently, can begin to earn institutional backing. That is the point where FDE starts to look less like a special project team and more like transformation infrastructure.

Benefits sustainment matters here. PMI's benefits-realization work is useful because it argues that value does not end when formal project delivery ends. Benefits have to be sustained if the original business case is going to remain real.^[SRC-071] That matters directly for FDE. A team that produces a short-lived improvement has demonstrated capability. A team whose work survives transition into normal operations has demonstrated something more important: that the value was durable enough to become part of how the institution runs.

Governance matters too. Deloitte's work on board oversight of AI shows that many organizations still lack strong board fluency, deployment readiness, and mature oversight structures.^[SRC-068] In that environment, local wins do not automatically become enterprise mandate. Someone has to translate repeated proof into a governance story the institution can absorb. That means showing not only that one workflow improved, but that the model is governed, measurable, increasingly reusable, and producing a stronger surrounding platform over time.

The funding argument should therefore be staged rather than binary.

| Stage | Typical funding logic | What evidence justifies the next stage |
| --- | --- | --- |
| Early | Lighthouse-specific funding | One or two engagements prove adopted workflow change and credible local value |
| Developing | Mixed funding: engagement dollars plus selective central support for shared components, methods, and platform gaps | Reuse appears across engagements and shared platform value becomes visible |
| Mature | Explicit transformation-infrastructure funding for part of the capability | The portfolio repeatedly shows cross-engagement value, faster later delivery, and durable business-owned benefits |

This staged progression is more credible than an immediate claim that FDE should be centrally funded on principle. The chapter should not ask executives to believe in the model on faith. It should ask them to recognize what repeated evidence is already showing.

## What Good Value Proof Looks Like

When value proof is working, the chapter's central distinction becomes visible. The team is not merely reporting that the system launched. It is showing that the workflow moved, that the operating metrics changed, that the economics are increasingly legible, that the platform became stronger because of the work, and that the portfolio is building evidence strong enough to justify a broader mandate. That is a much stronger story than most AI programs can tell.

It is also a more honest story. Not every engagement will generate a dramatic revenue number immediately. Not every improvement will be perfectly monetized in the first wave. Not every reusable pattern will be obvious on day one. Not every platform contribution will show up as a neat cost-saving line item. But a serious FDE model should still be able to show where it is on the hierarchy of evidence and what would need to happen next to strengthen the proof. That is what disciplined value measurement is really for. It is not for decoration. It is for turning useful work into trusted mandate.

The next chapter extends this logic in a crucial direction. If Chapter 9 is about proving value and earning backing, Chapter 10 is about whether that value survives transition. An FDE model that cannot hand off responsibly may still produce impressive short-term wins. It will struggle to secure a durable mandate. That is why transition, handoff, and exit discipline are not secondary. They are part of the value story itself.

<div style="page-break-after: always;"></div>

# Chapter 10: Transition, Handoff, and Exit Discipline

If Chapter 9 asks whether Forward Deployed Engineering can prove value, Chapter 10 asks a harder question: does that value survive after the intense phase of embedded help begins to taper? This is where many otherwise credible delivery models weaken. They can mobilize. They can accelerate. They can even produce real local wins. But they do not always know how to leave.

That matters more than institutions usually admit. A workflow that works only while the most concentrated team remains embedded is not yet a durable capability. It is a supported condition. That may still be progress. It is not the same thing as a successful transition. If the work decays as soon as the FDE team steps back, the organization has not really solved the underlying problem. It has rented relief.

This is why transition discipline belongs inside the core model rather than at its administrative edge. Exit is not what happens after value has already been secured. Exit is one of the tests of whether value was real in the first place. PMI's benefits-realization work is useful here because it makes the point directly: value does not stop mattering when formal project work ends and ongoing responsibility shifts into the business.^[SRC-071] If benefits do not survive that shift, the institution has learned something important, but it has not yet institutionalized the gain.

The wrong response is to treat every handoff as a ceremonial close. The better response is to treat transition as an operating-design problem. Who will own the workflow? Who will own the supporting platform elements? What support will still be available after the embedded team redeploys? What signals tell us that the receiving team can sustain the work under live conditions? What evidence will make that judgment credible instead of aspirational? Those questions are the substance of this chapter.

## Transition Is Not The Same As Withdrawal

One reason handoff gets handled badly is that organizations collapse several different ideas into one event. They talk about transition as if it means the embedded team leaves, the receiving team takes over, and the engagement is complete. Real operating environments are rarely that clean. What matters is not whether the FDE team disappears on schedule. What matters is whether the work can continue to operate, adapt, and recover without depending on permanent embedded rescue.

That is why transition should be understood as a change in interaction mode, not simply as a staffing change. Team Topologies is useful here because it argues that close collaboration is often appropriate for a defined period of discovery or adaptation, but should not remain indefinite once boundaries and working modes become clearer.^[SRC-039] That maps directly onto FDE. Early collaboration can be high-bandwidth and deeply embedded. If that same mode persists forever, what began as concentrated help can decay into structural dependency.

This is not an argument for abrupt withdrawal. It is an argument for deliberate tapering. The institution should be able to say what is moving from close collaboration into clearer local ownership, what remains a platform dependency, what still requires a support bridge, and what risks are being monitored during that taper. If no one can say that, the team has probably been useful without becoming transferable.

## Readiness Matters More Than Calendar Time

The strongest handoff signal is not elapsed time. It is readiness. AWS guidance on modernization readiness is useful here because it treats future-state support as something that should be assessed explicitly, not assumed.^[SRC-079] Google's SRE engagement model points in the same direction from another angle: production responsibility should not transfer until the service is ready enough to operate and the receiving team has been trained well enough to manage it.^[SRC-081] That is the right instinct for FDE. A transition should not happen because the quarter ended, the sprint plan said so, or the embedded team wants its capacity back. It should happen because the workflow, ownership model, and support conditions are ready enough to absorb the change.

Readiness in this context is partly technical, but it is not only technical. A system can be live and still not be handoff-ready. It may still depend on tacit knowledge held by the embedded team. Exception handling may still be unclear. The receiving team may not yet understand the operational rhythm well enough to absorb incident pressure. Metrics may exist, but no local owner may yet trust them or act on them. Strong and Volkoff's work on organizational fit is useful here because it reminds us that systems fail not only because of missing features, but because the surrounding organization is not actually ready to work through them cleanly.^[SRC-061]

Operational readiness therefore needs a broader definition. It should include:

- workflow stability under normal and exception conditions
- named ownership for the live process and its supporting systems
- local ability to interpret the metrics that govern the work
- explicit support paths for issues that still exceed local capability
- confidence that the work can continue without daily embedded intervention

Those conditions do not require perfection. They do require enough stability that the next phase looks like ownership transfer rather than optimistic abandonment.

## The Transition Package

This is where artifact discipline becomes practical rather than theoretical. A credible transition depends on more than confidence and intent. It also depends on whether the work has left behind enough usable structure that the receiving team can understand, operate, and improve it without starting from oral history.

That structure should not be assembled only at the end of the engagement under deadline pressure. If it is, the handoff package usually becomes thin, rushed, and overly optimistic. A stronger model is to let the transition package accumulate during delivery. By the time tapering begins, most of what the receiving team needs should already exist in some usable form.

The package will vary by engagement, but it usually includes:

- the workflow definition and scope boundary the team was actually working against
- the key operating and value metrics, including how they are interpreted
- known exception patterns and where they route
- decision records for important architectural choices, especially bridges and deferrals
- ownership and escalation paths for normal support and edge-case intervention
- runbooks, support notes, and operational assumptions that the receiving team will need under pressure

The point is not to worship artifacts. The point is to make capability visible enough to transfer. Chapter 5 argued that serious engagements should plan what evidence and structure the work is supposed to leave behind. Chapter 7 showed why architectural decisions must remain legible later rather than surviving only in memory. Transition is where those earlier disciplines pay off most obviously. A handoff is easier when the team is not trying to reconstruct the project from scratch while simultaneously proving that the receiving team is ready.

This is also where coding assistants can lower the operating burden meaningfully. If runbooks, decision summaries, metric definitions, issue notes, and transition checklists are maintained during normal delivery flow, the final package becomes more a matter of curation than emergency reconstruction. Appendix I will cover practical patterns for doing that. The main point here is simpler: FDE should not become the scribe for weak institutional memory at the exact moment it is trying to redeploy.

## Ownership Transfer Models

Not every engagement should transition the same way. The right ownership model depends on what kind of problem was solved and where the durable capability belongs.

In some cases, the local domain or operations team should own the workflow after transition, while the platform team remains a stable provider of shared capability. In others, the engagement may have exposed a reusable platform gap so clearly that the center of gravity should move toward the platform team, with the local domain retaining process ownership. In still other cases, the receiving team may be able to own the work but still need a temporary facilitation bridge while practices stabilize.

What matters is not doctrinal purity. It is clarity.

| Transition model | Best fit | Primary risk if mishandled |
| --- | --- | --- |
| Business-owned workflow with platform support | The workflow is now stable enough for local operational ownership, and the platform capability has a clear service boundary | Business team owns the outcome nominally but still depends on the FDE team for routine interpretation or escalation |
| Platform-owned capability after local proof | The engagement exposed a reusable capability that now belongs in the shared platform | The platform absorbs the technical asset but loses the operating nuance that made it valuable |
| Domain-owned with temporary facilitation | The receiving team can own the work but still needs a short bridge for stabilization and learning | Temporary facilitation quietly becomes indefinite shadow ownership |

Palantir's Apollo documentation is useful here because it emphasizes that teams are not just social groupings. They are tied to permissions, approvals, alert routing, and other operational workflows.^[SRC-045] That matters for transition because ownership has to be real in the operating system, not only declared in governance language. If the receiving team cannot approve, respond, interpret, or escalate properly, it does not truly own the work yet.

## Support Design After Handoff

One of the easiest mistakes in transition design is to assume the choice is binary. Either the FDE team stays deeply embedded, or it leaves completely. That is usually too crude. Good support design recognizes that intensity should taper before responsibility becomes ambiguous.

The better question is: what support should remain after handoff, and in what form? Some support should become steady-state platform service. Some should become facilitation that helps the receiving team handle new edge cases without taking the work back over. Some should disappear entirely because the embedded intervention was only ever meant to be temporary. Team Topologies is again useful here because it gives us a language for this movement. Close collaboration is expensive. It is appropriate when the problem is still being shaped. It should not remain the default interaction mode once the work becomes legible enough to support clearer boundaries.^[SRC-039]

This is where many organizations accidentally build dependency. They keep the support layer vague because vagueness feels kind. The embedded team remains in the room for every hard decision. Operators still look sideways before acting. Platform questions continue to route through the same people who solved the original problem. The work may appear stable, but only because the institution has not actually tested whether ownership has moved.

A healthier support model makes the taper visible. It says, in effect:

- these issues are now handled locally
- these issues go to the platform as a normal service dependency
- these issues still warrant a short facilitation bridge
- these conditions would trigger re-entry or deeper intervention

That kind of support design feels more demanding because it forces explicit boundaries. It is also the only way to tell whether the capability has actually taken root.

## A Transition-Readiness Checklist

Before an FDE engagement is considered ready for meaningful handoff, the following conditions should be visible:

| Readiness condition | What should be true | Why it matters |
| --- | --- | --- |
| Workflow stability | The new path works under normal conditions and known exception patterns | Prevents fake handoff where only the happy path is stable |
| Ownership clarity | A named team and leader own the workflow, the core systems, and the escalation path | Avoids shadow ownership after the FDE team tapers |
| Metric legibility | The receiving team can interpret and act on the key operating and value measures | Prevents dependency on embedded interpretation |
| Support design | Post-handoff support paths are explicit, bounded, and understood | Distinguishes real support from indefinite fallback dependency |
| Benefits accountability | A business-side owner is responsible for sustaining the realized benefit | Keeps value from dissolving once delivery intensity drops |
| Transition package | The receiving team has the runbooks, decision records, workflow definitions, and support notes needed to operate the work under pressure | Makes ownership more transferable and less dependent on oral history |
| Redeployment trigger | The conditions under which the FDE team fully steps back or re-enters are explicit | Protects both capacity discipline and stability |

This checklist is not meant to make transition bureaucratic. It is meant to make handoff honest. If several of these conditions are weak, the answer may be to delay tapering, narrow the ownership transfer, or redesign the support model. That is a healthier response than declaring success early and discovering fragility later.

An ORR-style review is useful here as a discipline, not as a ritual to copy mechanically. AWS's operational-readiness work is helpful because it treats readiness as a repeatable inspection process, with explicit action items and follow-up rather than broad reassurance.^[SRC-082] FDE teams do not need to turn every handoff into a corporate ceremony. They do need a credible way to inspect whether the transition package is real, whether the action items are closing, and whether the receiving team can now operate the work with less embedded help than before.

## Dependency Anti-Patterns

The cleanest way to understand exit discipline is to see what goes wrong without it.

The first failure mode is permanent co-delivery. The embedded team remains deeply involved because everyone has grown used to its usefulness, but the receiving team never becomes the default owner. This often feels successful in the short term. It is usually expensive in the long term because the institution is not actually building a durable local capability and the FDE capacity cannot redeploy.

The second failure mode is fake handoff. Ownership is declared, but the receiving team still lacks real operational confidence, metric fluency, exception-handling clarity, or the supporting artifacts needed to operate the work under pressure. The work looks transferred on paper and remains dependent in practice.

The third failure mode is abrupt abandonment. The embedded team steps away too quickly in the name of discipline, but the support design is too weak and the receiving team has not yet absorbed enough working knowledge. The workflow may not collapse immediately, but confidence erodes, local workarounds reappear, and the institution quietly relearns the wrong lesson: that the improvement was temporary.

These failure modes matter because they distort the economics of the entire model. Permanent dependency traps scarce FDE capacity. Fake handoff hides fragility until the next operating shock. Abrupt abandonment destroys trust in later handoffs. None of those outcomes is compatible with the promise that FDE should strengthen the institution rather than becoming an elite workaround.

## Redeployment Is Part Of The Model

Exit discipline is not only about the receiving team. It is also about what happens to FDE capacity once the work is stable enough to stand more independently. This is one reason Chapter 10 belongs so close to Chapter 9. If value has truly been proven, then the institution should want the capability to move on and create new leverage elsewhere.

That makes redeployment part of the economic story. A team that remains trapped in an old engagement because no one can bear to let it go is not only creating local dependency. It is also creating portfolio drag. Capacity that should be moving into the next high-friction workflow remains bound to yesterday's success. The capability becomes less like a transformation mechanism and more like a premium support function.

Microsoft's cloud-adoption guidance is useful here because it frames mature team structures as something that evolves as organizational needs change rather than remaining fixed at an early stage of adoption.^[SRC-080] The lesson for FDE is similar. Mature ownership structures should emerge over time. If the same temporary arrangement never resolves into a steadier operating model, the organization is not institutionalizing the gain. It is freezing the intervention in place.

## What Good Transition Looks Like

When transition is working, the handoff does not feel dramatic. The receiving team knows what it owns. The platform relationship is clearer than before, not murkier. The workflow continues to function under live conditions. Metrics remain legible. Support still exists, but no longer in a form that requires the embedded team to sit inside every decision. If the FDE team re-enters, it does so because a defined trigger has been met, not because everyone has quietly assumed that nothing truly works without it.

Just as importantly, the engagement leaves behind more than a working system. It leaves behind a transfer package the institution can actually use: the workflow definition, the operating assumptions, the exception patterns, the decision trail, the support paths, and the benefit owner. That is what makes the gain more durable. The receiving team is not being asked to inherit a mystery and call it empowerment.

That is the standard this chapter should establish. Responsible exit is not abandonment. It is the point at which the institution proves it can keep the gain. A strong FDE model should leave behind a workflow that can live, a team that can own, a platform that is stronger than before, and a capacity pool that can now move on to the next place where the seams are still winning.

The next chapter picks up that last point. Once local work can transition responsibly, the real scaling question begins: what useful patterns were discovered, what should remain local, and what should migrate back into the platform so later engagements start from a stronger base?

<div style="page-break-after: always;"></div>

# Chapter 11: Pattern Harvesting and Platform Evolution

Chapter 10 asked whether the gains from embedded work can survive transition. Chapter 11 asks what else should survive. If a forward-deployed engagement ends with a better local workflow but no reusable institutional learning, the organization has solved one problem and left the rest of the system mostly unchanged. That can still be worthwhile. It is not yet one of the model's highest forms of leverage.

This is where repeated field work should start compounding. The strongest FDE model does not only ship outcomes into local contexts. It also turns repeated encounters with friction into reusable understanding, better platform capability, and better methods for the next engagement. That is what this chapter means by pattern harvesting. The term matters because it implies a discipline. Patterns are not whatever a few smart people remember later. They are recurring structures the organization can see clearly enough to classify, compare, and reuse.

That distinction is one of the most important lines between true FDE and glorified solution engineering. If field teams repeatedly solve hard problems at the edge but the learning never migrates back to core, the organization gets temporary wins and permanent repetition. Barry McCardel's account of FDE as something closer to field R&D is useful here because it makes the standard explicit: the work should reveal what the product, platform, and operating model still cannot do well, and those lessons should not remain trapped in the delivery team.^[SRC-050]

## Why Pattern Harvest Matters

Enterprises rarely fail because they solved one hard workflow once. They fail because they keep rediscovering the same class of problem in slightly different forms and treat each rediscovery as a fresh event. One team builds a temporary bridge. Another invents a local workaround. A third creates a better support note, metric definition, or implementation sequence, but none of it moves back into shared capability. Over time, the institution accumulates repetition faster than learning.

Pattern harvest is the discipline that interrupts that cycle. It asks a simple question after repeated field work: what here is truly local, and what is showing up often enough that the institution should absorb it? Some answers belong in the shared platform. Some belong in reusable implementation scaffolds. Some belong in better measurement logic, better runbooks, or better ways of structuring engagement entry. The chapter matters because all of those outcomes are leverage, not just the ones that become new product features.

That is why this chapter should not be read as a narrow platform-roadmap chapter. It is about institutional learning under delivery pressure. Platform evolution is part of that learning, but not the whole of it.

## From Local Workaround To Reusable Pattern

Not every useful local move deserves migration to core. Some issues are genuinely specific to one workflow, one control environment, or one operating team. The point of pattern harvest is not to ban local adaptation. The point is to distinguish between three different things that are often blurred together.

The first is a local workaround. This solves an immediate problem but does not yet suggest a broader pattern. It may still be the right choice in context. The second is a reusable pattern. This is a recurring structure the team has now seen often enough that it can explain the shape of the problem, the shape of the solution, and why the same logic may help elsewhere. The third is a platform-worthy capability. This is a pattern whose recurrence, value, and shared applicability are strong enough that it deserves absorption into a productized core offering.

That distinction matters because the wrong institutions flatten the whole ladder. They either treat every local success as proof the platform should change, or they treat every recurring field problem as someone else's bespoke exception. Neither response is disciplined enough. A better model uses repeated field evidence to decide what should remain local, what should become a reusable method, and what should move into the platform.

Google's chapter on eliminating toil is useful here as a parallel. It distinguishes repetitive work from engineering work that creates a more durable improvement.^[SRC-086] The same logic applies in FDE. If teams keep solving the same class of problem manually in slightly different local ways, they are accumulating organizational toil. Pattern harvest is the move that converts repeated friction into lasting capability.

## What Should Actually Migrate To Core

This is where the chapter needs to become more explicit. A recurring field pattern does not become core-worthy simply because it is real or frustrating. Migration to core should usually require at least four things to be true.

First, the issue must recur across more than one engagement or appear likely to recur across a real class of users, workflows, or teams. Second, the pattern must be shared enough that a common solution improves more than one local case. Third, the economic or operating cost of leaving it local must be meaningful, whether through duplicate build, repeated workaround, slower delivery, or weaker adoption. Fourth, the platform team must have a plausible path to absorb it without creating a worse abstraction than the one it is replacing.

Those tests matter because some useful patterns should not migrate. Some remain too context-specific. Some are better handled through reusable methods than through shared product capability. Some are real but still not important enough to win roadmap space. A disciplined model should therefore allow three valid outcomes:

- stay local, because the pattern is real but context-bound
- become a reusable method, because the pattern travels but does not need core productization
- migrate to platform, because recurrence, breadth, and leverage justify the investment

The point is not to push everything toward centralization. It is to stop pretending the only choices are bespoke forever or platform by default.

## Where Patterns Actually Come From

This chapter gets weaker if pattern harvest is left at the level of intuition. The most important practical question is where patterns actually come from. The answer should not be "whatever senior people remember in the quarterly review." It should be the structured exhaust of delivery itself.

That exhaust can take many forms:

- workflow maps and scope boundaries that show where the team was actually working
- decision records that explain why a bridge, extension, or deferral was chosen
- recurring exception paths and support histories that reveal where the system still struggles
- metric definitions and scorecards that show which signals turned out to matter
- runbooks and operating notes that reveal what future teams needed to know quickly
- evidence of reuse, acceleration, or repeated workaround across engagements

None of these artifacts is magic on its own. Together, they create a substrate for pattern recognition that is much stronger than memory alone. Google's postmortem guidance is useful here because it shows how institutional learning improves when records are written, reviewed, shared, and stored in a way others can later find and use.^[SRC-085] The same logic applies to FDE. If the learning only lives in the people who were there, the organization has not really harvested it.

This is one of the main payoffs of the artifact-driven thread introduced earlier in the book. Chapter 5 argued that serious engagements should begin with some idea of what evidence and structure the work is supposed to leave behind. Chapter 7 argued that architecture decisions should remain legible rather than disappearing into institutional memory. Chapter 10 showed how those artifacts reduce handoff risk. Chapter 11 is where the compounding value becomes clearest. The same artifacts that made the engagement easier to run and easier to transfer now make it easier to learn from.

## Artifact-Based Learning Versus Memory-Based Learning

Many organizations believe they already learn from the field. Usually what they mean is that a handful of credible people can tell good stories about what happened. That is better than nothing. It is also fragile. Memory is selective. It overweights what was dramatic, recent, or politically useful. It underweights what was repetitive, quietly expensive, or hard to narrate. When the people who remember the details move on, the learning degrades with them.

Artifact-based learning is different. It does not remove judgment. It gives judgment better raw material. A team can compare bridge decisions across engagements instead of arguing from vibes. It can see which exception patterns recur. It can look at which measurement approaches became usable across multiple workflows. It can find where the same support problem kept surfacing. Over time, that turns field knowledge from an oral tradition into a more durable operating asset.

This does not mean the patterns become perfectly obvious. Enterprise work is noisy. Engagements are only partly comparable. Instrumentation is often incomplete. Pattern harvest is therefore not a machine that turns artifacts into certainty. It is a better basis for judgment. That distinction matters because otherwise the chapter can sound cleaner than real enterprise work actually is.

This is also where coding assistants matter most credibly. The point is not that an assistant replaces architectural or product judgment. The point is that assistants can help summarize, classify, connect, and retrieve the structured artifacts that already exist. That lowers the cost of finding repeated patterns across a growing body of work. Appendix I will cover the implementation side. The chapter's point is simpler: the learning flywheel gets stronger when the cost of surfacing and reusing prior patterns falls.

## Who Owns Pattern Harvest

A chapter like this becomes too abstract if it never says who actually does the work. Better artifacts do not curate themselves. Someone has to review recurring signals, decide what belongs in method versus platform, and route the result into real owners.

In practice, that usually means three actors need distinct roles. FDE leadership should surface and package the recurring patterns coming out of field work. Platform leadership or a platform product team should decide what deserves roadmap absorption and what does not. Architecture and operating leaders should help judge whether the pattern is better handled as shared capability, reusable method, or disciplined local persistence.

What matters most is that the review cadence and ownership are named. Without that, pattern harvest becomes everyone's aspiration and no one's job. The chapter does not need to prescribe one universal committee. It does need to say that durable learning requires a real review function, not only a better repository.

## Platform Evolution Needs A Product Lens

Even when organizations harvest real patterns, they can still fail to absorb them well. The usual reason is that the platform is not being treated like a product. Patterns are thrown over the wall as requests, tickets, or complaints. The platform team becomes a passive intake queue. Valuable signals then compete poorly against louder demands, and the institution concludes that edge-to-core learning is admirable in theory but unreliable in practice.

Thoughtworks' platform-as-product work is useful here because it treats platforms as products with customers, value propositions, roadmaps, and measurable success rather than as static infrastructure.^[SRC-083] That is exactly the lens this chapter needs. Harvested patterns should not be absorbed by accident. They should be evaluated by a team that understands who the platform serves, what adoption problem the pattern solves, what value it could unlock, and what tradeoffs it creates for the roadmap.

That also means platform teams should look more like product teams than renamed infrastructure groups. Thoughtworks' Technology Radar makes this explicit: platform engineering works better when teams have clear customers and products, not when they build in abstraction and wait for ticket traffic to explain what matters.^[SRC-084] This is one reason Chapter 11 belongs after transition and value proof. The institution should now have enough evidence to ask not only what the field needed, but which of those needs deserve productized core investment.

This is also where capacity and prioritization become real. Harvested patterns do not bypass roadmap discipline just because they come from the field. They still compete with other demands. They still need sequencing. They still need a platform team to decide whether the timing, customer breadth, and strategic importance justify absorbing them now rather than later. The chapter gets stronger when that tradeoff is named directly.

## Pattern Harvest Should Change Methods Too

One of the easiest mistakes in this chapter would be to talk as if every harvested pattern has to end as a platform feature. That is too narrow. Some of the highest-value patterns change the method rather than the product.

An engagement may reveal a better way to scope workflow boundaries at entry. Another may clarify which metric definitions travel well across multiple projects. Another may produce a runbook structure or handoff checklist that later reduces transition failure. Another may show that a certain class of bridge is common enough that future teams need a standard decision template rather than a fresh argument each time. These are not small outputs. They are part of how a capability matures.

Google's discussion of toil is useful again here because lasting improvements can come through tools, frameworks, configuration, documentation, and better practices, not only through code.^[SRC-086] FDE should take the same view. A reusable implementation scaffold is still leverage. A standard metric pattern is still leverage. A clearer engagement rubric is still leverage. If the organization only recognizes product features as learning, it will miss much of the compounding value the field is generating.

That said, not every useful note or local improvement deserves to be called a harvested pattern. The bar should usually be that the insight recurs beyond one engagement and changes future work in a repeatable way. Without that bar, the category gets too elastic and the chapter loses force.

## The Learning Flywheel

When this works well, the result is not just better institutional memory. It is a real flywheel.

Field work creates artifacts rather than relying only on recollection. Those artifacts make recurring patterns easier to see. Once the patterns are visible, the platform team and FDE leaders can decide what should become a core capability, what should become a reusable method, and what should remain local. Those improvements then reduce duplicate build, reduce repeated workaround, and make later engagements easier to scope, deliver, measure, and transition. The next round of work therefore starts from a stronger base and emits better artifacts again.

That is the compounding logic behind the chapter. Better artifact coverage improves pattern harvest. Better pattern harvest improves platform and method quality. Better platform and method quality improve the next engagement. Over time, the cost of learning falls while the yield from field work rises. That is one of the clearest institutional arguments for treating artifact discipline as infrastructure rather than as documentation hygiene.

But the flywheel is not automatic. It appears only when several conditions hold at once: artifacts are maintained with enough consistency to compare work across engagements, someone is responsible for reviewing the signals, the platform team has a product lens and enough capacity to absorb what matters, and the organization is willing to let some patterns stay local instead of forcing everything into a weak abstraction. Without those conditions, the chapter's logic degrades into aspiration.

Appendix I returns to this point in practical terms. The flywheel becomes much more durable when artifact upkeep is cheap enough to happen inside normal engineering flow rather than as a separate reporting exercise. That is where coding assistants, lightweight enforcement, and structured repository habits matter most. They reduce the cost of producing and maintaining the raw material that pattern harvest depends on.

## Anti-Signals: When Pattern Harvest Is Not Really Happening

Organizations often claim they are learning from the field long before that learning changes anything. A few anti-signals are useful here.

- the same class of bridge keeps getting rebuilt in different engagements
- later engagements do not get materially faster, cleaner, or easier to hand off
- reusable methods are absent even though the same workflow problems keep recurring
- platform teams hear complaints and anecdotes, but not structured evidence
- a small number of individuals still hold most of the useful lessons in memory

These signs do not mean the organization has learned nothing. They do mean the learning has not yet become durable enough to count as a real institutional capability.

## What Good Pattern Harvest Looks Like

Good pattern harvest does not feel like a quarterly brainstorming exercise. It feels like a repeatable operating rhythm. The field is producing usable evidence. The platform team can distinguish a one-off exception from a recurring need. FDE leaders can point to concrete examples of where one engagement made the next one faster or cleaner. Methods improve, not only features. The organization gets better at deciding what belongs in core and what should remain close to the edge.

Just as importantly, the platform gets stronger without becoming detached from the realities that justified it. Palantir's architecture-center framing is helpful here because it keeps architecture close to real operating work rather than treating it as a distant design authority.^[SRC-043] That is the posture this chapter wants to preserve. The core should learn from the edge without becoming captive to every local demand.

When that balance is right, FDE stops looking like a sequence of isolated heroic engagements. It starts looking like a learning system that improves both delivery and the platform beneath it. That is the real payoff. Not just that the team solved one more hard workflow, but that the institution is now a little less likely to solve the same problem from scratch next time.

<div style="page-break-after: always;"></div>

# Chapter 12: Portfolio Management of Engagements

By this point in the book, the model should feel heavier in a useful way. Chapter 9 argued that Forward Deployed Engineering has to prove value in ways the institution can recognize. Chapter 10 argued that those gains have to survive transition rather than depending on permanent embedded rescue. Chapter 11 argued that the learning from field work should not stay trapped at the edge. Chapter 12 asks what all of that means for leadership.

The answer is that an FDE capability cannot be run as a string of unrelated projects. It has to be run as a portfolio. That sounds obvious until demand starts arriving. Then the temptation is to accept whatever is urgent, prestigious, politically protected, or hardest to say no to. The capability slowly turns into a queue with better engineers. That is one of the most common ways the model loses its edge. The problem is not only overwork. It is that the institution stops making deliberate choices about where concentrated field effort creates the most leverage.

This chapter is therefore not about PMO theater. It is about scarce capability under pressure. FDE leaders are deciding where a finite team should spend its most expensive attention, what should wait, what should be refused, and what should be allowed to transition so that capacity can move again. When the model is healthy, those decisions are shaped by value, timing, transition burden, and reusable learning. When it is unhealthy, they are shaped by noise.

## Why A Portfolio Lens Matters

An isolated-project view makes every engagement look self-justifying. A team has a problem. A sponsor is motivated. The workflow is painful. The ask feels important. Each request can sound reasonable on its own terms. The difficulty appears only when those requests are viewed together. The same pool of people cannot go deep everywhere. The same quarter cannot support every lighthouse, every rescue, every transition bridge, and every strategic investment at once.

That is why FDE leaders need a portfolio lens rather than a project lens. Scrum.org's portfolio guidance is useful here because it moves attention away from managing a pile of approved work and toward steering flow across a changing investment landscape.^[SRC-087] That distinction matters in FDE because the team is not merely shipping features. It is concentrating expertise into a limited number of situations where delivery pressure, workflow redesign, platform learning, and organizational change all intersect. Treating those situations as isolated projects hides the real operating tradeoffs.

A portfolio lens also forces a more honest question than simple demand intake usually allows: what becomes harder, slower, or impossible if we say yes to this? That question belongs at the center of the chapter. Every new engagement consumes not only delivery capacity, but also attention that could have gone toward transition support, method improvement, pattern review, and the next strategically important problem. A capability that only optimizes for inbound demand will usually look busy before it looks effective.

## The Real Tensions In The Portfolio

The main tradeoffs are not subtle. Leaders are balancing lighthouse bets against quicker wins that build trust and momentum. They are balancing current delivery against future leverage. They are balancing the depth needed to solve hard problems properly against the breadth needed to avoid becoming captive to one or two accounts, teams, or executives. They are balancing local value against institutional value that may not be fully visible inside a single engagement.

Those tensions do not reduce to a formula, but they can be named clearly.

A lighthouse engagement may justify concentrated effort because it reveals whether the model can move a strategically important workflow at all. A smaller win may still deserve priority because it proves credibility faster, frees local capacity, or generates evidence the institution needs before it will fund anything more ambitious. A platform-oriented investment may look weaker in local economics while still being the right move because it reduces duplicate build across future work. A noisy request from a powerful sponsor may still deserve rejection if it consumes scarce capacity without producing enough learning, durable value, or reuse.

The point of the portfolio is not to eliminate judgment. It is to give judgment a structure strong enough to resist politics masquerading as urgency.

## Someone Has To Own The Portfolio

A chapter like this becomes too elegant if it never says who actually makes these calls. Scarce capacity does not protect itself. Prestige capture does not resist itself. Pattern harvest does not automatically win room against delivery demand. Someone has to own the portfolio as a real operating system rather than as a weekly status conversation.

In most organizations, that means the FDE leader should own the portfolio view and the recommendation set, because that team can see the full burden of current work, transition drag, and concentration risk. But that leader should not act alone. Platform leadership needs to weigh true reuse and platform-fit questions. Executive sponsorship matters when politically protected work needs to be narrowed or declined. In some environments, product or transformation leadership may also need to participate because the portfolio is affecting wider sequencing decisions.

What matters most is not one universal committee design. It is that decision rights are real. The organization should know who can recommend, who can challenge, who can sponsor protected strategic bets, and who can refuse work that does not meet the bar. Without that, the portfolio will be governed informally by whoever is loudest, most senior, or hardest to disappoint.

This is also where the politics of saying no have to be named honestly. FDE leaders cannot be expected to resist prestige capture consistently if executive sponsors will not back the discipline when the social cost arrives. Good portfolio governance therefore requires more than a smart lead. It requires cover for the hard decisions.

## Intake Should Shape Demand, Not Just Receive It

One of the first signs that an FDE portfolio is drifting is that intake becomes passive. Requests arrive, a few are approved, a few are delayed, and almost no one challenges whether the work should be framed differently before it enters the queue. That is not portfolio management. It is triage with better slides.

Structured demand management is useful here, not because the chapter needs vendor language, but because the underlying discipline is real: intake should improve the quality of the demand, not merely timestamp it.^[SRC-090] In an FDE setting, that means some requests should be narrowed before acceptance. Some should be redirected to platform teams, product teams, or local operations groups. Some should be declined because the workflow owner is missing, the benefit path is too vague, or the team is really asking for premium staff augmentation rather than concentrated problem solving.

That shaping work matters because bad demand enters the portfolio more easily than it leaves. Once a prestigious or emotionally urgent engagement is underway, the political cost of re-scoping it is much higher. Better portfolio leadership therefore starts before prioritization. It starts by refusing to let every incoming request present itself as a fully formed strategic opportunity.

Chapter 4 made a similar point at the single-engagement level when it argued that lighthouse selection is a design choice, not a popularity contest. Chapter 12 scales that logic up. A healthy portfolio is built partly through what it refuses to normalize at the door.

## Not Every Real Problem Earns Entry

This is where the chapter should be more direct. A problem can be real and still not belong in the FDE portfolio.

Chapter 4 described the stricter criteria for early lighthouse selection, where the question was whether an engagement could serve as a first proof point for the whole model. The bar here is related but not identical. Once the capability exists, the question is no longer only whether this is the right first proof. It is whether this is the right use of scarce portfolio capacity now. The later portfolio still needs shape, ownership, and a believable path to value, but those conditions should be read as an extension of the earlier logic, not as a replacement for it.

The cleanest entry bar is not whether the request sounds urgent. It is whether the engagement has enough shape to justify concentrated attention. Usually that means at least four things need to be true. There should be a credible workflow owner, not just an interested sponsor. There should be a plausible path to value, even if the exact economics are still emerging. There should be some believable transition path, rather than an implied assumption of permanent embedded support. And there should be either meaningful strategic importance or some clear learning, reuse, or platform upside beyond one local fix.

If several of those conditions are missing, the work may still matter. It may simply belong somewhere else. It may need better scoping before entry. It may belong with a product team, a platform team, a local operations owner, or a different kind of transformation program. That is why disciplined refusal should not sound like elitism. In the best form, it comes with narrowing, redirection, or a demand to sharpen the problem until the work is worthy of the model.

## A Good Portfolio Does Not Maximize Count

The easiest trap for a scaling team is to mistake more engagements for more impact. That instinct is understandable. More logos, more workstreams, and more active sponsors can all look like growth. In reality, a portfolio can expand and weaken at the same time.

The reason is simple. FDE does not scale well by becoming thin everywhere. It scales by choosing where concentrated work creates compounding value. Scrum.org's Agile Product Portfolio Management framing is useful here because it treats the portfolio as an investment system that balances uncertainty, value, and capacity rather than as a list of things to keep moving.^[SRC-088] That is much closer to the actual leadership problem. The capability should not ask how many engagements it can technically touch. It should ask how many it can carry deeply enough to produce real local change, credible transition, and reusable learning.

That is why a healthy portfolio should usually contain a mix rather than a maximum. Some work should be high-consequence and deep. Some should be faster proof. Some capacity should remain available for transitions that are not yet finished. Some should be protected for method, platform, or learning investments that make later work cheaper and stronger.

This is not a call for perfect balance at all times. Some seasons will lean more heavily toward proof, some toward transition, some toward platform absorption. The important point is that leaders should know which season they are in and why. A portfolio that only grows in one direction usually becomes fragile in the same direction.

## Effective Capacity Is Not The Same As Headcount

One of the biggest mistakes in portfolio management is to count only new work. That makes the active portfolio look cleaner than it really is. In practice, earlier engagements often continue to consume attention through support bridges, escalations, stabilization work, and unfinished ownership transfer. If that cost is not made visible, leaders will over-commit repeatedly and then wonder why the capability feels permanently stretched.

Chapter 10 matters here more than many portfolio discussions admit. Transition is not an administrative tail on delivery. It is one of the main determinants of how quickly capacity can return to circulation. A portfolio full of work that never quite exits is not a healthy portfolio. It is a trap.

This is why FDE leaders should think in terms of effective capacity rather than nominal headcount. The number that matters is not how many people exist on paper. It is how much of the team's attention is genuinely available after accounting for a few different burdens that compete for the same scarce people:

- concentrated delivery depth on active engagements
- transition and stabilization work on maturing engagements
- platform, architecture, and review work needed to keep leverage real
- pattern harvest, method improvement, and other strategic investments that make later work better

The chapter does not need to pretend those buckets will be measured with precision in every institution. It does need to insist that they be treated as explicit allocation choices. If all four are drawing from the same team, leaders should stop acting as if only the first one is real.

## Value Should Be Compared Across Unlike Engagements

The chapter weakens if it implies that only identical projects can be compared sensibly. FDE portfolios are usually full of unlike work. One engagement may deliver a visible workflow improvement for a single operating team. Another may expose a platform gap whose payoff appears later across multiple teams. Another may free trapped operational capacity in a less glamorous part of the organization. If leaders insist on a single narrow metric, they will distort the portfolio toward what is easiest to count.

PMI's benefits-realization guidance is useful here because it treats portfolio comparison as a matter of judging value dimensions consistently, not pretending every initiative produces the same kind of benefit on the same timetable.^[SRC-089] That fits FDE well. The question is not whether every engagement uses identical local metrics. The question is whether the portfolio has common dimensions strong enough to compare dissimilar work without flattening it.

For this model, the common dimensions are likely to include:

- strength of value evidence
- time to meaningful operating change
- transition burden and redeployment path
- pattern-harvest or reuse potential
- platform leverage beyond the local case
- strategic importance of the workflow or institutional constraint being addressed

Those dimensions do not give the leader an automatic ranking. They do something more useful. They make tradeoffs visible enough to debate honestly. That is usually what the institution is missing.

## When Local Economics And Strategic Leverage Disagree

This is where the chapter needs to be most honest. Some engagements will look strong in local economics and weak in wider leverage. Others will look thin in local economics but strong in strategic value, platform learning, or future reuse. A healthy portfolio should usually be able to carry both kinds of work. It should not confuse them.

The important discipline is to keep strategically important but weaker-local-economics bets explicit, bounded, and mixed with work that produces clearer near-term proof. When leaders stop naming that distinction, they start lying to themselves about why the portfolio contains certain projects. That is usually the beginning of prestige capture wearing strategic language.

This is also where Chapter 11 helps. Not every recurring field signal deserves platform weight. The threshold still matters. Platform leverage should count in the portfolio, but it should not become a romantic excuse for every difficult local problem. The right question is whether the work is likely to produce leverage broad enough, durable enough, and costly enough to matter beyond the local case.

Finance-oriented readers are right to push here. The portfolio cannot carry unlimited ambiguous strategic bets. Some work has to prove value quickly enough to keep the model credible. That is why the healthiest portfolio is not the one with the most visionary language. It is the one that can say, plainly, which engagements are paying for confidence now, which are investing in later leverage, and how much room the system can afford for each.

## Learning And Platform Leverage Belong In Prioritization

By the time the book reaches Chapter 12, the reader should already be skeptical of any prioritization model that only counts near-term local delivery. Chapter 11 made the case that some engagements create value beyond their immediate context because they reveal reusable methods, stronger metric patterns, better transition structures, or true platform opportunities. That wider contribution should affect the portfolio.

Thoughtworks' platform-as-product work is useful here because it makes clear that platform investment is not a background technical choice. It is a product and portfolio choice with customers, adoption questions, and opportunity cost.^[SRC-083] The Technology Radar's framing on platform engineering product teams pushes in the same direction by treating internal platform work as something that needs prioritization discipline and real customer understanding, not only infrastructure instinct.^[SRC-084]

The implication for FDE is straightforward. Some field engagements deserve extra weight because they are likely to expose leverage that can be re-used later. Others may produce local value but very little institutional lift. Neither outcome is illegitimate. The mistake is to treat them as strategically equivalent.

This is also where concentration risk belongs. A portfolio can look sophisticated and still become dangerously dependent on one sponsor, one account, one workflow class, or one style of engagement. When that happens, even good work begins to weaken the model because too much of the team's future now depends on too narrow a slice of the environment. Good portfolio leadership therefore watches not only value and learning, but also how exposed the capability has become to a small number of relationships or recurring problem types.

## Portfolio Review Should End In Decisions

Organizations often know they need portfolio review and then immediately make it unusable. The review becomes a stack of dashboards, a calendar ritual, or a negotiation theater where every sponsor presents their work as uniquely urgent. A better model is more disciplined and less grand.

The review should ask a small set of hard questions. Which engagements are producing strong enough evidence to justify continued depth? Which are close enough to transition that capacity can be reclaimed if the team does the final work properly? Which recurring patterns now justify method or platform investment? Which requests are likely to consume disproportionate attention without changing the institution meaningfully? Which parts of the portfolio are over-concentrated in one client, function, or dependency path?

Most importantly, the review should end in decisions rather than commentary. In practice, that usually means work leaves the conversation in one of three states:

| Decision outcome | What it means |
| --- | --- |
| Continue at depth | The engagement still justifies concentrated attention at its current level |
| Narrow, redirect, or transition | The work matters, but the current shape or ownership model should change |
| Decline or defer | The work does not justify entry now, or not under current conditions |

That is enough structure for a real operating rhythm without turning the chapter into a scoring regime. A portfolio review that cannot say where capacity is trapped, where learning is compounding, and what decisions were actually made is mostly reporting, not leadership.

## Signs Of A Healthy Portfolio

Healthy portfolios are not always comfortable, but they are usually legible. Leaders can explain why the current mix of work exists. They can show how value evidence, transition readiness, and reusable learning affect prioritization. They can see where capacity is over-concentrated. They can identify which engagements are teaching the institution something useful and which are mainly consuming expensive attention. They can say no without pretending that every rejection is a temporary defer.

Just as importantly, healthy portfolios change shape. Some work exits. Some work gets narrowed. Some work gets redirected to platform or product teams. Some work becomes a method improvement rather than a continuing engagement. If the portfolio only accumulates, it is not being managed. It is being collected.

## Anti-Patterns

A few failure modes deserve to be named directly.

Prestige capture is the easiest one to miss because it often arrives dressed as strategic importance. A small set of powerful sponsors consume a disproportionate share of FDE attention because declining them feels politically harder than protecting the portfolio.

Transition blindness is more operational and often more expensive. Leaders keep funding new starts while ignoring the attention still bound to old work, so the capability slowly becomes unable to redeploy cleanly.

Shallow spread looks healthy from a distance because the team appears visible everywhere. In practice, it weakens actual problem solving, transition quality, and learning yield because no engagement gets enough concentrated depth.

Learning neglect is quieter, but just as damaging. The portfolio says it values reuse, platform evolution, and better methods, but never protects the time or ownership needed to convert delivery signals into institutional improvement.

Numeric false confidence is what happens when a useful scoring model starts pretending it can replace judgment. Leaders become so attached to the framework that they stop weighing timing, politics, strategic sequencing, and organizational readiness with the seriousness they deserve. A portfolio score can support a decision. It cannot save a weak one.

## What Good Leadership Looks Like Here

Good FDE portfolio leadership is not mostly about spreadsheets. It is about disciplined refusal and deliberate sequencing. It is about understanding that every yes has a shape, a cost, and a shadow. Some yeses create momentum. Some create leverage. Some buy trust that later makes harder work possible. Some look glamorous and quietly weaken the model.

The strongest leaders therefore manage the portfolio as an evolving balance between present proof and future compounding. They protect room for high-consequence work without starving the faster wins that build confidence. They make transition visible so capacity can actually return. They treat pattern harvest as part of the investment logic, not as a side note. They understand that platform leverage matters even when it is not fully visible in one local outcome. And they keep the model from being captured by whichever request arrives loudest.

That is the real scaling discipline. FDE does not become an enterprise capability when it has many engagements. It becomes an enterprise capability when it can keep choosing the right ones, exit them responsibly, and let what it learns change the shape of the next portfolio.

The next chapter picks up the human consequence of that argument. Once the work is being managed as a portfolio rather than a queue, the talent model has to change too. Staffing, development, apprenticeship, and leadership structure all have to match the actual shape of the work rather than the fantasy that every engagement demands the same thing.

<div style="page-break-after: always;"></div>

# Chapter 13: Hiring and Shaping the Founding Team

If Chapter 12 asks how an FDE capability should be managed as a portfolio, Chapter 13 asks who can actually do the work. This is where many otherwise credible strategies become evasive. Leaders may agree that Forward Deployed Engineering is important, scarce, and strategically useful, but they often become less precise when the conversation turns to talent. The role gets described in flattering abstractions. The organization assumes the market will provide enough candidates. Hiring managers reassure themselves that strong general engineering talent will adapt easily once the title is in place.

Usually none of that is true enough.

FDE is difficult to hire for because it combines demands that many organizations prefer to separate. The role requires technical depth, but not in isolation. It requires customer proximity, but not only relationship skill. It requires delivery pressure, platform judgment, and operational credibility, often at the same time. Barry McCardel's writing on FDE culture is useful here because it treats the role as something closer to field R&D under real execution pressure than to a softer liaison function.^[SRC-050] That is why the candidate pool is smaller than many leaders expect. The organization is not simply looking for a good engineer. It is looking for someone who can make difficult technical decisions close to messy operating reality without losing either speed or credibility.

The chapter should be candid about that difficulty because vagueness is one of the fastest ways to weaken the model. If leaders pretend the role is easy to fill, they usually do one of two things. They hire for a diluted proxy and call it FDE, or they hire a few individually impressive people without shaping a team around the real demands of the work. Both approaches create drag later.

## The Market Is Now Defining The Role More Clearly

One useful shift is that current FDE-style postings are making the role easier to describe honestly. OpenAI, Anthropic, and Palantir are not advertising a thin implementation specialist with a glamorous title. Their postings describe end-to-end deployment ownership, close customer embedding, measurable workflow impact, and feedback loops into core product or platform teams.^[SRC-094][SRC-095][SRC-096]

That matters because it reinforces a point the chapter wants to make directly. True FDE is not just customer-facing engineering, and it is not just a more intense solution-engineering role. The live market now signals a broader burden: discovery, scoping, build, rollout, ambiguity management, and translation of field learning back into reusable core capability. Anthropic's posting is especially useful because it combines white-glove deployment support with explicit pattern codification into product and engineering teams.^[SRC-095] OpenAI's postings push in the same direction by tying the role to measurable workflow impact and model or product feedback.^[SRC-094]

Those are directional signals, not a claim that every enterprise should copy OpenAI, Anthropic, or Palantir literally. They are still useful because they show where the serious definition of the role is moving. The better the market gets at describing the real burden, the easier it becomes to see why the supply is smaller than the labels suggest.

## Why The Market Is Smaller Than It Looks

One reason the market gets misread is that many adjacent roles sound similar from the outside. Solution engineer, customer engineer, technical consultant, implementation architect, forward deployed engineer. The labels overlap enough to create false confidence. A hiring leader can look at the volume of adjacent technical roles in the market and conclude that supply should be fine. In practice, the overlap is shallower than it appears.

Gergely Orosz's reporting on the role is especially helpful here because it makes visible how much desirability depends on what the role actually contains.^[SRC-052] When the work includes real engineering, real product or platform contribution, and real technical ownership, some candidates find it unusually compelling. When the title gets stretched to cover quasi-support work, thin implementation labor, or prestige-poor customer triage, the candidate pool changes quickly. That distinction matters because organizations often think they are having a compensation problem when they are really having a role-design problem.

The Wall Street Journal's reporting helps from another angle because it validates that even a hot market label can hide real costs: travel, intensity, ambiguity, and status tension around what counts as "real engineering."^[SRC-053] The issue is not simply that the market is competitive. It is that the role asks people to give up some of the clean identity rewards of traditional software engineering in exchange for a messier blend of influence, delivery, and proximity to live business problems. Some engineers want exactly that. Many do not.

## Why Some Engineers Reject The Role

This is where the chapter should be more honest than most hiring documents. Many strong engineers do not reject FDE because they are weak. They reject it because the role can look unstable in the wrong company.

If the role has little real platform contribution, ambitious engineers may see it as a prestige trap. If the role is nominally strategic but functionally support-heavy, they may see it as a customer-facing tax on their engineering career. If the role depends on travel, constant context switching, or organizational friction without giving enough scope to build durable capability, they may conclude that the costs are real and the upside is vague.

That does not mean the role is unattractive by nature. It means the role has to earn its attractiveness through substance. True FDE offers something many engineers actually want: hard problems, proximity to consequential workflows, unusual visibility into how systems fail in the wild, and the chance to influence product, platform, and operating outcomes rather than only isolated code paths. But those advantages only matter when the role is designed honestly. Diluted FDE is harder to hire for not because candidates misunderstand it, but because they understand it correctly.

The chapter should also be slightly more candid about sustainability. A role this intense cannot only be admired. It has to be made livable. If the organization treats constant travel, permanent context switching, or nonstop ambiguity as proof of seriousness rather than as costs to be managed, it will lose good people and misdiagnose the attrition as a talent-market problem.

## Title Drift Makes Hiring Worse

Title inflation creates a second problem. It makes the market harder to read.

Once a label becomes fashionable, organizations start stretching it. Roles that are mostly sales engineering, delivery coordination, or technical account support are rebranded with more prestigious language. That may help a hiring pipeline briefly, but it weakens the market over time because candidates can no longer trust what the role actually is. Orosz's argument about desirability decline matters here because it is not only about compensation or status. It is also about semantic decay.^[SRC-052]

That decay affects both sides. Candidates struggle to assess whether the job involves real engineering. Employers struggle to tell whether prior experience under the same title means the candidate has truly done FDE-style work. A team trying to build a real capability therefore has to screen for substance much more carefully than title alone suggests.

This is one reason the founding team matters so much. Early hiring sets the internal definition of the role. If the first hires are effectively solution engineers wearing a more ambitious title, the model will drift toward services. If the first hires are strong engineers who cannot operate under customer pressure or ambiguous workflow conditions, the model will drift toward remote architecture with occasional field visits. The capability becomes what the early team can actually do.

## There Is No Single Perfect Profile

One of the easiest mistakes in this chapter would be to imply that the right answer is to find a mythical universal candidate. Someone who is elite technically, naturally customer-facing, organizationally fearless, commercially intuitive, endlessly adaptable, and perfectly happy under constant ambiguity. Those people exist in small numbers. Building the chapter around them would not help a real hiring leader much.

Will Larson's framing on staff archetypes is useful here because it reminds us that high-impact senior technical work does not appear in one standard shape.^[SRC-092] That is a helpful corrective for FDE. A founding team should not be built as a search for copies of one ideal person. It should be shaped around complementary strengths that still fit the bar of the model.

One early hire may be strongest at architecture under delivery pressure. Another may be unusually good at turning workflow ambiguity into a credible execution path. Another may be especially effective at sponsor communication and organizational navigation without losing technical seriousness. Another may be better at surfacing reusable patterns and feeding them back into the platform. If each person meets the minimum standard of technical credibility and execution discipline, that complementarity is a strength, not a compromise.

The important point is that complementarity should not become an excuse for weakness. This chapter is not arguing for a team where one person is technical, another is credible with users, and a third can actually deliver. Everyone still has to clear the real bar of the role. But the founding team does not need to be composed of identical resumes to be coherent.

## The Minimum Individual Bar

This is the point the chapter should state most plainly. Before team shape, before archetypes, before complementary strengths, there is still a non-negotiable individual bar.

An FDE should usually be able to do at least five things credibly. They should be able to build or modify real systems, not only coordinate the people who do. They should be able to reason through ambiguous workflow and stakeholder conditions without freezing when the problem is under-specified. They should be able to work directly with users, sponsors, and partner teams without losing technical seriousness. They should be able to own delivery under production pressure, including enough operational instinct to care about reliability, failure modes, and handoff realism. And they should be able to learn quickly in domains they did not grow up in rather than treating unfamiliarity as a blocker.

Those are not perfection tests. They are minimum survivability tests. A person may be stronger in some than others. They may still need coaching, especially early in the team's life. But if a candidate cannot clear most of that bar, the organization should be careful about calling the role FDE.

## Individual T-Shape Matters, But Team-Level T-Shape Matters More

The ideal state is still meaningful T-shape at the individual level. The strongest FDEs usually do combine real technical depth with enough breadth to work across customers, delivery pressure, workflow ambiguity, and organizational friction. That is a real bar, and the chapter should not soften it.

But a founding team does not become strong by waiting for five identical super-generalists to appear at once. Team Topologies is useful here as a supporting analogue because it reminds us that strong teams are shaped around flow, cognitive load, and complementary strengths rather than around the fantasy that every person owns every burden equally.^[SRC-097] That is a helpful principle for FDE. Not everyone will be equally T-shaped on day one. What matters is that everyone clears the minimum individual bar, and that the team as a whole covers the full burden of the model with enough overlap that no one becomes a single point of failure.

That means a founding team can be uneven without being weak. One person may be more platform-heavy. Another may be stronger in workflow discovery and adoption. Another may bring sharper domain translation. Another may still be on an internal growth path. If the overlap is real and the technical floor stays high, that can be a better starting team than a superficially uniform group with thin range in practice.

## Adjacent Backgrounds Can Matter

This is also why a founding team should not be assembled from one narrow pedigree alone. Google's customer-engineer narratives are useful here as an adjacent example because they show how hybrid technical roles often draw strength from people who can translate between technical possibility and human context, and those people do not always emerge from one standard career path.^[SRC-091]

That does not mean any customer-facing technologist is ready for FDE. It does mean a hiring leader should look carefully at candidates who have built credibility across more than one seam: support engineers who became deeply technical, consultants who still ship, architects who have stayed close to live systems, or product-minded engineers who understand adoption and operating friction. The founding team gets stronger when the organization hires for demonstrated judgment under mixed conditions, not just for pedigree purity.

The current postings reinforce this point. OpenAI and Anthropic both signal interest in candidates who can work deeply inside customer environments while still shaping model or product direction.^[SRC-094][SRC-095] That is not a narrow pedigree filter. It is a judgment filter.

## What A Good Founding Team Can Look Like

It helps to make this concrete. A credible founding team might look something like this. This is an illustrative modern team shape, not a rigid universal template.

- `Maya Chen`
Background: staff engineer from a regulated enterprise who led several high-stakes platform, workflow modernization, and GenAI-enabled operating-model efforts, with meaningful production-operations and reliability exposure.
Meaningful work: repeatedly took ambiguous transformation efforts, including model-enabled workflow redesign, and turned them into executable architecture, observability-aware delivery plans, and sponsor-backed rollout sequences.
Why she belongs: brings architecture judgment, GenAI delivery realism, sequencing discipline, and calm under sponsor pressure.

- `Jordan Alvarez`
Background: product-minded senior engineer from an operations-heavy business unit with a track record of shipping tools that changed front-line workflows, including early GenAI copilots and agent-assisted task flows, and enough UX sensibility to care how operators actually experience the system.
Meaningful work: led several messy workflow redesign efforts where model behavior, interface clarity, correction paths, and human trust mattered more than technical elegance alone.
Why he belongs: keeps the team anchored to usable operating change rather than elegant but unused systems.

- `Priya Raman`
Background: platform engineer with strong developer-experience instincts and a habit of turning one-off implementation pain into reusable capability, including shared patterns for model integration, evaluation, reliability, and better service boundaries.
Meaningful work: helped convert repeated delivery friction into shared tooling, platform patterns, eval scaffolds, supportable operational handoffs, and cleaner conditions for safe AI deployment.
Why she belongs: protects the line between real FDE leverage and permanent bespoke delivery while keeping the team honest about long-term operability.

- `Eli Walker`
Background: engineer from a domain-heavy environment such as logistics, public-sector operations, or life sciences tooling, with real systems experience close to live business constraints and at least some exposure to domain-specific AI use cases.
Meaningful work: shipped domain-specific systems where edge cases, regulation, operator trust, and the practical limits of automation mattered as much as software quality.
Why he belongs: gives the founding team faster credibility and better judgment in the first serious vertical.

- `Sofia Martinez`
Background: high-agency senior engineer or implementation lead with strong customer instincts and hands-on GenAI application experience who is on an internal path into full FDE work.
Meaningful work: has already succeeded in bounded delivery roles involving prompts, evaluations, or workflow-level AI integrations, and now shadows more senior FDEs on sponsor-facing work, transition design, and ambiguous field conditions.
Why she belongs: makes the team more scalable and embodies the principle that some FDE talent has to be grown, not only hired.

That example matters because it shows the chapter's real standard. This is not a team of one technical person, one relationship person, and one organizer. It is a team of credible engineers with different strong suits, enough overlap to work together under pressure, and enough variation to cover architecture, workflow adoption, domain translation, and pattern feedback without making every person identical. It is also not a license for weak hiring. Every person on the team still has to be able to survive the field conditions of the role, even if their strongest contribution differs.

## The Founding Team Should Be Shaped, Not Just Staffed

This is where the chapter should become more deliberate. A founding FDE team is not just a set of open reqs. It is an operating design decision.

The team should be small enough to protect quality, but broad enough to cover the actual burdens of the work. It needs technical credibility, yes, but also enough variation in strengths that the team can survive real delivery conditions. It needs people who can work under sponsor visibility without becoming performative. It needs people who can stay close to the customer problem without losing respect for the platform. It needs people who can help shape transition and pattern harvest, not just intense early delivery.

That is why opportunistic staffing is dangerous. If a company builds the founding team mainly from whoever is available, who wants the title, or who looks impressive in a general interview process, the role will be defined by accident. A better approach is to decide what the first portfolio actually needs and hire or assign against that shape. Chapter 12 matters here. A capability doing first-wave lighthouse work, transition-heavy work, and pattern-forming work at the same time may need different strengths represented early than a team that is mostly proving one bounded domain.

## Some Of The Talent Has To Be Grown

This is probably the most important corrective in the chapter. Leaders should not assume the market will provide a fully formed founding team.

Some FDE talent can be hired directly, especially if the company is credible and the role is well designed. But some of it will have to be grown internally through staged exposure, sponsorship, and deliberate role-shaping. LeadDev's Staff+ development guidance is useful here because it shows that broader technical leadership capabilities are often developed through scoped opportunities, cross-functional stretch, and accumulated judgment rather than appearing fully formed at the moment of hiring.^[SRC-093]

That logic maps well to FDE. The organization can identify engineers who already have partial overlap with the role: strong technical people with unusual customer empathy, implementation leads with real engineering depth, platform engineers who understand field friction, or trusted operators who can reason technically and communicate well. The more promising internal candidates usually have three signs in common: they already own real work rather than only supporting it, they show curiosity rather than avoidance when ambiguity and customers appear, and they are willing to operate outside narrow role identity. The riskier candidates are often the opposite. They may be strong in a bounded lane but reluctant to engage directly with users, weak under ambiguity, or drawn mainly to the title rather than the work.

Those people may not be ready for full FDE responsibility immediately. They may still become part of the long-term talent base if the organization creates the right path. That path does not need to look like a formal academy to be real. It can start with shadowing. It can include owning smaller or more bounded engagements. It can include pairing with a stronger FDE on sponsor-facing work, transition planning, or architecture tradeoffs. What matters is that the company treats the role as something that can be cultivated, not only purchased.

## What To Avoid In Early Hiring

Several anti-patterns are predictable.

The first is hiring for polish over substance. Some candidates are excellent at sponsor confidence and narrative control, but too thin technically to survive the real work.

The second is hiring for technical pedigree while underweighting field judgment. Some candidates look elite on paper and still struggle the moment the work becomes ambiguous, political, or adoption-heavy.

The third is using the role as a parking place for strong but context-poor internal talent. If the engineer does not want the role, does not like customer proximity, or views the work as second-tier engineering, the damage usually appears quickly.

The fourth is assuming the title itself will do the recruiting. In a market full of drifted labels, candidates will judge the substance of the role much harder than the name.

## What Good Founding-Team Design Looks Like

Good founding-team design is unusually intentional. The organization knows what kind of work the first portfolio demands. It defines the role honestly. It is selective about quality, but realistic about complementarity. It avoids confusing adjacent experience with direct readiness, while still being open to adjacent backgrounds that have the right mix of judgment and technical seriousness. It creates room to grow talent internally rather than relying on the fantasy of a deep external market.

Most importantly, it protects the dignity of the role. That means the team is not hired into a diluted support function and then asked to act like strategic engineers. It means the work includes real engineering, real delivery ownership, and real influence on product, platform, and operating outcomes. If the organization cannot offer that, it should not be surprised when the best candidates choose something else.

That is the standard this chapter should set. The founding team is not a staffing exercise around an attractive title. It is the first durable proof of whether the institution understands what FDE really is. Hire carelessly, and the role will drift before the model scales. Shape the team deliberately, and the capability has a much better chance of becoming something real.

The next chapter turns to a different kind of institutional leverage. Once the capability exists and the team can do the work, the organization still has to explain what the work means, why it matters, and how to tell the story well enough that mandate continues to grow rather than dissolve.

<div style="page-break-after: always;"></div>

# Chapter 14: Storytelling and Executive Narrative

By the time an FDE model reaches this part of the book, the institution has already seen some evidence. Work has been selected more carefully. Delivery has happened closer to the operating edge. Value has been measured more honestly. Transition has been treated as a real test. Patterns have started moving back into the platform. The question now is not whether the work can be described. It is whether the organization will believe in it strongly enough to keep backing it.

That is where storytelling matters. But the term needs to be used carefully. In many organizations, storytelling is treated as a soft after-action exercise. A team does some work, a few polished slides get produced, a sponsor says the right words, and the institution is asked to infer that a capability deserves legitimacy. That is not the kind of narrative this chapter means.

The stronger version is earned narrative. It is the story that becomes possible only because the work has already produced something real enough to point to. Barry McCardel's framing of commitment engineering is useful here because it treats belief as something that grows through a sequence of give-get exchanges rather than one persuasive moment.^[SRC-051] FDE does not build durable institutional belief by presenting an immaculate theory of change. It builds belief by creating enough visible progress that each next commitment feels more reasonable than the last.

## Two Kinds of Storytelling Work

Before the chapter goes further, it should name a distinction that shapes everything else. There are two separate narrative jobs in an FDE model, and they require different strategies.

The first is upward narrative: convincing executives, sponsors, and governance bodies to keep backing the model. This is a mandate question. The audience is asking whether continued investment is justified â€” whether FDE has proven enough, created enough reusable leverage, and earned a larger or more durable budget. The story here has to answer in economic and institutional terms. What changed? What would not have changed without concentrated intervention? What does the evidence say about whether the capability should grow?

The second is horizontal narrative: convincing peer teams, operators, platform partners, and domain engineering leads to work with FDE rather than around it. This is a credibility question. The audience is asking whether FDE is genuinely useful, whether it respects existing ownership, and whether the working relationship is worth the overhead of close collaboration. The story here has to answer in operational terms. Does FDE make the work easier or harder? Does it take credit or share it? Does it leave the domain stronger or create dependency?

Both jobs are necessary. Both are often underestimated. An FDE model that builds strong executive mandate but weak peer credibility creates a capability that leadership endorses and operators quietly route around. One that builds strong peer credibility but fails to tell the mandate story clearly enough may find that sponsors defect when budgets get squeezed. The chapter treats them separately because the evidence, the tone, and the audience for each are different enough that conflating them usually weakens both.

## Belief Is Earned, Not Announced

Executive environments are full of narratives that sound plausible before they are true. Leaders are used to hearing strategic ambition, transformation language, and polished explanations of future value. Those things may be necessary. They rarely create durable belief on their own. Durable belief usually appears when the organization can see that something has changed in practice and that the next commitment is therefore less speculative than the previous one.

That is why the first serious stories in an FDE model should usually be small, specific, and cumulative. A workflow moved. A decision path shortened. A team that resisted the model is now asking for more of it. A sponsor who was skeptical is now using the work as evidence in another forum. None of those developments looks like grand narrative on its own. Together, they are exactly how grand narrative earns the right to exist.

This is also one reason Chapter 14 belongs after the value and transition chapters. The chapter should not tell readers to replace evidence with story. It should tell them that story is one of the main ways evidence becomes institutionally legible.

## The Best Stories Start As Commitment Loops

One of the most useful things about the commitment-engineering lens is that it lowers the rhetorical temperature. The strongest internal stories rarely begin with a big launch moment. They begin with a smaller pattern: someone agrees to try the work, the work creates a visible result, that result justifies a larger ask, and the larger ask creates broader use, deeper sponsorship, or stronger platform response.^[SRC-051]

By the time the institution starts telling itself a coherent story about what FDE is, that story has often already been built from those prior exchanges. That matters because it protects the chapter from sounding too close to executive communications craft. The point is not to package excitement more elegantly. The point is to make each next layer of support feel earned.

There is a purpose dimension here that is worth naming explicitly. FDE teams have a compelling purpose narrative available to them that most transformation programs do not. Most programs plan AI capability. FDE teams are the ones who make it land in production, in workflow, and in operating behavior under real conditions. That is a meaningfully different claim. It connects to what leaders and practitioners most often say they want from AI investment â€” not more strategy documents and pilots, but something that actually changed how the work gets done. When an FDE engagement can point to that kind of outcome, the story carries weight not only because the economics are positive but because the purpose is specific and the claim is grounded.

The best storytellers in this model are therefore not people who embellish. They are people who recognize the moments when observed operating change can now support a stronger institutional claim, and who connect that claim to the purpose the organization actually cares about.

## Managing the Narrative Gap

Not every narrative situation is a story waiting to be told. Some are gaps waiting to create problems. The narrative gap is the period between when an engagement has started and when it has produced enough visible evidence to support a confident institutional claim. During that period, sponsors may be impatient, steering committees may ask for updates, and senior leaders may want something to point to before anything is yet fully proven.

This is one of the places where the earned-narrative thesis gets tested in practice. The principled position is easy to state: do not narrate before it is true. That position is harder to hold under institutional pressure. If the team says nothing during the gap, sponsors may conclude that nothing is happening. If the team overclaims, it sets up a credibility problem later when the actual evidence is compared to the early framing.

The better posture is honest progress narration. Rather than claiming a result that does not exist yet, the team narrates the conditions for the result. What is now in place that was not before? What assumptions have been validated? What constraints have been resolved? What early signals â€” even if not yet conclusive â€” are pointing in the right direction? That kind of progress narration creates institutional visibility without creating a future credibility liability. It also trains sponsors to read the engagement as a sequence of real steps rather than as a leap of faith, which makes later evidence feel more convincing rather than less.

The hardest version of the narrative gap is when the engagement is genuinely struggling. In that case, the honest posture is still the right one, but honesty becomes more demanding. The team should be able to name what is blocked, why it matters, and what would need to change for progress to resume. That is not the same as admitting failure. It is the kind of institutional transparency that separates a capable FDE model from one that is managing perceptions.

## Upward Narrative: Sponsor Behavior and Mandate

Upward narrative depends not only on the words leaders choose but on what their behavior makes visible. The reason sponsor behavior matters for FDE specifically is that the model often arrives with genuine ambiguity around status. Is this a strategic capability or an experimental service? Is it a premium intervention or a durable operating function? Institutions answer those questions partly through what they see the sponsoring leader actually do.

An FDE-specific sponsor story is different from a generic change-management sponsorship story because the evidence the sponsor is responding to is specific. The sponsor has seen a workflow change that would not have changed without concentrated embedded intervention. They have watched an initiative move from coordination theater to production in a way that the normal delivery model could not produce. When a sponsor reinforces that publicly â€” by naming the engagement in a steering review, by directing new work toward the capability, by describing the model in conversations with peers â€” they are not just signaling enthusiasm. They are making a specific claim about concentrated execution force and what it produced that generic transformation programs could not.

That is what makes sponsor behavior a narrative input rather than just a support condition. A sponsor who has seen FDE work and acts on that evidence is providing the institutional version of proof by demonstration. They are converting firsthand experience into organizational signal. When that signal is consistent and specific â€” when the sponsor names outcomes rather than aspirations â€” it becomes one of the most powerful narrative assets available to the model.

The upward narrative therefore depends on keeping sponsors close enough to real evidence that their behavior stays grounded. Sponsors who are briefed on the model in the abstract but do not see the actual workflow changes or operating metrics are harder to keep engaged. Sponsors who have watched a specific engagement move through selection, entry, delivery, adoption, and transition are much more likely to tell the story with the specificity that makes it believable to other executives.

## Horizontal Narrative: Peer Credibility and Operational Advocates

The horizontal narrative travels a different path. Where the upward story moves through executive authority, the horizontal story moves through operational experience. Local advocates â€” workflow owners, operators, platform partners, skeptical early users who changed their minds â€” carry the story into parts of the organization that executive sponsorship cannot reach directly.

What makes this FDE-specific is how those advocates are created. In a conventional transformation program, change champions are often identified and asked to be enthusiastic. That process is not dishonest, but it produces advocacy that other practitioners can detect as constructed. People know when someone is acting as a designated champion rather than a genuine convert.

In an FDE model, the advocates who matter most are the ones who changed their minds because the work made their life demonstrably better. The operator who resisted the new path and then found that exception handling became manageable. The platform engineer who was skeptical about the engagement's architecture choices and then watched the bridge hold cleanly through transition. The workflow owner who expected another technology overlay and instead saw the system absorb their real operating conditions. Those people advocate differently because their evidence is firsthand and their conversion was earned rather than assigned.

This means the horizontal narrative is built less through communications and more through the quality of the engagement itself. Teams that design for real workflow fit, handle exceptions honestly, share credit for operating improvement, and leave the domain stronger than they found it will produce advocates naturally. Teams that optimize for executive visibility without creating peer-level value will find that the horizontal narrative fails to propagate no matter how strong the upward story looks.

## What the Story Looks Like in Practice

It is useful to sketch what this narrative arc looks like when it works. Consider a composite engagement in an operations-heavy workflow. The FDE team enters with a clear outcome hypothesis, a named sponsor, and a bounded first delivery target. Within the first six weeks, a specific exception-handling path is redesigned and adopted by the operating team. The cycle time for that class of exception falls measurably. The sponsor mentions it in a steering forum, not with elaborate framing but as a specific thing that changed.

An operator who was a visible skeptic at the outset has now seen that the new path handles the edge cases their team cares about. They start describing the engagement positively in conversations with peers in adjacent workflows. A platform partner who was watching from a distance asks what was built and whether the pattern is reusable. The sponsor, now seeing interest from a second area, asks the FDE team to scope a related opportunity.

By this point, the institution has not been told a strategic narrative. It has built one from evidence. Executives see a named workflow improvement and a sponsor who is doubling down. Operators see a peer who changed their mind. Platform teams see a reusable pattern emerging. The story does not need to be packaged separately because each piece of evidence is already part of the story.

When that arc is working, the storytelling task is less about construction and more about recognition and translation: recognizing the moments when evidence has accumulated enough to support a larger claim, and translating it into language that each audience can use. The executive hears about mandate and funding leverage. The operator hears about workflow change and operational relief. The platform team hears about reusable patterns and reduced duplication. The facts are the same. The emphasis is calibrated to what each audience needs to act.

[Placeholder: insert a real or approved composite example drawn from lived experience once the team decides what should be explicit, anonymized, or composite.]

## The Story Changes By Audience But Not By Facts

Different audiences do need different versions of the story. Executives may care most about mandate, funding logic, and institutional leverage. Platform leaders may care more about reusable patterns and whether the work is reducing duplicate build. Operators may care whether the new path actually works under pressure. Peer delivery leads may care whether FDE creates or relieves coordination burden.

None of that is a problem. Calibrating emphasis by audience is not dishonest. It is necessary. What would be a problem is changing the underlying facts to satisfy each audience â€” attributing a larger economic effect than the evidence supports for an executive audience, or downplaying control implications for an operator audience because the full picture is inconvenient.

The chapter should be strict here. A good FDE story changes emphasis by audience, not reality by audience. It remains anchored to the same underlying evidence regardless of who is in the room.

That is one reason the artifact trail matters so much for storytelling. When the work has produced structured evidence â€” milestone progression, workflow adoption metrics, decision records, transition outcomes, platform contributions â€” the narrative can be adapted without becoming fictional. The same underlying record can support an executive summary, a peer debrief, a platform contribution note, and an operator retrospective without asking anyone to reconstruct what happened from memory or fill gaps with interpretation.

## Stories Built From Artifacts Are Stronger Than Stories Built From Memory

Many organizations tell internal success stories by asking a few central people to remember what happened, then polishing those memories into a case study. That process is not always dishonest. It is still fragile. Memory overweights what was dramatic, recent, or flattering. It underweights what was slow, cumulative, or quietly important. The exception-path redesign that made the biggest difference operationally may have been less memorable than the executive demo that preceded it.

The stronger model is to build the story from evidence the work already produced:

- milestone progression showing what shipped and when
- workflow and adoption metrics showing what changed in operating behavior
- decisions made and why they mattered, including the tradeoffs that were accepted
- metrics that moved and the baseline they moved from
- transition evidence showing the gain held after the FDE team stepped back
- platform or method contributions that emerged from the engagement

Chapter 9 argued that the model should prove value through evidence. Chapter 10 showed that transition credibility depends on a usable transfer package. Chapter 11 showed that pattern harvest depends on artifacts produced during the work. Chapter 14 adds the final payoff: the same evidence trail becomes a stronger internal narrative because it does not need to be reconstructed from oral history. Narrative built from artifacts is harder to dispute, easier to adapt by audience, and more durable when personnel change and institutional memory fades.

Coding assistants can reduce the cost of keeping those artifacts current. They can help summarize milestone records, package adoption evidence, and surface reusable patterns from decision logs. That reduces the burden of evidence maintenance significantly. The point is not to generate narrative synthetically. It is to keep the underlying evidence structured well enough that narrative can be assembled honestly when the moment calls for it. Legitimacy still comes from the operating evidence. The assistant helps make that evidence accessible.

## What Good Storytelling Looks Like

Good FDE storytelling does not feel like hype. It feels proportionate. The claim grows because the evidence grows. Sponsor behavior matches the words. Local advocates reinforce the story because they have seen the work themselves. Different audiences hear different emphases, but the underlying facts stay stable. The narrative moves from one win to the next without pretending every success proves everything.

The two-axis discipline helps here. The upward story is doing its job when executives who were skeptical are now using the engagement as evidence in adjacent forums and when funding logic shifts from "let's see if this works" toward "let's build more of this." The horizontal story is doing its job when peer teams who were cautious are now asking to be included and when operators describe the capability in their own language without prompting.

Both stories fail in recognizable ways. The upward story fails when it becomes pure optics â€” when the organization narrates legitimacy before the work has really earned it and when the evidence on closer inspection does not match the claim. The horizontal story fails when it relies on designated enthusiasm rather than operational conversion â€” when practitioners do not repeat the story because they have not actually experienced what the story describes.

The chapter should therefore reject both failures. It should show how to turn real operating change into a narrative strong enough to travel upward and outward without needing to be embellished in either direction.

## The Story Is Part Of The Capability

Storytelling is not an optional wrapper around the work. It is part of how the institution decides what the work means, what it deserves next, and whether it should keep expanding. The strongest stories do not come from charisma alone. They come from commitment loops, specific sponsor behavior, operationally-converted local advocates, and evidence preserved well enough that later narrative can remain honest across both the mandate and credibility dimensions.

That is why the chapter should feel practical rather than performative. FDE does not sustain itself by being misunderstood as magic. It sustains itself when the organization can see what changed, who believes it and why they believe it, and what further commitment now makes sense because of that evidence.

The next chapter shifts to the opposite discipline. If this chapter explains how legitimacy is built, Chapter 15 will explain how credibility is protected when the model fails, drifts, or gets misapplied.

<div style="page-break-after: always;"></div>

# Chapter 15: How Forward Deployment Fails

The forward deployed model is now visible enough that many institutions want the association before they have built the operating discipline. They want the speed, the technical credibility, and the promise that AI work will finally land in production. What they often adopt, however, is the label rather than the model. The result is not a clean near-miss. It is a set of recurring failure patterns that are expensive in highly recognizable ways.

That distinction matters because diluted implementations do more than underperform locally. They also create confusion about the model itself. When an institution relabels solution engineering, managed support, or emergency execution help as Forward Deployed Engineering, the eventual disappointment gets attributed to the model rather than to the imitation. A chapter on failure is therefore not a side note. It is part of defining the model's boundary.

The goal here is not to mock organizations that made reasonable choices under delivery pressure. Most of these failures emerge from sensible local decisions made without the full operating system around them. The value of naming them is diagnostic. An executive reader should be able to look at a current program, recognize the active pattern, and judge whether the model has been implemented in substance or only in appearance.

## The Value of Naming Failure

Any operating model that becomes fashionable is vulnerable to thin imitation. The visible parts are easier to copy than the discipline underneath them. McCardel's writing is useful here because it makes that distinction explicit: teams can reproduce the outward appearance of field-embedded technical work without reproducing the commitment to real engineering contribution, honest feedback to the core platform, and usefulness under live operating conditions.^[SRC-050]

That is why failure signatures matter. Without them, almost any team that works closely with the business can claim the label. With them, the institution can separate a real delivery-and-learning capability from a renamed shared service. The six failure modes below are best read as the negative image of the earlier chapters. Each one names what happens when one of the model's essential disciplines is weakened, skipped, or translated into something more comfortable but less effective.

## A Composite Pattern in Practice

Consider a plausible internal pattern. A bank creates an "FDE" team after an AI pilot stalls on integration and adoption. The first engagement works well enough to earn sponsorship because the embedded team clears blockers fast, makes local architecture decisions, and gets a workflow into production. Twelve months later, however, the same team is still attached to the same domain. It handles escalations, owns the context for key decisions, and keeps a growing library of local workarounds alive because no one else can safely operate them. The platform team has not absorbed the lessons, the domain team cannot run independently, and leadership has started asking whether this expensive specialist group is really just a premium support layer.

That example is not a single failure. It is what Chapter 15 is about: the way several smaller distortions compound into a recognizable operating pattern. The team may have started with real value. The problem is that the institution never converted that early value into transfer, reuse, or leverage. What follows names the main failure shapes inside that broader pattern.

## Failure Mode 1: The Label Without the Substance

The simplest failure is a relabeling exercise. A team is renamed Forward Deployed Engineering without any meaningful change in craft, mandate, or output. The people may be capable and the stakeholders may value them, but the actual work is primarily configuration, implementation support, pre-sales translation, or solutions demonstration. There is little original engineering, no meaningful platform contribution, and no evidence that the team changed what the institution can now build.

Orosz's analysis of the role market is useful because it shows how often the FDE label is applied to jobs that are actually closer to solution engineering or customer implementation.^[SRC-052] That is not a critique of those functions. They are legitimate functions. The problem is representational. A solutions role optimized to explain or configure existing capability is being mistaken for a field-engineering role optimized to create new capability under live conditions and feed what it learns back into the wider system.

The warning signs are visible early. The team cannot point to engineering work it shipped into production. It cannot name platform changes that exist because of what it learned in the field. Its engagement cadence looks more like stakeholder coverage than delivery. When asked what would be different in the institution if the team had never existed, the answer is mostly a set of presentations, demonstrations, or assisted configurations. That is a sign that Chapter 2's definition was borrowed rhetorically rather than implemented operationally.

## Failure Mode 2: The Service Layer Without the Engineering

This failure mode needs a sharper distinction than the earlier draft made, because two different pathologies can end in what looks like the same outcome.

The first subtype is a genuine FDE engagement that succeeds initially and then never exits. A domain team is under pressure, the embedded team is useful, and the easiest short-term decision is to keep the FDE team present to handle operational issues, escalations, and incremental change. Over time the engagement stops producing new capability and starts providing ongoing cover. The embedded team is no longer accelerating execution and transfer. It is absorbing risk on behalf of the institution.

In an internal enterprise model, the seduction is not billable revenue. It is easier funding and easier politics. The team looks busy, the business sponsor feels protected, and central leadership can justify keeping headcount in place because disengagement appears risky. But what the institution now has is a standing support layer funded as if it were a transformation capability. Chapter 10 exists partly to prevent this exact drift. If the exit path, ownership transfer, and readiness evidence were never designed from the beginning, support gravity will usually win.

The second subtype is more basic: the team was never really scoped as FDE in the first place. It was assembled to do ongoing implementation support, internal account management, operational concierge work, or post-launch care, and then given the FDE title because the label had more strategic weight. This is not governance drift after an initially healthy start. It is a definition failure from day one. The wrong capability was funded under the right name.

McCardel's writing is useful here because it makes clear that genuine FDE is not a permanent comfort layer between a sponsor and the work.^[SRC-050] The warning signs differ by subtype. In the first, the team once shipped meaningful new capability but is now measured on response, continuity, and presence. In the second, the team was measured that way from the beginning. The remedies therefore differ. Drift after success can sometimes be corrected with exit discipline and a reset of scope. Foundational mis-scoping usually requires redesigning the team's purpose, metrics, and staffing model.

## Failure Mode 3: The Rescue Team That Never Leaves

The third failure is not mainly about the work itself. It is about what the work leaves behind. In this pattern, the embedded team enters a struggling initiative, stabilizes it through concentrated execution force, and then fails to transfer enough capability to let the domain team operate without it. The local program improves, but the surrounding institution becomes more dependent on the embedded team for judgment, execution, and memory.

Cabin Consulting's framing is useful because it treats dependency as a structural outcome of engagement design rather than a character flaw in the consultants or the client.^[SRC-101] If knowledge remains tacit, if artifacts are handed over without the context needed to use them, and if incentives reward continued presence over successful exit, dependency is a predictable result. The problem is not that the team was too helpful. The problem is that the engagement was built in a way that externalized capability rather than transferring it.

The Team Topologies lens sharpens the same point. An enabling team that becomes a standing dependency is not enabling anyone. It has become a blocker to fast flow.^[SRC-102] For an internal FDE model, that means a domain team still cannot make operational or architectural progress without asking the embedded team to step back in. The relationship may feel successful in the short term because outcomes improved while the embedded team was present. The real test comes later, when capacity is withdrawn or priorities move and the supposedly enabled team cannot proceed on its own.

This failure is particularly dangerous because it flatters everyone involved. Sponsors see improvement. Domain teams feel supported. The FDE team feels indispensable. Only later does the institution discover that it bought heroics rather than capability transfer. Chapters 4, 6, and 10 are all, in different ways, designed to prevent this outcome.

## Failure Mode 4: The Team That Quietly Owns Everything

Shadow ownership is the most durable failure in the chapter because it can survive long after the original engagement changes shape. In this pattern, the FDE team builds systems, workflows, and decision logic that nominally belong to the domain or platform team, but formal ownership never quite transfers. Escalations still route back to the embedded team. Architectural questions still come back to the people who built the first version. Incident response still depends on their context. No one fully intended to create a parallel ownership structure, but one emerges anyway.

Convotis is useful here because it names the mechanism clearly: unresolved governance friction produces ownership blur and shadow architectures.^[SRC-103] The organization does not make a hard ownership decision, so it pays a long-running tax in ambiguity instead. Capgemini's research adds institutional weight to the same pattern in AI transformation. When AI capability is built in silos and disconnected from core engineering processes and governance, fragmentation becomes the expected outcome rather than an edge case.^[SRC-104]

The warning signs are operationally concrete. No formal ownership transfer has been completed for the systems the team introduced. Escalation paths still point to the embedded team rather than to a named long-term owner. Architectural decisions involving those systems cannot move without people who were part of the original engagement. The domain team talks about the embedded team as the owner of a class of work rather than as the team that helped establish it. Once this pattern settles in, unwinding it is hard because the organization has allowed responsibility, knowledge, and authority to drift out of alignment.

## Failure Mode 5: The Field Team That Stops Teaching the Platform

One of the model's core promises is that local delivery does not stay local. The field team solves real problems under production conditions, and what it learns improves the platform so the next engagement starts from a stronger base. When that loop breaks, the institution still gets isolated wins, but it does not get compounding capability.

This failure usually does not look dramatic from inside a single engagement. The team is busy. Delivery pressure is real. The fastest path is to solve the local problem with a bridge, a manual workaround, or a domain-specific pattern and move on. If there is no rhythm that forces those learnings back into the platform, the same class of friction appears again in the next engagement and gets solved again, slightly differently, by a different team.

Bottcher's platform-as-internal-product framing is useful because it clarifies what the missing move actually is. A healthy platform reduces backlog coupling through self-service and harvests proven team needs into reusable capability.^[SRC-105] A broken field-to-core loop does the opposite. It leaves every team to rediscover the same gaps, keeps local work trapped in engagement artifacts, and turns the platform into a passive shared service rather than a product that becomes more useful with use.

The warning sign is repetition. If successive engagements require the same manual bridge-building, the same local tooling, or the same ad hoc governance workaround, the institution is not learning at the rate it thinks it is. It is paying repeatedly for the same discovery. Chapter 6's field-feedback discipline, Chapter 9's platform contribution metrics, and Chapter 11's pattern-harvesting logic all exist to prevent this kind of silent non-compounding.

## Failure Mode 6: The Economics Misread From the Start

The final failure happens one level above team behavior, in how the institution funds and evaluates the model. Forward deployment looks expensive if it is judged as project-scoped labor attached to a narrow local budget line. Embedded engineering is concentrated, senior, and not easily attributable to a single delivery stream in a clean accounting sense. If an institution insists on evaluating the model as if it were a conventional shared service or a project-by-project staff augmentation layer, it will almost always conclude that the capability is overpriced.

That conclusion usually comes from the wrong frame. The relevant question is not whether the team's local unit cost looks high against the immediate project it touched. The relevant question is what the team changed that would not have changed otherwise, what capability it transferred, what platform improvements it triggered, and what later work now moves faster because the team existed. Chapter 9's contribution logic matters here because strict attribution is usually too narrow a test for a capability designed to create institutional leverage.

McCardel's economics framing is useful because it points toward the full contribution picture rather than the visible local footprint.^[SRC-050] In an internal enterprise setting, the healthy funding conversation is about transformation infrastructure, leverage across multiple domains, and the rate at which concentrated field work leaves behind reusable capability. The unhealthy one is about whether a centrally funded team can justify itself inside individual domain budgets quarter by quarter.

The warning signs show up in planning and review language. Leaders ask how many projects the team touched rather than what institutional constraints the team removed. They treat the model as expensive delivery capacity rather than as a force multiplier. They ask whether the embedded team could be replaced with cheaper implementation support. Once the model is evaluated that way, it is usually cut before it has enough engagement history to demonstrate the compounding effects that make the economics rational.

## Recognizing the Pattern Early

The six failures above are not equally visible at the same time. Some are obvious in hiring and team design. Others are only exposed during transition or after a portfolio of engagements has accumulated. The diagnostic questions therefore need timing as well as content.

| Failure mode | Usually visible when | Recovery difficulty |
| --- | --- | --- |
| Label without substance | hiring, mandate design, first 60-90 days | moderate if caught early; hard once expectations are set |
| Service layer without engineering | mid-engagement or renewal cycle | moderate for drift; high for foundational mis-scoping |
| Rescue team that never leaves | late engagement or first attempted exit | high unless transfer is reinvested in deliberately |
| Team that quietly owns everything | transition, incident escalation, architecture review | high and increases over time |
| Field team that stops teaching the platform | across multiple engagements | moderate if platform rhythms are restored quickly |
| Economics misread from the start | funding model, QBRs, annual planning | high unless leadership changes the measurement frame |

The direct questions remain simple. Is the team shipping real engineering work into production, or mainly configuring and presenting? Is the engagement reducing dependence on the embedded team, or normalizing it? Are proven field learnings becoming reusable platform capability, or staying local? Is ownership being transferred explicitly, or left to implication? Is the model being evaluated on institutional leverage, or on narrow local cost and presence?

The practical point is that not all failures harden at the same rate. The first, second, and fifth can often be corrected if the institution changes scope, metrics, and operating rhythm early enough. The third and fourth usually require more deliberate repair because capability and accountability have already drifted out of place. The sixth is politically difficult because it sits in budgeting and governance rather than in delivery mechanics, but it must still be corrected if the capability is expected to survive long enough to compound.

## What These Failures Have in Common

The common pattern is not bad intent. It is incomplete implementation. Each failure mode follows from leaving out one of the disciplines that make the model work. Title drift follows from a weak definition. Service-layer drift follows from missing exit discipline. Rescue-team dependency follows from engagement design that externalizes knowledge. Shadow ownership follows from deferring explicit transfer of accountability. The broken feedback loop follows from treating platform contribution as optional. Economics failure follows from judging a capability investment as if it were ordinary delivery labor.

That is why these are better understood as predictable outcomes than as isolated accidents. If an institution adopts the label without building the operating conditions behind it, these are the patterns it should expect to see. The chapter therefore does not argue that forward deployment fails by nature. It argues that forward deployment fails in recognizable ways when the model is implemented halfway.

That is also why the failures are useful. They tell an executive reader where the correction needs to happen. A current program showing one or more of these symptoms is not necessarily beyond repair. But it is no longer enough to say that the team is busy, valuable, or well-liked. The institution has to decide whether it wants a true forward deployed capability, with the disciplines that make it compounding, or a more comfortable substitute that will eventually be mistaken for proof that the model itself does not work.

The next chapter turns from these failure patterns to the opposite question: what it looks like when forward deployment stops depending on heroics and starts operating as durable institutional capability.

<div style="page-break-after: always;"></div>

# Chapter 16: From Heroics to Institutional Capability

The early life of a Forward Deployed Engineering function often depends on a few unusually capable people. They can enter a messy situation, build trust quickly, make technical progress under ambiguous conditions, and produce visible outcomes before the rest of the institution is ready to support them properly. That kind of performance matters. Without it, many organizations would never generate enough belief to keep the model alive long enough to matter.

But heroics are not the same as capability. Heroics can prove that something is possible. They cannot, on their own, make it repeatable. An institution has built a real capability only when the performance no longer depends on a small number of exceptional people compensating for weak structure. It has to be visible in the operating system: in how teams are staffed, how work is governed, how value is reviewed, how learning is reused, how ownership is transferred, and how the function is funded over time.^[SRC-106]

That distinction is the purpose of this chapter. Chapter 15 described how the model fails when institutions adopt the label without the discipline. This chapter asks the opposite question: what has to become durable for forward deployment to stop behaving like a heroic intervention and start functioning as an institutional capability.

## Heroics Are Useful, but They Are Not the End State

An early FDE team often has to do more than deliver. It has to create belief. It has to prove that difficult workflow, architecture, and adoption problems can be solved in live conditions. In the earliest phase, that almost always means asking a small team to carry an outsized share of ambiguity, stakeholder management, and delivery pressure.

That phase is not a mistake. It is often unavoidable. What becomes a mistake is treating the early phase as the mature form of the model. If the capability still relies on the same small cluster of people to unblock every hard situation, hold the key technical context, settle every cross-functional dispute, and rescue every struggling engagement, then the organization has not scaled the model. It has merely expanded its dependence on heroes.

The stronger version of the argument is not that early concentration is bad. It is that early concentration has a specific job. In a healthy first phase, heroics prove the model, create the first credible evidence base, surface the platform gaps the institution had not named yet, and buy time for governance and operating design to catch up. That is a legitimate use of exceptional people. The problem starts when the institution keeps asking them to do that forever.

McKinsey's capability-building work is useful here because it separates light interventions from the deeper work of embedding a new way of operating.^[SRC-114] The point is not simply to train more people after the fact. The point is to make capability building part of the transformation itself, so the institution does not remain permanently dependent on a few early operators.^[SRC-107]

## What Institutional Capability Actually Means

Institutional capability is not a synonym for competence. It is not even a synonym for team quality. McKinsey defines it more usefully as an integrated set of people, processes, and technology that together create durable advantage.^[SRC-106] For this book's purposes, that definition needs one more layer: governance and incentives. A forward deployed model becomes institutional when the surrounding organization knows how to direct it, evaluate it, learn from it, and sustain it without reinventing the function each quarter.

That means an institution should be able to answer a more demanding set of questions than "Do we have good people?" It should be able to say how engagements are selected, what the standing operating rhythms are, which platform obligations are mandatory, who owns the benefits after transition, how the function is funded, what talent paths feed it, and what evidence shows that later engagements are getting stronger because earlier ones happened.

When those answers are missing, the function may still be producing value. But it is producing value in a fragile way. It is closer to a repeated intervention than to a durable capability.

## A Three-Stage Progression

The cleanest way to understand the transition is to treat it as a progression with three stages.

| Stage | Primary goal | What the team is optimizing for | Main risk if the organization stalls here |
| --- | --- | --- | --- |
| Proof | show that the model works in live conditions | speed, trust, first visible outcomes, first evidence base | the team becomes admired but exceptional, with no broader system behind it |
| Stabilization | turn repeated wins into repeatable routines | clearer selection logic, operating rhythm, transition discipline, platform obligations | the team stays effective but semi-exceptional, with fragile governance and uneven ownership |
| Institutionalization | make the capability durable beyond particular individuals | portfolio funding logic, decision rights, talent system, evidence systems, reusable platform support | the function hardens into a branded specialist group without compounding institutional leverage |

This progression matters because the right question changes by stage. In proof, the question is whether the team can land real work and create belief. In stabilization, the question is whether that early success is being converted into routines, ownership, and evidence. In institutionalization, the question is whether the model now survives normal personnel change, normal budgeting scrutiny, and normal organizational complexity without collapsing back into heroic concentration.

## What Has to Become Durable

Several elements have to stabilize before a forward deployed function stops depending on exceptional improvisation.

First, the operating rhythm has to become regular. A durable capability cannot depend on occasional sponsor attention or improvised steering conversations. It needs recurring business reviews, clear metrics, standing delivery cadences, and a visible mechanism for escalating cross-functional issues. McKinsey's work on transformation offices is useful because it shows what this looks like in practice: a central coordinating mechanism can provide air traffic control, KPI discipline, and review rhythm early on, but its job is not to stay exceptional forever. Its job is to help establish a future way of working that the broader institution can absorb.^[SRC-110]

Second, the governance model has to become explicit. The institution needs clear decision rights, clear mandates, and clear roles for the bodies that govern the capability. McKinsey's operating-model research is useful here because it treats governance as a high-impact variable, not as administrative overhead.^[SRC-111] For FDE, that has to mean more than a steering committee with a vague charter. The recurring decision-right domains need to be named: who selects engagements, who decides when a platform issue must be escalated into core roadmap work, who judges transition readiness, who owns post-delivery benefits, and who decides when a local pattern should migrate into reusable platform support.

Third, the learning loop has to compound. Team Topologies and Bottcher are useful together on this point. A scalable capability does not just add more teams. It improves the conditions under which teams can deliver by reducing unnecessary coupling and converting proven local solutions into reusable support.^[SRC-108] ^[SRC-105] If each new engagement still rebuilds the same local bridges, negotiates the same platform exceptions, and depends on the same people to move hard decisions, then the institution is not compounding. It is repeating.

## From Strike Team to Operating System

One of the hardest transitions is moving from a successful strike-team posture to a real operating system. Early on, a concentrated team is often valuable precisely because it can cut across boundaries faster than the institution normally allows. That speed is part of the point. But over time, the organization has to decide whether it wants repeated interventions or an embedded capability.

The difference is visible in what becomes standard. In a strike-team model, the team itself carries the standards, the context, and the energy. In an institutional model, more of that moves into the environment around the team. Selection logic becomes clearer. Review routines become regular. Transition expectations are explicit. Platform contribution is not optional. Benefits are not assumed; they are tracked, owned, and reviewed.

The contrast is easier to see directly:

| Dimension | Heroic team | Institutional capability |
| --- | --- | --- |
| Delivery wins | driven by exceptional people | supported by repeatable routines and evidence |
| Governance | negotiated through relationships | guided by named decision rights and standing forums |
| Funding | defended engagement by engagement | reviewed as a portfolio-level capability with strategic leverage |
| Platform learning | dependent on motivated individuals | required through normal operating rhythm and artifact flow |
| Ownership after delivery | often diffuse or personality-dependent | assigned explicitly with reviewable follow-through |
| Talent model | a few people can do almost everything | leadership roles, apprenticeship paths, standards, and role architecture exist |

This does not mean the capability becomes bureaucratic. It means it becomes legible. A mature FDE capability should not need extraordinary effort just to remember why an engagement started, what changed, who owns the result now, and what the next team should inherit from it. Those should be normal properties of the system. That is also where Chapter 9 and Appendix I matter more than draft_v1 made explicit: institutional capability depends on recurring evidence, review artifacts, ownership records, and pattern-harvest artifacts that make progress inspectable rather than anecdotal.

## Ownership and Sustainment Have to Outlive Delivery

One of the clearest signs that a capability is maturing is that value sustainment no longer depends on goodwill. PMI's benefits-realization work is useful here because it emphasizes that benefits have to be identified, delivered, and sustained, with explicit accountability for that chain.^[SRC-109] ^[SRC-112] That is a useful corrective to the common pattern in which a transformation function proves local value, hands over loosely, and then hopes the benefit persists.

For FDE, this has several implications. Someone has to own the benefits after the initial delivery push. Someone has to own the operating metrics that matter after the embedded team has reduced its presence. Someone has to be accountable for whether the claimed capability is actually being used, maintained, and extended. If those obligations are diffuse, then the function is still operating more like a project accelerator than an institutional capability.

This is also where Chapter 10's transition discipline and Chapter 11's pattern harvest become part of the same story. Transition without sustained ownership is fragile. Pattern harvesting without sustained ownership becomes archival rather than operational. A durable capability needs both.

## Funding Has to Match the Real Nature of the Model

The funding model is one of the clearest tests of whether an institution understands what it has built. If forward deployment is funded and defended one project at a time, as if it were expensive delivery labor attached to a local budget line, the organization will keep forcing the capability back into a narrow short-term frame. The function will be pressured to justify its existence in the smallest visible unit rather than in the broader leverage it creates.

PMI's benefits-realization framework is useful because it ties value back to strategy, portfolios, programs, and sustained business ownership rather than to isolated project completion.^[SRC-112] That is much closer to the right frame for a mature FDE capability. Once the engagement record is credible, the capability should increasingly be understood as part of the institution's strategic execution infrastructure. That does not remove the need for discipline. It changes the unit of judgment.

A more mature funding review sounds different from a project-cost challenge. It asks:

- What local outcomes changed that would likely not have changed otherwise?
- What portfolio leverage did the function create across multiple engagements or domains?
- What capability assets were left behind: reusable patterns, platform improvements, transition packages, evidence systems, or talent uplift?

Those are the questions that let leadership judge whether the model is compounding. An institution that never makes that shift will often misread the model forever. It will see a costly specialist team instead of a capability that changes how the organization executes.

## Talent Has to Become a System

A mature capability also needs a durable talent model. It cannot depend forever on finding a few extraordinary people who can do everything: architecture, delivery, stakeholder management, platform translation, value proof, and transition design. Early teams may need more of those people than the mature model does. But if the institution never turns that early talent pattern into a repeatable system, it stays fragile.

McKinsey's work on digital transformations is useful because it emphasizes that talent outcomes are shaped by leadership, standards, role architecture, and organizational design, not just by hiring volume.^[SRC-113] That is important for FDE. The mature question is not only whether the team can recruit strong people. It is whether the institution has created leadership roles, apprenticeship paths, standards of judgment, and career structures that can reproduce the capability without diluting it.

This is where Chapter 13 connects directly to institutionalization. Hiring the founding team is not the same as building the talent engine. An institution has a real capability only when it can grow, develop, and retain the next generation of operators without relying entirely on external hiring or founder-level exceptionalism.

## Why Institutions Stall in the Middle

Institutionalization is not only a design problem. It is also a political one. Many organizations are willing to admire a heroic strike team long before they are willing to fund and govern a durable capability. The semi-exceptional middle state can feel attractive because it delivers visible wins without forcing harder changes to budgeting, platform obligations, ownership norms, or governance.

That is why some organizations stall after proof. The heroic version is easier to celebrate. The institutional version is harder because it requires other leaders to give up ambiguity. It requires naming owners, formalizing decision rights, changing how work is funded, and making platform learning mandatory rather than discretionary. In other words, it requires the surrounding institution to change, not only the FDE team to perform.

## A Practical Test for Maturity

The easiest way to tell whether a capability has become institutional is to ask what would happen if a few of the strongest people left.

If progress would stall because key context lives only in their heads, governance would become unclear without their relationships, platform learning would stop because no one else can translate field experience into reusable patterns, and sponsors would lose confidence because the story depends on those individuals' credibility, then the institution is still running on heroic concentration.

A more mature answer sounds different. The people would still matter, but the system would remain intelligible. Review rhythms would continue. Engagement selection would still work. Platform obligations would still be enforced. Benefits ownership would still be assigned. New leaders could step into defined roles with real support. The capability would lose some sharpness temporarily, but it would not lose its shape.

That is the standard Chapter 16 is arguing for. The goal is not to remove human excellence from the model. The goal is to stop requiring extraordinary improvisation as the hidden subsidy that keeps the model alive.

## The Point of Institutionalization

Institutionalization is sometimes described in lifeless terms, as if the goal were to formalize a once-creative function into a slower administrative one. That is not the goal here. The goal is to preserve the model's strengths by giving them a durable home.

Forward deployment matters because it closes the last-mile gap between strategic intent and real operating change. If that capability remains permanently dependent on a few exceptional people, then the institution has not really solved that gap. It has only found a temporary way to overpower it. A real institutional capability does something more demanding: it makes high-quality forward-deployed work reproducible, governable, fundable, and learnable across time.

A practical closing test is simple: does the institution now have a capability that can select work clearly, review it regularly, transfer ownership credibly, harvest patterns reliably, and defend its funding in portfolio terms rather than heroic anecdotes? If not, the transition is not complete, no matter how impressive the current team may be.

That is the real transition from heroics to capability. Not the disappearance of strong people, but the emergence of a system strong enough to compound what they start.

<div style="page-break-after: always;"></div>

# Appendix I: Artifact-Driven Engineering With Coding Assistants

If the main book argues for a forward deployed model, this appendix explains how to run that model without building a memory-dependent organization.

The central claim is straightforward. AI should not be treated mainly as a code generator. It should be treated as a system for creating, maintaining, checking, and reusing the artifacts that let an engineering organization think, ship, operate, and learn in public. Those artifacts are the working memory of delivery. If they live only in chat and human recollection, the apparent speed is fragile. If they live in the repository and are tied to tests, pull requests, runbooks, and review rules, they become compounding capability.

Start repo-first.  
Keep reasoning, rules, tests, runbooks, and memory in the repository.  
Let agents generate and maintain those artifacts.  
Let evidence advance state.  
Use external tracking systems only when the organization genuinely needs an overlay.

That is the model most likely to work for a large engineering team without adding unnecessary friction.

## The Real Goal

The purpose of artifact-driven engineering is not to create more paperwork. The purpose is to make five kinds of state durable and inspectable:

- what the team is trying to achieve
- what the team decided and why
- how the team knows the work is correct
- how the delivered system is operated
- what the organization should reuse next time

Those needs map to different artifacts:

- epics, stories, and acceptance criteria define intent
- ADRs define decisions
- tests and evals define quality
- pull requests and session logs define execution
- runbooks and handoff packages define operational continuity
- source notes, pattern records, and skills define harvest

The important move is not simply to create these artifacts. It is to keep them close enough to the engineering workflow that agents and humans can both update them without context switching into a second operating system.

## Repo-First, Not Tool-First

Many teams assume the natural destination for planning and status is an external project-management system. Sometimes that is necessary. Often it is just inherited habit.

The default recommendation here is narrower and more pragmatic:

- the repository should be the source of truth for engineering reasoning and engineering evidence
- the repository should be the source of truth for agent instructions
- the repository should be the source of truth for tests, evals, runbooks, and operational guidance
- current delivery state should be derived from repository events where possible

That does not mean every artifact must be a markdown file. It means the repo should remain the canonical home for the things engineering teams most need to trust.

This recommendation needs one hard boundary. The repository should be the source of truth for engineering truth, not automatically for every form of enterprise coordination truth. Large organizations often need a broader operating surface for sequencing, dependency management, portfolio review, compliance workflow, and non-engineering participation. The mistake is not using an overlay. The mistake is letting the overlay become more authoritative than the evidence.

This matters because engineering teams live in the IDE. Agents also operate most effectively when the artifact surface is local, versioned, and reviewable. Every extra manual touch point outside that surface introduces friction, delay, and drift. The goal is therefore not repo-only ideology. The goal is to keep truth as close to evidence as possible, then publish outward from there.

## What Agents Should Actually Do

Agents are not just consumers of artifacts. They are producers and maintainers of them.

In a healthy operating model, agents should be able to:

- generate epics from specs, repeated requests, or detected gaps
- generate stories from an epic and propose implementation slices
- generate acceptance criteria from intended behavior
- generate ADRs when a design fork appears
- generate bug records from failing tests, stack traces, or incident notes
- generate tech debt entries from shortcuts, TODOs, or review comments
- update runbooks and handoff notes from merged pull requests
- propose status changes from objective evidence

This is the practical meaning of AI-directed artifact creation and maintenance. The agent does not merely write code. It helps maintain the memory layer around the code.

The next question is where those updates can happen. In a repo-first model, agents should work locally first and update external systems second. If a team uses Jira, GitHub Projects, Linear, or another project layer, agents can read from it and update it where three conditions hold: the external field is clearly downstream of repository evidence, the update rule is auditable, and a human can inspect or override the change when needed. That makes the external system a synchronized view, not a second manual memory surface.

The constraint is equally important. Agents should not be allowed to certify work through assertion alone. They should advance state only when required evidence exists.

That means:

- a story is not complete because the agent says it is complete
- a story is engineering-complete because the PR merged, tests passed, evals passed if applicable, and the required review gate was satisfied

Engineering completion is not the same thing as organizational completion. Depending on the work, business acceptance, operational readiness, security approval, regulatory review, rollout sequencing, or user enablement may still remain. Agents can help gather those artifacts and update the visible state around them, but they should not collapse those judgments into a single automated `done`.

The artifact system should therefore be designed so agents can generate and update artifacts freely, but completion, readiness, and release state remain evidence-backed and explicitly scoped.

## The Agent Control Plane

This is why repo-native instruction files matter so much. `AGENTS.md`, `CLAUDE.md`, and skills are not sidecar prompt aids. They are control artifacts.

They externalize:

- scope
- standards
- allowed commands
- validation expectations
- reusable procedures
- project memory

Anthropic's guidance treats `CLAUDE.md` as durable project memory that can be shared and composed across files.^[SRC-123] Its workflow guidance shows those files shaping automated review and development loops.^[SRC-124] OpenAI's Codex materials show the same pattern through `AGENTS.md` hierarchy and skills as reusable operating bundles.^[SRC-125]^[SRC-126]^[SRC-127]

This distinction matters operationally:

- session logs tell the team what an agent did
- instruction files tell the team what the agent was expected to optimize for

Both are required for observability. Without instruction artifacts, agent behavior is governed by hidden prompt craft. Without session artifacts, there is no execution trail.

## Tests And Evals Define Completion

The appendix should keep a hard line here. AI increases the speed of change more than it increases the trustworthiness of change.

OpenAI's eval guidance is clear that variable systems must be measured rather than assumed to be correct.^[SRC-116] GitHub's Copilot guidance reinforces the engineering-side version of the same point by treating assistants as useful for generating and maintaining tests, not just implementation code.^[SRC-122]

That implies a simple operating rule for large engineering teams:

- stories must have confirmation criteria
- confirmation criteria must map to tests or evals
- tests and evals must be part of the completion evidence

This is where agents become especially useful. They can propose edge cases, expand regression coverage, translate behavior descriptions into first-pass tests, and keep eval suites aligned to evolving behavior. But the durable unit is still the test or eval artifact, not the model response that suggested it.

This is also how teams should think about technical debt. Debt is not just a note that something is ugly. Debt is a visible statement that a control is currently missing. Atlassian's technical-debt guidance is useful here because it ties debt management to testing, CI, and definition-of-done discipline rather than to a tracker alone.^[SRC-138]

A good debt entry should therefore record:

- the compromise
- the trigger for revisiting it
- the missing control, test, or architectural boundary currently absent
- the owner of the debt

That turns debt into operationally useful state.

## ADRs, Runbooks, And Handoff Packages

Some artifacts belong in the repository almost by definition because they are reasoning-heavy and need versioned history.

ADRs are one example. A useful ADR should record the problem, decision, alternatives, rationale, validation approach, and enforcement boundary. Google Cloud's ADR guidance is still useful for the basic idea: preserve decision context near the work itself.^[SRC-057] In an AI-assisted environment that value increases because the next engineer or agent can see not only what the code does, but what tradeoff the team accepted.

Runbooks are another example. AWS's runbook guidance is useful because it frames a runbook as a stepwise artifact with actions, inputs, outputs, and shareable automation logic.^[SRC-128] That makes runbooks valuable for people and for automation. A good runbook is executable intent.

Handoff packages are a third example. For a large team, a handoff package should usually include:

- purpose and current owner
- key ADRs and constraints
- readiness evidence and open risks
- alert thresholds and rollback path
- common failure modes and first-response steps
- support contacts and escalation path
- known follow-up work

These artifacts are too important to be left as side conversations. They should live where engineering teams and agents can both update them under review.

## What Should Be Derived Versus Entered

Not every piece of state should be hand-entered.

Some state should be authored directly:

- story intent
- ADR rationale
- runbook steps
- acceptance criteria

Some state should be derived from evidence:

- whether a PR exists
- whether tests passed
- whether evals passed
- whether readiness checks are complete
- whether a change was deployed
- whether an item is effectively blocked by a known technical dependency

The more status can be derived from repo and CI events, the less drift the organization will carry. That is the real meaning of "live state" in practice. It is not magic real-time awareness. It is event-driven state updates tied to objective signals.

Derived state does not eliminate judgment. Many high-value questions still need human ownership:

- whether the scope is still right
- whether the work is launch-ready
- whether the risk is rising or falling
- whether the blocker is local noise or leadership material

Those judgments should still be captured as explicit artifacts or explicit fields. Automation is strongest when it removes clerical updates, not when it pretends judgment is unnecessary.

This is also where an external project system can help, but only as an overlay. GitHub Projects is useful because it supports fields, automations, and views that can reflect issue and pull-request lifecycle cleanly.^[SRC-133]^[SRC-134]^[SRC-135] A separate project system is optional when the team needs rollups, portfolio views, or broader organizational reporting. It becomes harmful when humans are forced to maintain a second truth by hand.

## Reading And Updating Jira-Like Systems

Agents can read from Jira-like systems when they need context the repo does not yet hold:

- existing epic structure
- external dependencies
- ownership and target dates
- approval state held outside engineering
- non-code work that still affects delivery

Agents can update Jira-like systems when the update is one of four types:

- synchronization of evidence-backed status from repo and CI events
- publication of outward-facing summaries derived from repo artifacts
- creation of draft work items for human review
- attachment of links back to the canonical engineering artifacts

Agents should not be the primary authors of planning truth in two places at once. If a work item exists in Jira, the safe pattern is for the agent to update the Jira record from repository evidence or to draft the Jira record from repository artifacts, not to let the two diverge into separate narratives.

This is especially important in mixed-adoption environments. Many organizations will not switch all teams at once. During that period, agents can act as translators across the boundary. They can read priorities from Jira, generate or update repo-native engineering artifacts, and publish progress back into Jira in a thinner, derived form. That is a valid intermediate operating model.

## Where The Industry Is Actually Moving

The evidence now points to a more specific conclusion than either â€œJira is dyingâ€ or â€œthe repo replaces everything.â€ The industry is moving toward agent-mediated flow across planning, implementation, and reporting. The real market split is about where the control plane sits.

Three patterns are emerging.

### 1. Backlog-centered orchestration

This model keeps Jira-like systems at the center. Agents consume work items, generate implementation plans, open pull requests, and push progress back into the backlog system. Atlassian's current direction is clearly moving this way, with Jira positioned less as a static ticket board and more as part of an AI-native software lifecycle.^[SRC-120]^[SRC-121]^[SRC-139] This model is strongest when the organization already runs broad cross-functional coordination through the backlog layer and wants AI to reduce tool-switching without changing the institutional operating surface too aggressively.

### 2. Repo-centered orchestration

This model pushes the center of gravity toward the repository, the pull request lifecycle, and local engineering artifacts. GitHub's cloud-agent direction is the clearest example. Agents plan, implement, test, update docs, and surface measurable pull-request outcomes close to the code itself.^[SRC-117]^[SRC-118]^[SRC-119]^[SRC-140] This model is strongest when engineering speed, reviewability, and evidence-backed state are the main design priorities.

### 3. Synchronized overlay orchestration

This model accepts that many organizations will operate across both planning systems and repositories for a long time. Agents synchronize context across the boundary, read work-item metadata from the backlog system, execute against the repo, and publish status and links back outward. GitHub's Jira integration is direct evidence that vendors themselves expect this mixed-tool reality to persist.^[SRC-141] Linear's agent model points in a related direction by treating agents as delegated collaborators inside the issue system while keeping humans accountable for completion.^[SRC-142]

The practical conclusion is that the near-term winner is not one tool. It is the synchronized, agent-mediated workflow.

That does not weaken the repo-first argument in this appendix. It sharpens it. If the market is moving toward synchronized systems, then the crucial question becomes where engineering truth should live. The answer here remains: keep engineering reasoning, engineering evidence, and code-adjacent operational memory closest to the repo, then publish and synchronize outward deliberately.

## When External Systems Help

The right position for a large engineering team is not "never use Jira" or "always use Jira." It is "add an external layer only when the repository alone stops being enough."

External systems are helpful when the organization needs:

- cross-repo portfolio rollups
- capacity and dependency management across many teams
- executive reporting that engineering should not hand-build every week
- non-engineering stakeholders who need stable views without reading the repo
- formal workflow controls already embedded in audit, release, or compliance processes
- a coordination surface for work that is important but not naturally code-adjacent

External systems are harmful when:

- engineers must duplicate state manually
- the ticket becomes more authoritative than the code, tests, and PRs
- status depends on someone remembering to move cards instead of on evidence
- the engineering team spends more time maintaining the overlay than using the repo

The tradeoff needs to be stated plainly. A repo-first model does give things up. It may reduce accessibility for non-technical stakeholders, make portfolio views less familiar, weaken coverage for non-code work unless the system is deliberately extended, and force an institution to rebuild reporting habits around a different evidence surface. Those are real losses. They may still be worth accepting, but they should not be hidden.

That leads to a more serious adoption sequence:

1. Start repo-first.
2. Add repo-native automation and generated views.
3. Add a reporting layer that consolidates repository evidence into stakeholder-facing summaries.
4. Add GitHub-native or Jira-like project views where coordination needs exceed what generated views can carry.
5. Keep repository evidence authoritative even when the overlay remains necessary.

That is not anti-process. It is anti-drift.

## The Reporting Layer Above The Repo

A large engineering organization does not need every stakeholder to live in the repository. It does need a trustworthy way to publish what the repository already knows.

That is where a reporting layer becomes useful. The layer can consolidate:

- issue and epic state
- PR and deployment evidence
- test and eval outcomes
- ownership and dependency data
- readiness and risk markers
- delivery summaries for leaders outside engineering

This layer can be implemented through generated dashboards, GitHub-native views, internal portals, exported summaries, or synchronized fields in an existing enterprise system. The implementation matters less than the rule: the reporting layer should consume trusted engineering artifacts and evidence, not replace them.

This is also the practical answer to the transition problem. The organization does not have to switch all teams at once. A reporting layer can aggregate across mixed states of maturity while teams move toward more repo-native execution. The appendix should therefore recommend convergence of truth, not forced uniformity of tools on day one.

That distinction matters because mixed adoption is likely to be the normal state for some time. Some teams will remain backlog-centered. Some will move closer to repo-centered execution. The reporting layer is what lets leadership and adjacent functions see one delivery picture while the operating surface underneath continues to evolve.

## A Working Model For Large Engineering Teams

For a large team, the most defensible default has six parts.

### 1. The repository holds canonical engineering artifacts

- `AGENTS.md`, `CLAUDE.md`, and skills for agent behavior
- ADRs for decisions
- tests and evals for quality
- runbooks and handoff packages for operations
- source notes and pattern records for institutional memory

### 2. Agents generate and maintain those artifacts

- epic proposals
- story proposals
- acceptance criteria
- ADR proposals
- bug and debt entries
- runbook updates
- pattern harvest outputs

### 3. Completion state is evidence-backed

- PR merged
- required tests passed
- evals passed if applicable
- review gate satisfied
- readiness evidence present where required

This step defines engineering completion, not the totality of organizational completion.

### 4. Status is derived where possible

- CI and repo events update views
- dashboards summarize state from evidence
- humans intervene mainly on exceptions, priorities, and judgment calls

### 5. A reporting layer publishes outward from the repo

- dashboards, generated summaries, or synchronized project fields provide non-engineering visibility
- the publication layer makes repo truth legible without forcing every stakeholder into repo-native workflows

### 6. External overlays remain bounded

- use them for portfolio coordination, governance, and cross-functional visibility when needed
- let agents read from and update them under explicit synchronization rules
- do not make them the primary engineering memory surface

This is the model most likely to keep engineering teams inside the environment where they already work while still giving leadership and adjacent functions a trustworthy signal.

## Anti-Patterns

Appendix I should also warn against the common failure modes.

Avoid these:

- progress lives only in chat
  Then work cannot restart cleanly and agents become context-fragile.

- artifacts are created only after implementation
  Then memory is reconstructed from hindsight instead of captured during the work.

- agents can create artifacts but not update them
  Then the memory layer decays immediately after the initial artifact is written.

- agents can mark work complete without evidence
  Then status becomes performative instead of trustworthy.

- every workflow requires a second system outside the IDE
  Then friction rises and artifact quality falls.

- the project system becomes more trusted than the repository
  Then the organization loses sight of the actual engineering evidence.

- agents update Jira or another project layer without a synchronization rule
  Then drift becomes automated instead of eliminated.

- engineering completion is presented as if it were business or operational completion
  Then leadership gets a false sense of certainty from partial evidence.

## The Practical Recommendation

For a large engineering team, the most defensible recommendation is:

Keep the repository as the source of truth for engineering memory and engineering evidence.  
Let agents generate and maintain the artifact layer.  
Tie engineering completion to tests, evals, PRs, and readiness evidence.  
Derive status from events where possible, but preserve explicit human judgment where judgment is the work.  
Publish outward through a reporting layer.  
Let agents read from and update Jira-like systems when those systems are bounded overlays, not parallel truth stores.  
Use external overlays where the organization genuinely needs broader coordination, governance, or reporting.  
Assume mixed-tool coexistence in the near term, and design synchronization around truth rather than around manual duplication.

That is what artifact-driven engineering should mean in an AI-assisted environment. Not more documents. Not more tickets. A stronger engineering memory layer, with better organizational visibility built on top of it.
