---
title: "Editing Canonical AI-Ready Data Products Part 3 — One Product, Four Projections"
source: "https://medium.com/p/de96ae35b390/edit"
author:
  - "[[Martin Rodek]]"
published: 2026-03-10
created: 2026-04-12
description: "You are currently editing Canonical AI-Ready Data Products Part 3 — One Product, Four Projections."
tags:
  - "clippings"
---
### Canonical AI-Ready Data Products Part 3 — One Product, Four Projections

![](https://cdn-images-1.medium.com/max/800/1*7f_GW-cSk2VX3FQLzPLZuw.png)

Type caption for image (optional)

In the earlier parts of this series we established two ideas that reshape how enterprise data architectures should be designed. A data product is not defined by the storage system that contains it or the interface through which it is accessed. Instead it exists as a governed semantic contract anchored in domain concepts. That contract defines the entity the product represents, the attributes that describe it, the relationships it participates in, and the guarantees attached to it. When those elements are managed explicitly, the product becomes a stable building block that can be reused across operational systems, analytical environments, and AI applications.

Part 2 introduced ontology as the mechanism that stabilizes the meaning of those products. A schema describes how data is stored, but an ontology describes what the data represents within the business domain. When product contracts reference ontology concepts, systems can evolve independently while still referring to the same underlying entities and relationships. The architecture gains a semantic anchor that persists even as infrastructure technologies change.

Once these foundations exist, a practical architectural question emerges. A single data product must serve many different types of consumers simultaneously. Operational services retrieve information through APIs. Event-driven systems react to streams of updates. Analysts explore data through relational queries. Investigation tools and reasoning engines navigate graph structures that reflect relationships between entities. Each environment expects a representation tailored to its own workload, yet all of them must interact with the same logical product.

Without discipline these representations gradually diverge. An API payload evolves in one direction while an analytical schema evolves in another. Event streams introduce additional attributes that never appear elsewhere. Graph relationships begin to reflect assumptions that are not captured in any contract. Over time the organization accumulates several slightly different interpretations of what was originally intended to be a single data product.

The projection layer exists to prevent that drift. Instead of allowing each interface to define its own structure, the architecture treats APIs, streams, relational schemas, and graph models as projections generated from a canonical product definition. The product contract remains the authoritative description of the entity, while projection mechanisms translate that definition into forms suited to different environments.

The product defines meaning. The projections deliver it.

---

### Canonical Does Not Mean Single Source — Product Assembly

In some domains a data product originates cleanly from a single operational system. When the boundaries of that system align with the product contract, the canonical representation of the product can be produced directly from that source. Many foundational products are created this way. A system that is already authoritative for a domain entity may publish the canonical product without additional reconciliation.

Large organizations rarely operate in such a simple environment for long. Over time operational responsibilities become distributed across several platforms. Mergers introduce parallel systems that manage similar processes. Regulatory requirements force certain jurisdictions to operate independent systems for claims handling or customer management. Specialized platforms appear to support activities such as payment processing, investigations, or partner integrations. Each system becomes authoritative for the processes it manages, yet none of them represents the complete domain entity on its own.

A claim illustrates the pattern. One claims platform may manage the lifecycle of claims for a particular line of business while another system processes claims associated with acquired portfolios or specialized insurance products. Additional systems may publish events related to payments, reserve adjustments, or investigation activity. Each stream reflects legitimate operational behavior, but no single system contains the full canonical representation of the claim.

When this fragmentation exists the platform introduces a **product assembly pipeline** responsible for constructing canonical product instances. The pipeline consumes the operational signals that contribute to the entity, reconciles updates that arrive from different systems, and applies the rules defined in the product contract. Attribute ownership rules ensure that each field originates from the correct product authority. Conflicts are resolved deterministically, timestamps are aligned when events arrive out of order, and lineage is recorded so that every canonical instance carries a record of how it was produced.

![](https://cdn-images-1.medium.com/max/800/1*ZZH93GDcNCFku2xQFTYnig.png)

Type caption for image (optional)

This assembly process typically operates as a continuous streaming pipeline rather than as part of an API request. Operational systems emit events describing activity within their own boundaries, and the assembly pipeline listens to those streams to construct the canonical representation of the product.

Handling reconciliation in this pipeline ensures that the work occurs once rather than being repeated independently across the platform. APIs do not reconstruct entities by querying several operational services at request time. Analytical environments do not depend on ad hoc joins across operational datasets. Instead every projection described later in this article operates on the same canonical product instances produced by the assembly process.Before examining the projection mechanisms, it helps to ground the discussion in a concrete product. Earlier in the series we introduced the derived product *FraudRiskAssessment*, which represents the analytical evaluation of a claim produced by a fraud detection model. Its contract defines attributes such as the fraud score, the classification derived from that score, and the timestamp at which the assessment was generated. It also records the model artifact responsible for the evaluation and links the assessment to the claim and fraud indicators defined in the ontology.

Producing this product requires signals from several upstream sources. Historical claims activity contributes behavioral patterns, policy attributes provide contextual coverage information, and external registries supply indicators associated with known fraud behavior. The product assembly pipeline collects those signals, executes the model, and produces a canonical assessment instance that records both the analytical result and the context in which it was generated.

Once that canonical instance exists, the platform can expose it through several projections. Operational services may retrieve the latest assessment synchronously. Event driven systems may react whenever a new assessment appears. Analysts may study patterns across large numbers of assessments, while investigation tools explore relationships between claims, policies, and indicators.

These environments require different technical representations of the same product. Rather than defining those representations independently, the platform derives them directly from the product contract.

---

### Generating Projections from the Product Contract

When product contracts are represented as machine-readable artifacts, projection interfaces can be generated systematically rather than implemented independently by each consuming system. The contract defines the structure and semantics of the product, while projection templates translate that definition into interface-specific representations.

In practice the process resembles a compilation step. The product contract acts as the source artifact. Projection templates interpret that artifact and produce schemas or interface definitions appropriate for each environment. An API projection generates an interface contract for synchronous access. A stream projection generates an event schema suitable for messaging platforms. A relational projection produces a relational schema aligned with analytical workloads. A graph projection generates nodes and relationships consistent with the ontology.

Because all of these projections originate from the same contract, they remain semantically aligned even as the technologies used to implement them evolve. The projections may differ in structure and operational characteristics, but the meaning of the product remains constant.

---

### API Projection

Many operational workflows require synchronous access to data products. A claims processing system may need to retrieve the current state of a claim before approving a payment, updating reserves, or routing the case for investigation. In these situations the system is not reacting to a change event. It is requesting the most recent representation of the product at the moment a decision must be made.

The API projection provides this request-response interface.

Instead of querying multiple operational systems and reconstructing claim state dynamically, the API layer exposes the canonical Claim product that has already been produced by the product assembly pipeline. Consumers interact with a stable representation of the product rather than attempting to piece together claim information from several services whose data may not align perfectly in time.

The most familiar implementation uses a REST interface that returns the attributes defined in the product contract. A consumer retrieves the canonical Claim product using the claim identifier and receives fields such as claim status, incident date, reserve amount, and other attributes owned by the Claim product. Because the interface is derived from the product contract, the structure of the response remains consistent with the canonical definition of the entity.

GraphQL offers another approach that fits naturally with a product-oriented architecture. Rather than returning fixed payloads defined by individual endpoints, GraphQL allows consumers to request the specific portions of the product they require. A claims processing service may request only the operational attributes needed to evaluate a transaction, while an investigation tool may request additional contextual information associated with the claim.

This flexibility becomes particularly valuable when products reference other products through the ontology introduced earlier in the series. A GraphQL interface allows clients to traverse those relationships in a controlled way. A consumer retrieving a Claim product may request related Policy or Party identifiers and follow those references to obtain additional information from the corresponding products. The interface presents a coherent view of the domain while preserving the boundaries between products.

It is important to distinguish this approach from GraphQL gateways that perform runtime federation by stitching together responses from several operational services. In the architecture described here the canonical product has already been assembled by the product pipeline. The API layer exposes that product and its relationships rather than reconstructing the entity dynamically from operational systems.

API projections therefore serve consumers that need to retrieve the current state of a product at a specific point in time. Not every system interacts with data this way. Many systems do not ask for the latest representation of a product. They react when that product changes. When that pattern is required, the platform exposes the same canonical product through an event stream projection.

---

### Event Stream Projection

Some systems do not retrieve product state on demand. They react to changes as those changes occur. Fraud monitoring services may watch for claim status transitions that trigger additional review. Payment controls may subscribe to reserve adjustments. Analytical pipelines may capture claim evolution over time as training data for downstream models.

These scenarios are better served by event-driven delivery.

The event stream projection publishes canonical product events representing changes to the Claim product as those changes occur. Each event reflects the state of the product as understood by the platform at that moment. The event contains the attributes defined in the product contract along with metadata describing event time, versioning, and lineage.

Because these events originate from the product assembly pipeline, they reflect the reconciled representation of the product rather than the fragmented signals emitted by individual operational systems. Downstream consumers therefore subscribe to a stable event interface representing the canonical Claim product instead of attempting to interpret several operational streams independently.

This distinction prevents each consuming system from rebuilding the same reconciliation logic on its own. If downstream services subscribe directly to operational topics such as claim creation, payment activity, and reserve adjustments, each team must decide how to combine those signals into a coherent view of the claim. Differences in ordering assumptions, timing gaps, or conflict resolution inevitably produce multiple interpretations of what should have been a single canonical entity.

Publishing canonical claim events avoids that drift. The reconciliation logic lives once in the product assembly pipeline, and the resulting stream reflects the product contract consistently for every consumer.

Events remain immutable, which preserves the temporal history of the product. When a claim changes state, a new canonical event appears in the stream rather than overwriting the earlier representation. Consumers can reconstruct the lifecycle of the claim by replaying the stream and observing how the canonical state evolved over time.

From the perspective of the architecture the stream projection does not define the product. It propagates canonical product instances after they have been assembled and validated by the product pipeline. Operational streams contribute signals to the product. The canonical event stream represents the product itself.

---

### Relational Projection

Some consumers interact with data products by analyzing large collections of records rather than retrieving individual entities or reacting to events. Analysts may study patterns across thousands of claims to understand loss trends. Actuarial teams may examine historical reserve adjustments. Data scientists may build training datasets that combine claim attributes with related products such as policies or parties.

These workloads are best served by relational query engines.

The relational projection exposes canonical product instances through structures optimized for analytical access. Instead of retrieving individual claims through an API or subscribing to change events, analysts query the product using SQL within a warehouse or lakehouse environment.

For this reason the relational projection is typically represented as a **schema rather than a single table**. The schema may contain tables that represent the canonical attributes of the product, temporal structures that capture how the product evolves over time, and views designed to support common analytical patterns. Regardless of how those structures are organized, their definitions remain derived from the product contract.

Because the relational representation originates from the canonical product definition, analytical workloads operate on the same entity that operational systems and event consumers observe. Analysts do not reconstruct claim state by joining operational datasets from several source systems. Instead they query the canonical product instances that have already been assembled and validated by the product pipeline.

This distinction is subtle but important. When analytical environments depend directly on operational tables, the interpretation of the entity often diverges over time as teams introduce local transformations or derived fields. By generating the relational schema from the product contract, the architecture ensures that analytical representations remain aligned with the canonical definition of the product.

From the perspective of the platform the relational projection does not define the product. It provides a structure that allows large populations of product instances to be explored and analyzed efficiently.

---

### Knowledge Graph Projection

Some questions cannot be answered easily through tabular queries. Fraud investigation, regulatory analysis, and relationship discovery often depend on understanding how entities are connected to one another rather than examining attributes in isolation.

A knowledge graph projection represents data products through the relationships defined in the ontology introduced earlier in this series.

Instead of viewing a claim only as a record with fields, the graph projection expresses it as a node connected to other domain entities. A Claim node may reference the Policy under which the claim was filed, the Party associated with the claimant, or related events such as prior claims or investigations. These relationships are not invented by the graph layer. They originate from the ontology that defines how products relate within the domain.

The graph projection therefore materializes those relationships in a form that can be traversed and explored. Investigators may follow connections between claims, parties, and policies to identify suspicious clusters of activity. Analytical systems may detect patterns that emerge only when relationships are considered collectively rather than individually.

Because the graph representation is derived from the product contracts and ontology, it remains consistent with the other projections described earlier. The same Claim product observed through an API, event stream, or relational schema appears in the graph as a node participating in domain relationships.

From the perspective of the architecture the graph projection does not redefine the product. It exposes the relationships that already exist between products, allowing systems to explore the domain as a network rather than as isolated records.

---

### Contract Evolution and Projection Conformance

Product contracts define the semantic structure of a data product, but the physical projections that expose that product evolve over time. New attributes appear, relationships expand, and analytical requirements change. If every projection had to be updated simultaneously whenever the contract changed, even small modifications would create release coordination problems across the platform.

To avoid this, product contracts are typically versioned and evolve in stages. Projections follow.

![](https://cdn-images-1.medium.com/max/800/1*pY8cx_z5ZS5CIC0CLPReXg.png)

Type caption for image (optional)

When a new attribute or relationship is introduced, the contract is first **declared** in a new version of the product definition. At this stage the attribute becomes part of the canonical model, but it is not yet required to appear in every projection. Physical projections adopt the new definition independently as their implementations evolve.

API interfaces may add the new field first. Event schemas may evolve under backward-compatible rules. Relational schemas may introduce new columns while existing queries continue to function. Graph projections may begin materializing new relationships defined in the ontology.

During this transition period the platform tracks **projection conformance** to the contract. Each projection advertises the contract version it implements, allowing the product registry to expose which projections support which attributes. Consumers can then adopt new fields as they become available without requiring a synchronized deployment across every interface.

Convergence is enforced later in the lifecycle through deprecation. Once projections and consumers have migrated to the newer contract version, older definitions can be retired. The architecture therefore encourages gradual adoption rather than synchronized release cycles.

This staged evolution preserves the role of the product contract as the semantic source of truth while allowing the physical projections to evolve independently.

---

### Discovering Projections

When a product is exposed through several projections, consumers need a reliable way to discover how it can be accessed. In a mature platform discovery begins with the **data product registry** rather than with individual interfaces.

The registry acts as the catalog of canonical products and their contracts. Each product appears as a domain-owned asset with documentation, ownership information, lineage relationships, and links to the projections through which it can be accessed. A consumer searching the registry for FraudRiskAssessment would encounter a single product entry that lists its API endpoint, stream topic, relational schema, and graph dataset.

This organization reinforces the architectural principle that the product is the primary object and projections are delivery mechanisms attached to it. Rather than discovering isolated interfaces scattered across the platform, engineers and analysts discover the product first and then select the projection appropriate for their workload.

Because product contracts exist as structured artifacts, the registry can be updated automatically as new product versions are deployed. Each time a contract changes or a projection is regenerated, the registry reflects the updated interfaces. Discovery therefore becomes part of the product lifecycle rather than a separate documentation process.

---

### The Architectural Implication

Separating canonical products from their projections changes how the platform evolves. Infrastructure technologies will inevitably shift over time. API frameworks come and go. Streaming platforms evolve. Analytical engines are replaced as new processing models emerge.

If data products are defined only through those technologies, each infrastructure change becomes a semantic migration. Moving from one API framework to another suddenly means redefining what the data represents.

A product oriented architecture avoids that coupling. The product contract exists above the delivery mechanisms that expose it. As a result, infrastructure can evolve without redefining the meaning of the data itself.

Operational interfaces might move from REST to GraphQL. Analytical workloads might migrate from a warehouse to a lakehouse platform. Graph technologies might be replaced entirely as new storage models appear.

None of those transitions require redefining the product, because the projections adapt while the contract remains the same. The system becomes stable in a subtle but important way. Meaning no longer lives inside the infrastructure.

The product defines the truth.  
The projections simply deliver it.

But this architectural separation does more than simplify platform design. It creates the conditions required for reliable AI systems. When models, retrieval systems, and reasoning engines operate on stable domain entities rather than fragmented datasets, features become reusable, decisions become explainable, and relationships between entities can be analyzed directly.

In the next part of this series we will examine how canonical data products enable **industrial scale AI systems**, supporting stable feature reuse, graph based reasoning, retrieval augmented systems, and regulatory explainability across the platform.

Title

Subtitle