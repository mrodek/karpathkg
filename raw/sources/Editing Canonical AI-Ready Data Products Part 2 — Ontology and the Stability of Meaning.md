---
title: "Editing Canonical AI-Ready Data Products: Part 2 — Ontology and the Stability of Meaning"
source: "https://medium.com/p/915bc7d1ceb8/edit"
author:
  - "[[Martin Rodek]]"
published: 2026-03-07
created: 2026-04-12
description: "You are currently editing Canonical AI-Ready Data Products: Part 2 — Ontology and the Stability of Meaning."
tags:
  - "clippings"
---
### Canonical AI-Ready Data Products: Part 2 — Ontology and the Stability of Meaning

![](https://cdn-images-1.medium.com/max/800/1*ArtBNBVXLQFq-QgYegl_Sw.png)

Type caption for image (optional)

In the first part of this series, we distinguished between datasets and data products and introduced the difference between foundational and derived products. Foundational products encode the operational state of the enterprise. Derived products build analytical signals from those foundations. Both are governed as products, with ownership, lifecycle discipline, and explicit contracts, but a contract alone does not guarantee stability.

Two teams can implement formally correct contracts and still disagree about what a product represents. Over time those differences accumulate. Derived signals begin to drift. Models trained in one context behave unpredictably in another. The architecture fragments even though every interface appears structurally sound.

The problem is not structural. It is semantic. A schema describes how data is stored. An ontology defines what the data means and provides the conceptual framework that allows data products to evolve without silently changing their interpretation.

### From Schema to Ontology

Most enterprise systems begin with schema. Tables are designed, fields are named, and services expose them through APIs. That structure is useful, but it ties meaning to the implementation of a particular system.

Ontology works differently. It defines domain concepts independently of how those concepts are stored or transmitted. The ontology describes entities and relationships that exist in the business domain, not in a specific database. A schema describes how data is stored within a particular system. An ontology describes what the concepts in that system represent within the domain. Multiple schemas may implement the same ontology.

Consider a simplified fragment of an insurance ontology.

**Entities:**

**Relationships:**

![](https://cdn-images-1.medium.com/max/800/1*YLtdQL8wLoaZkuXDQUvg9w.png)

Type caption for image (optional)

These relationships describe how concepts interact within the domain. They exist whether the product is delivered through an API, a Kafka stream, a relational table, or a knowledge graph.

This semantic structure becomes the anchor for the data product contract.

### Ontology Stewardship and Domain Boundaries

An ontology provides a shared semantic framework for the platform, but it does not imply a centralized enterprise data model. In practice, ontology definitions typically evolve through federated stewardship aligned with domain boundaries.

Each domain maintains the concepts it understands best. A claims domain may define entities such as Claim or Coverage, while a fraud domain introduces concepts such as FraudIndicator or FraudRiskAssessment. These domain ontologies often share foundational concepts, but responsibility for evolving each concept remains with the domain that produces it.

This model mirrors domain-oriented data product governance. Domain teams own the meaning of the concepts they publish, while platform services ensure that those concepts remain discoverable, versioned, and interoperable. As business processes evolve, the ontology evolves with them, but those changes occur explicitly rather than silently altering the meaning of existing products.

### Industry Ontologies

The use of ontology to stabilize meaning across systems is not unique to internal enterprise architectures. Several industries maintain shared ontologies that define common domain vocabularies and relationships so that data can be interpreted consistently across organizations.

In financial services, the [**Financial Industry Business Ontology (FIBO)**](https://medium.com/r/?url=https%3A%2F%2Fedmcouncil.org%2Ffinancial-industry-business-ontology%2F) maintained by the EDM Council and the Object Management Group defines standardized concepts for financial instruments, contracts, legal entities, and market structures. In insurance, frameworks such as the [**ACORD Information Model**](https://medium.com/r/?url=https%3A%2F%2Fwww.acord.org%2Fstandards-architecture%2Freference-architecture) provide canonical definitions for policies, claims, coverage structures, and related entities. These initiatives illustrate an important point. Stabilizing meaning across systems requires explicit domain vocabularies, not simply consistent schemas.

Many of these industry ontologies are expressed using standards from the [**Semantic Web**](https://medium.com/r/?url=https%3A%2F%2Fwww.w3.org%2FRDF%2FMetalog%2Fdocs%2Fsw-easy) ecosystem. The [**Resource Description Framework (RDF)**](https://medium.com/r/?url=https%3A%2F%2Fwww.w3.org%2FRDF%2F) provides a graph-based model for representing entities and relationships. [**OWL (Web Ontology Language)**](https://medium.com/r/?url=https%3A%2F%2Fwww.w3.org%2FOWL%2F) allows domain concepts and constraints to be formally defined, enabling reasoning systems to infer relationships that are not explicitly stored in the data. [**SPARQL**](https://medium.com/r/?url=https%3A%2F%2Fwww.w3.org%2FTR%2Fsparql11-query%2F) provides a query language for retrieving and reasoning over these graph structures.

The ontology can be implemented in several ways. Some organizations adopt formal Semantic Web standards such as RDF and OWL, storing the ontology in graph systems and querying it through languages such as SPARQL. Others represent ontology using structured metadata maintained alongside product contracts (i.e., YAML or JSON definitions stored in version control). In many enterprises the ontology is also partially embedded in governance platforms (i.e., business glossaries and entity relationships maintained in tools such as Collibra, DataHub, or Alation).

Regardless of the implementation approach, the role of the ontology remains the same. It provides the stable conceptual framework that product contracts rely on. The ontology defines what a Claim, FraudRiskAssessment, or FraudIndicator represents within the domain, while the product contract defines how those concepts are exposed and governed as operational data products.

### Implementing the Ontology

To become operational, ontology definitions must exist as structured artifacts that systems can validate and reason about. Ontology and product contracts must exist as machine-readable artifacts that participate in the development lifecycle. Many organizations represent their ontology as structured metadata maintained in version control.

Example ontology definition:

```
ontology: InsuranceFraudDomain
version: 1.0

entities:
  Claim:
    description: Insurance claim representing a reported loss event
  FraudRiskAssessment:
    description: Analytical assessment estimating likelihood of fraud
  FraudIndicator:
    description: Observable signal associated with potential fraud patterns
  ModelArtifact:
    description: Versioned machine learning model used to produce risk assessments
relationships:
  hasAssessment:
    source: Claim
    target: FraudRiskAssessment
  producedBy:
    source: FraudRiskAssessment
    target: ModelArtifact
  influencedBy:
    source: FraudRiskAssessment
    target: FraudIndicatorAuto (YAML)
```

Data product contracts are typically defined alongside application code and validated through automated pipelines. Structural compatibility checks ensure schema evolution does not break downstream consumers. Semantic validation confirms that relationships declared in the contract align with the ontology.

Over time these artifacts integrate with platform services such as product catalogs, lineage systems, and knowledge graphs.

Ontology defines meaning. Contracts define obligations. Platform services enforce them.

### Ontology Materialized in Product Contracts

Ontology becomes operational when those semantic relationships appear explicitly in data product contracts. A contract describes how a domain concept is exposed as a product. It binds the semantic definition of the concept to operational guarantees such as ownership, lifecycle, and quality expectations.

Consider a simplified foundational data product contract for **Claim**.

```
dataProduct: Claim
type: foundational
version: 1.0
entity: Claim

attributes:
  claimId: ClaimIdentifier
  policyId: PolicyIdentifier
  claimantId: PartyIdentifier
  incidentDate: Date
  claimStatus: ClaimStatus
relationships:
  hasAssessment:
    target: FraudRiskAssessment
    cardinality: 0..*
    description: A claim may have multiple fraud assessments over time
productGuarantees:
  freshness:
    objective: claim updates available within 1 minute of system-of-record change
  updateMode:
    event-driven
  immutability:
    historical claim states are preserved through versioned events
ownership:
  domain: Claims
attributes:
  claimId: ClaimIdentifier
  policyId: PolicyIdentifier
  claimantId: PartyIdentifier
  incidentDate: Date
  claimStatus: ClaimStatusrelationships:Auto (YAML)
```

This contract does more than describe fields. It binds the product to a domain entity and declares the relationships that other products may depend on. Those relationships originate in the ontology which defines that the relationship exists in the domain. The contract defines how that relationship appears in a specific data product.

### Product Lifecycle and Deprecation

Once data products are defined through explicit contracts, they follow a lifecycle similar to other platform interfaces. Product definitions evolve as domains extend attributes, improve guarantees, or refine semantics. Versioning provides the mechanism for introducing these changes without disrupting downstream consumers.

Minor changes that remain backward compatible may occur within the same version, while structural or semantic changes require a new product version. During transitions, multiple versions may coexist so that consumers can migrate gradually rather than coordinating simultaneous upgrades.

Over time older versions are deprecated according to platform policies. By treating data products as versioned contracts rather than static datasets, the architecture allows the platform to evolve while preserving the stability that downstream systems require.

### Derived Products and the Risk of Interpretation Drift

Derived data products introduce a challenge that foundational products do not face: their meaning can change even when their structure does not.

A claim record represents a business event. Its meaning remains relatively stable over time. Derived analytical signals behave differently. A fraud score may continue to appear as a number between zero and one while the analytical assumptions behind that number evolve. Models are retrained. Indicators are reweighted. Classification thresholds change. Downstream systems may continue to consume the score as if its interpretation were unchanged. This phenomenon is known as **interpretation drift**.

Preventing interpretation drift is one of the primary reasons derived signals must be governed as data products rather than embedded attributes inside operational datasets. The product contract must make the analytical lineage of the signal explicit.

Consider the derived data product **FraudRiskAssessment** contract.

```
dataProduct: FraudRiskAssessment
type: derived
version: 2.1

entity: FraudRiskAssessment

attributes:
  assessmentId: Identifier
  claimId: ClaimIdentifier
  fraudScore: Probability
  riskClassification: FraudRiskLevel
  assessmentTimestamp: Timestamp

relationships:

  assessedClaim:
    type: hasAssessment
    target: Claim
    cardinality: 1

  producedBy:
    target: FraudDetectionModel
    cardinality: 1

  influencedBy:
    target: FraudIndicator
    cardinality: 1..*

# Analytical lineage definitions
model:
  artifactFamily: FraudDetectionModel

classificationPolicy:
  policyFamily: FraudClassificationPolicy

productGuarantees:
  freshness:
    objective: assessment produced within 5 minutes of claim creation
  updateMode:
    event-driven

dataQuality:
  completeness:
    fraudScore: 99.9%
  validity:
    fraudScoreRange: 0.0–1.0Auto (YAML)
```

Several aspects of this contract are important.

First, the product is explicitly tied to the **Claim** entity through the ontology relationship `hasAssessment`. This stabilizes the semantic meaning of the assessment across systems. Regardless of how the signal is stored or delivered, it always represents an analytical evaluation of a claim.

Second, the contract identifies the **family of models** responsible for producing the signal rather than a specific model version. Analytical models evolve frequently as new data becomes available or detection strategies improve. If the contract referenced a specific model version, every retraining event would require a new product version even when the structure and meaning of the product had not changed. By referencing the model family instead, the architecture allows models to improve while the product definition remains stable.

Third, the contract distinguishes between the **fraud score itself and the policy used to interpret that score**. The score represents a probability estimate produced by the model. The classification policy defines how that score is interpreted as high, medium, or low risk. These thresholds often change independently of the model as risk tolerance, regulatory expectations, or operational capacity evolve. Referencing a policy family in the contract allows interpretation rules to evolve without silently altering the meaning of the underlying signal.

When an assessment is produced, the analytical context is recorded alongside the result.

For example:

```
FraudRiskAssessmentEvent:
  assessmentId: A98321
  claimId: C44820
  fraudScore: 0.71
  riskClassification: Medium
  assessmentTimestamp: 2026-03-01T14:32:11Z
  modelArtifact:
    name: FraudDetectionModel
    version: 3.3
  classificationPolicy:
    name: FraudClassificationPolicy
    version: 2Auto (YAML)
```

This event-level metadata preserves the analytical context of the signal. If a model upgrade produces a different fraud score tomorrow, the reason is visible. Consumers can trace which model version and classification policy produced each assessment.

Importantly, new assessments do not overwrite earlier ones. A recalculation or model upgrade produces a new FraudRiskAssessment observation linked to the same claim. Historical assessments remain intact. This immutability ensures that analytical decisions can always be reconstructed.

Versioning therefore occurs at several layers of the architecture. Each layer evolves independently while preserving the semantic stability of the product. The **ontology** stabilizes the meaning of the domain concepts. The **product contract version** governs the structure and guarantees of the data product. **Model artifacts** evolve independently as analytical implementations improve. **Classification policies** govern how scores are interpreted. Individual assessments record the exact analytical context under which they were produced.

Together these mechanisms prevent interpretation drift. Consumers do not simply receive a number called `fraudScore`. They receive a product whose meaning is anchored in the ontology and whose analytical lineage is preserved both in the contract and in the events the product produces.

The ontology stabilizes the concept of a fraud assessment. The product contract defines how that concept is exposed and governed. Analytical models and interpretation policies may evolve, but the meaning of the product remains clear.

---

### A Contract Must Be Enforceable

Defining ontology and product contracts is necessary, but it is not sufficient. If the architecture has no way to validate relationships, detect violations, or prevent incompatible changes, the contract quickly degrades into documentation. A canonical data product only becomes real when its semantic definitions, structural rules, and operational guarantees can be enforced automatically. This enforcement does not occur through policy documents or review boards. It emerges when ontology definitions and product contracts exist as machine-readable artifacts that participate directly in the development lifecycle of the platform.

In a mature platform these artifacts are stored in version control alongside the code that produces and consumes the product. When a team proposes a change to an ontology definition or to a product contract, automated checks validate that the change remains consistent with the domain model and compatible with previously published versions. Structural compatibility rules prevent breaking schema changes from being introduced without version updates, while relationship validation ensures that contracts reference entities and relationships that exist in the ontology. Once validated, contracts can be registered in a product registry or catalog where cross-product dependencies and lineage relationships are verified. At runtime the platform continues to monitor whether the guarantees declared in the contract are actually being met, tracking freshness targets, data quality expectations, and the integrity of the lineage relationships that connect products together.

It is important to recognize that this represents a **target steady-state operating model rather than a prerequisite for beginning the journey**. Most organizations reach this level of automation gradually. Early implementations often begin with simple validation of product contracts in CI pipelines, ensuring that schema changes are compatible and that relationships remain aligned with the ontology. Over time, as the number of products grows, organizations typically introduce registries that track product versions and dependencies across the platform. Observability and monitoring capabilities often emerge later, once the system has matured enough that operational guarantees must be measured continuously rather than assumed. The critical design decision is not to build all of these mechanisms immediately, but to ensure that ontology definitions and product contracts are represented as structured artifacts that the platform can reason about as it evolves.

![](https://cdn-images-1.medium.com/max/800/1*i4RdYk2QBslr-9W_HBv_XA.png)

Figure 4 illustrates the steady-state lifecycle of a data product contract within the platform.

Ontology definitions establish the domain vocabulary. Product contracts bind those semantic concepts to operational guarantees. CI validation ensures that changes remain compatible with the ontology and previously published versions. The product registry becomes the authoritative reference for published contracts and their dependencies. Finally, runtime observability verifies that the guarantees declared in the contract continue to hold as the product operates in production.

---

### Detecting Drift

Even with strong contracts and ontologies, systems evolve. Models improve, new data sources appear, and downstream systems introduce additional representations of the product. Over time these changes can cause the architecture to drift away from the assumptions captured in the contracts. Some forms of drift affect meaning directly, while others alter the analytical behavior of the system or the way products are exposed to consumers.

One form is **semantic drift**, which occurs when products begin to diverge from the ontology that defines their meaning. This often appears when teams extend a product with new attributes or reinterpret an existing signal without aligning the change with the domain model. A second form is **analytical drift**, which occurs when the statistical behavior of derived signals changes as models are retrained or new indicators influence the scoring process. These shifts do not necessarily violate the product contract, but they can alter how downstream systems interpret the signal. A third form is **projection drift**, which occurs when the representations of a product exposed through APIs, streams, or relational schemas gradually diverge from the canonical product definition.

Detecting these conditions requires continuous visibility into the behavior of the system. Lineage systems can verify that products continue to conform to the ontology relationships declared in their contracts. Observability platforms can monitor changes in score distributions or other analytical signals that may indicate model behavior has shifted. Validation mechanisms can ensure that projections remain faithful to the canonical product definition even as interfaces evolve. Drift detection does not prevent change, but it ensures that change remains visible and controlled so that the semantic foundations of the architecture are not silently eroded.

The operational challenges involved in implementing these mechanisms should not be underestimated. Establishing registries, validation pipelines, and monitoring systems often introduces both technical and organizational friction. These challenges will be examined later in the series. In **Part 5** we will explore the practical realities of evolving toward this steady-state architecture and discuss how teams can introduce these capabilities incrementally while continuing to deliver value.

### Separating Product and Projection

Once ontology and product contracts are established, an important architectural distinction emerges between the data product itself and the interfaces through which it is delivered. The product contract defines what the product represents and the guarantees it provides. Projection layers define how that product is exposed to different consumers.

A FraudRiskAssessment product, for example, may appear through several projections. Operational services may retrieve assessments through an API. Detection engines may subscribe to them through an event stream. Analysts may query them through relational tables. Investigation tools may explore them through graph relationships. Each of these interfaces presents the same logical product but through a representation optimized for a particular use case.

These projections have their own operational characteristics. Latency, request performance, and delivery semantics belong to the projection layer rather than to the canonical product itself. Maintaining this separation allows the product to remain semantically stable while the mechanisms used to access it evolve as the platform grows.

A single data product must therefore serve operational systems, analytical environments, and AI applications simultaneously without redefining its meaning. The ontology anchors the domain concepts, the product contract defines how those concepts are governed, and projection layers deliver the product through interfaces appropriate for different consumers.

In the next part of this series we will examine how canonical data products are projected across these environments. We will explore how a single product contract can generate consistent representations across APIs, streams, relational schemas, and knowledge graphs while preserving the semantic guarantees established by the ontology. This projection layer is where the architecture becomes operational and where many of the enforcement mechanisms introduced in this part begin to take effect.

Title

Subtitle