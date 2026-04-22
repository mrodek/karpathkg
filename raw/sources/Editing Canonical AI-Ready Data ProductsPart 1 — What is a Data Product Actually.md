---
title: "Editing Canonical AI-Ready Data ProductsPart 1 — What is a Data Product Actually?"
source: "https://medium.com/p/01f45581855e/edit"
author:
  - "[[Martin Rodek]]"
published: 2026-03-02
created: 2026-04-11
description: "You are currently editing Canonical AI-Ready Data ProductsPart 1 — What is a Data Product Actually?"
tags:
  - "clippings"
---
### Canonical AI-Ready Data ProductsPart 1 — What is a Data Product Actually?

![](https://cdn-images-1.medium.com/max/800/1*Ht0AkZLrCEqiTRmZNt_rLg.png)

Type caption for image (optional)

### Canonical AI-Ready Data Products

Modern AI initiatives rarely fail because models are weak. They fail because the data architecture beneath them is unstable. Definitions drift. Features are recomputed differently across teams. Governance is bolted on after the fact. Security policies fragment across APIs, streams, and analytical stores. Over time, the organization accumulates multiple versions of truth.

This series argues that the root issue is not tooling. It is the absence of canonical, contract-bound data products anchored in explicit semantics.

A data product is not a table, an API, or a Kafka topic. It is a governed semantic contract with ownership, lifecycle discipline, and policy enforcement. When data products are defined canonically and projected consistently across interfaces, AI systems become stable, composable, and auditable. When they are not, drift becomes inevitable.

We will walk through this step by step using a consistent insurance example.

The objective is not to introduce another architectural pattern. It is to show that AI at enterprise scale depends on disciplined semantic contracts and product thinking at the data layer.

---

### The Problem With the Term “Data Product”

The phrase “data product” can get thrown around loosely. It shows up in architecture decks, platform roadmaps, and governance discussions. But the meaning often shifts depending on who is speaking.

If we are going to build serious AI-capable systems, we need a disciplined definition. Otherwise the rest of the architecture becomes a collection of useful components that lack a unifying contract.

The distinction between a dataset and a data product is a good place to start. A dataset is a collection of data, typically structured around storage and retrieval. It may be curated, cleaned, even well documented. But it exists primarily as an asset in a system. A data product, by contrast, is a domain-owned data asset that formalizes either a foundational business entity or a derived analytical construct. It is governed by an explicit contract, versioned through a managed lifecycle, and operated with defined policy and quality standards.

Enterprise data mesh literature reinforces this shift toward domain-owned data products rather than centralized datasets. The emphasis is not on where data is stored, but on who is accountable for its meaning and quality. Similarly, work on compliance-aware delivery pipelines treats certain data artifacts as versioned, contract-bound entities embedded directly into operational workflows. In both cases, the center of gravity moves from infrastructure to responsibility.

That move sounds subtle. It is not.

A dataset describes stored information. A data product defines how that information is owned, versioned, governed, and made reliable for reuse. Or you think of it this way:

*A data product is a logical, governed asset defined at the semantic and contractual layer. The datasets are physical artifacts that implement it.*

---

### From Field to Product: Foundational and Derived

Before we go further, we need to draw a clear line between two types of data products.

Some data products represent core business entities. Claim. Policy. Party. Vehicle. These are foundational data products. They encode canonical business truth. They are not computed signals or analytical outputs. They model the operational state of the enterprise. Multiple domains depend on them. They have long lifecycles. Their primary responsibility is semantic stability and correctness.

Other data products are constructed from those foundations. Fraud risk. Loss ratio. Customer lifetime value. Churn propensity. These are derived data products. They are intentionally composed from one or more foundational products and often incorporate models, aggregations, or graph relationships. Their lifecycles are typically faster. Their contracts must make lineage and versioning explicit.

Both are data products. They differ in role, not in rigor.

Now lets consider the insurance fraud example. In a traditional design, fraud scoring appears as a column added to the claims table. The model runs. A number is written. Downstream systems consume it. Over time, interpretations drift. Thresholds change. The number becomes loosely coupled from its definition.

That is not a derived data product. That is a feature embedded inside a foundational structure.

If instead we define **FraudRiskAssessment** as its own data product, the boundary becomes explicit. Claim remains a foundational product. FraudRiskAssessment becomes a derived product built from Claim, Policy, Party, and other upstream sources. It has its own contract. It references a specific model artifact. It carries provenance. It can evolve independently without destabilizing the Claim definition.

This separation matters. Foundational products protect business truth. Derived products protect analytical integrity. When the two are collapsed into a single table, both degrade. When they are separated but governed under consistent semantic definitions, composability becomes possible. That composability is what ultimately enables scale, governance, and eventually AI.

If you are early in your data product journey, resist the temptation to start with derived intelligence. Begin by standardizing foundational data products. Canonical definitions of Claim, Policy, Party, and other core entities must be semantically clear, stable, and governed before higher-order signals such as fraud risk or loss ratio can be trusted. Derived products inevitably inherit the quality, constraints, and ambiguities of the foundations beneath them. If those foundations are inconsistent or loosely defined, every derived signal will amplify that instability. Derived products move faster and attract attention. Foundational products move slower and require more discipline. The order matters.

---

### Product Boundaries and Attribute Ownership

In mature implementations product boundaries are enforced through strict attribute ownership. Each attribute in the enterprise belongs to exactly one data product. Other products may reference it, but they do not redefine it.

A Claim product therefore contains attributes that describe the lifecycle and state of the claim itself. Related entities such as Policy or Party remain separate foundational products with their own contracts and ownership. If a system needs policy information associated with a claim, it resolves the relationship between Claim and Policy rather than embedding policy attributes directly inside the claim product.

This rule prevents semantic duplication from creeping back into the architecture. When attributes appear in multiple products they inevitably evolve differently over time, and the meaning of the concept begins to drift. By assigning a single product ownership of each attribute, the platform ensures that changes occur in one place and propagate consistently across all consumers.

Once these product boundaries are clear, the relationships between them can be expressed explicitly. This is where ontology enters the design.

---

### Why Meaning Comes First: The Role of Ontology

None of this works without a semantic anchor. A schema alone is not enough. A schema defines structure. An ontology defines meaning. In practice, this means that FraudRiskAssessment is defined in terms of domain concepts and relationships. A Claim hasAssessment FraudRiskAssessment. A FraudRiskAssessment is producedBy a ModelArtifact. It is influencedBy one or more FraudIndicator entities.

These relationships are not decorative. They encode constraints, grain, and lineage. They ensure that when one team says “high risk,” it maps to a formally defined classification rather than a floating interpretation.

Ontology-driven approaches to semantic interoperability consistently emphasize the importance of explicit conceptual models in maintaining coherence across heterogeneous systems. Without that layer, alignment depends on convention and memory. With it, meaning becomes machine-enforceable.

At this point, the architecture begins to change shape. A data product is no longer defined by its storage location or access method. It is defined by a semantic definition, a formal contract, accountable ownership, a managed lifecycle, and embedded policy. Security, privacy, and compliance are not add-ons. They are attributes of the product contract itself.

---

### Who Owns Meaning?

This is where architecture becomes organizational.

In a mature organization, ownership is not ambiguous. The fraud domain owns the FraudRiskAssessment product outcome. A product owner manages its contract and SLA. An ontology steward ensures that domain concepts align across claims, underwriting, and compliance. Governance enforces policy uniformly across projections.

If no one is accountable for semantic change, drift is inevitable. And drift erodes trust faster than any infrastructure outage.

---

### The Core Claim

An API is not a data product. A Kafka topic is not a data product. A table is not a data product. They are delivery mechanisms.

The product exists at a higher logical layer as a governed semantic contract. It can be projected into different forms, but its identity does not depend on any one of them.

The next part of this series turns to the question of meaning. Data products only remain stable if the concepts they represent are defined consistently across the enterprise. In [Part 2](https://medium.com/@martin_rodek/915bc7d1ceb8) we will introduce ontology as the mechanism that anchors those definitions and governs how foundational and derived products relate to one another.

Title

Subtitle