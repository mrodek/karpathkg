---
title: "Designing Enterprise Generative AI Platforms: An Architectural Perspective"
source: "https://medium.com/@martin_rodek/designing-enterprise-generative-ai-platforms-an-architectural-perspective-859e713bba13"
author:
  - "[[Martin Rodek]]"
published: 2026-02-10
created: 2026-04-11
description: "A practical look at enterprise AI architecture for agentic systems, focusing on data layers, governance, and why fragmented tooling makes production AI hard to scale"
tags:
  - "clippings"
---
![](https://miro.medium.com/v2/resize:fit:1400/format:webp/1*vhHKS6U-sqAZMtglyiBQrg.png)

Generative AI Reference Architecture circa 2026: Rodek (featuring OpenAI)

Generative AI rarely stays confined to the feature it was originally built to enhance. What begins as a pilot, a productivity tool, or a narrowly scoped assistant often becomes embedded in real business processes. Once that happens, it starts to surface the deeper structure of the organization — data contracts, risk tolerances, operational dependencies, and governance boundaries. At that point, whether you intended it or not, the system has become infrastructure.

For architects and engineering leaders, this is the inflection point where familiar assumptions break down. Decisions that once felt local — prompts, models, guardrails — begin to carry systemic consequences. Accountability becomes harder to trace. Costs diffuse across teams. Small changes can alter behavior in ways that are difficult to observe after the fact.

Much of the current enterprise AI conversation is framed through vendor positioning. Platforms promise unified control planes, managed guardrails, observability, cost transparency, and turnkey orchestration. Those capabilities matter. But the primary architectural risk is not selecting the “right” vendor. It is misunderstanding where vendor responsibility ends and organizational responsibility begins. Tools can accelerate implementation, but they cannot compensate for unclear ownership, poorly defined decision rights, or an undefined operating model.

As generative AI moves from experimentation to operational reliance, these tensions shift from theoretical to immediate. Compliance questions harden. Usage scales faster than governance structures. What often appears to be a tooling problem is, at its core, an architectural one, about system boundaries, authority, and how business processes absorb AI-driven variability.

This post synthesizes research and system design work across enterprise environments where generative AI intersects with real operational workflows. Vendor capabilities are discussed where relevant, but evaluated within a broader architectural frame. The goal is not to critique specific platforms, but to describe how enterprise generative AI systems must be structured once they are expected to operate reliably at scale, across domains, under regulatory scrutiny, and within the economic and political constraints of real organizations.

## The architectural principles that actually matter

Before getting into layers, it’s worth being explicit about the principles that shape the architecture. These are not theoretical ideals; they’re boundaries that tend to appear whether you plan for them or not.

**Separation of concerns:** Build-time operations, testing, validation, promotion, behave very differently from runtime execution. CI/CD pipelines should finish. Agent workflows often shouldn’t. Treating them as the same thing leads to brittle systems and confusing failure modes.

**Data independence:** Data infrastructure (vectors, graphs, features) evolves continuously. Models should not. Mixing those lifecycles makes it difficult to reason about system behavior when something changes.

**Agent-first design:** Agent workloads are not just chat endpoints. They are stateful, long-running, bursty, and often short-lived. Infrastructure has to assume isolation, fast provisioning, and aggressive lifecycle automation as defaults.

**Governance by design:** Security, compliance, and auditability are not layers you bolt on later. They have to be enforced consistently across the system, or they don’t really exist.

**Swappable components:** The AI ecosystem changes too quickly to hard-code architectural assumptions into tooling choices. The platform should allow components to be replaced without forcing a redesign.

With those principles in mind, the reference architecture becomes easier to reason about.

## Eight-Layer Reference Architecture

The architecture comprises eight interconnected layers:

## Layer 1: Developer Control Plane

### Purpose and Responsibilities

The Developer Control Plane serves as the unified entry point for all platform users. It provides IDEs, notebook workspaces, AI assistants, and a unified portal for self-service access to all platform capabilities. This layer abstracts underlying complexity, enabling users to focus on building AI applications rather than managing infrastructure.

### Core Capabilities

**Self-Service Resource Provisioning:** Users provision compute, environments, and services without tickets. This capability invokes the Compute Layer (Layer 7) and validates against Governance (Layer 8).

[Domino Data Lab](https://domino.ai/) primarily functions as a Developer Control Plane, providing self-service workspaces, reproducible environments, and governed access to compute for data scientists and ML engineers. In that sense, it occupies a similar layer to environments like AWS SageMaker Studio or Databricks Workspace, but with a different center of gravity. Where Studio and Databricks tend to expose underlying cloud or data-platform primitives more directly, Domino places stronger emphasis on standardization, reproducibility, and auditability as defaults rather than conventions. While it integrates deeply with underlying compute infrastructure and supports governance through lineage and traceability, it does not act as an AI gateway or runtime orchestration layer. Instead, it sits upstream of model serving and agent execution, shaping how models are developed and validated, rather than how they are invoked in production.

**Prompt Playground:** Interactive environments for prompt engineering and experimentation. Tools like Agenta & Humanloop provides playgrounds to compare prompts against test cases, experiment with 50+ models, and version configurations. While platforms such as LangSmith are primarily used for observability, they are often surfaced here to support prompt iteration and debugging during development. Connects to AI Gateway (Layer 2) for model access.

**Application Templates:** Pre-built scaffolds encoding best practices for RAG, chatbots, and other patterns. Templates integrate connections to all relevant layers, accelerating development.

These capabilities also reflect a broader reality in the current AI tooling ecosystem: the developer experience remains fragmented. Model development, prompt experimentation, runtime execution, and governance are typically handled by different tools, each optimized for a specific phase of the lifecycle. Platforms such as Domino Data Lab, SageMaker Studio, Databricks Workspace, and prompt-focused tools address important pieces of the workflow, but no single environment spans build-time development, prompt iteration, production execution, and auditability end to end. As a result, teams assemble workflows across multiple surfaces, making architectural clarity more important than tool consolidation.

## Technology Options

**Enterprise ML Workbenches / Data Science Platforms:** Domino Data Lab, SageMaker Studio, Databricks Workspace

**Developer Portals:** Backstage, Port.io

**Notebooks:** JupyterHub, Databricks, Colab Enterprise

**Prompt Management:** Agenta, Langsmith, Humanloop

## Layer 2: AI Gateway

### Purpose and Responsibilities

The AI Gateway is specialized middleware that facilitates integration, deployment, and management of AI services. Unlike traditional API gateways, it understands LLM-specific challenges: token-based pricing, context windows, and non-deterministic outputs. It serves as the central control point through which all AI interactions flow (aspirational goal but critical for long term proper control and governance).

### Core Capabilities

**Multi-Model Access:** Unified API abstracting provider differences. LiteLLM while not a full gateway, provides a model proxy / abstraction layer with access to 100+ LLMs through a consistent interface, enabling applications to switch models without code changes.

**Intelligent Load Balancing:** Round-robin, weighted, priority-based, and session-aware strategies with automatic failover when providers experience degradation.

**Token-Based Rate Limiting:** Manage limits per consumer based on token usage rather than request counts, enabling chargeback models.

**Semantic Caching:** Identifies semantically similar prompts and returns cached responses, reducing costs for repetitive low variance prompts. Connects to Data Layer (Layer 5) for embeddings and vector search.

**Guardrails Enforcement:** Runtime enforcement of content safety policies. Inspects inputs for prompt injection and outputs for hallucinations, PII, and policy violations. They also provide tool access policies and constraints and schema validation

### Model Context Protocol (MCP) Integration

MCP, introduced by Anthropic and now hosted by the Linux Foundation, provides standardized AI-tool connectivity. The gateway serves as an MCP client, discovering and invoking enterprise tools. Kong’s AI Gateway can automatically generate MCP servers from managed APIs. MCP servers are deployed through CI/CD (Layer 3) and invoked at runtime by Layer 4.

## Technology Options

**Cloud:** Azure OpenAI w/ API Management, AWS API Gateway with Bedrock, Vertex AI Endpoints w/ Apigee

**Specialized:** Kong AI Gateway, Portkey, TrueFoundry

**Open Source:** LiteLLM, Traefik AI Gateway

## Layer 3: CI/CD & Artifact Management

### Purpose and Responsibilities

This layer handles build-time automation for AI applications, triggered by code commits, pull requests, or releases. It is fundamentally distinct from runtime orchestration (Layer 4). CI/CD pipelines complete in minutes, producing deployed artifacts, while runtime orchestration executes in response to requests.

### Core Capabilities

**Model and Prompt Testing:** Specialized testing beyond traditional unit tests: model performance on held-out datasets, prompt behavior validation, regression checking, and guardrail verification.

**Artifact Versioning:** Version control for models, prompts, configurations, containers, and MCP server definitions. MLflow tracks lineage, experiments, prompt versioning, metrics, and artifacts.

**Environment Promotion:** Movement through dev/staging/production with gates ensuring quality and compliance.

**MCP Server Deployment:** MCP servers packaged as containers, tested for correct behavior, and promoted through environments like any application component.

## Technology Options

**CI/CD:** GitHub Actions, GitLab CI, AWS CodePipeline / CodeBuild, Azure ML pipelines, GCP Cloud Build + Vertex Pipelines

**ML Tracking:** MLflow, Weights & Biases, Neptune

**GitOps:** ArgoCD, Flux for deployment state

## Layer 4: AI Runtime Orchestration

### Purpose and Responsibilities

This layer handles execution of AI workflows at runtime in response to user requests, events, or API calls. Frameworks like LangGraph, CrewAI, AutoGen, and Semantic Kernel operate here, defining how agents coordinate, sequence actions, and manage state. Workflows may run for seconds (simple queries) to hours (complex research).

### Core Capabilities

**Agent Workflow Execution:** Agent frameworks define how tasks are sequenced, how decisions are made between steps, and how work is delegated across multiple agents. [LangGraph](https://www.langchain.com/langgraph) uses directed graphs where nodes represent actions and edges represent transitions. CrewAI organizes agents into crews with defined roles and task delegation. These frameworks are responsible for coordinating agent(s) execution, toward shared objectives.

**RAG Pipeline Execution:** While RAG infrastructure lives in the Data Layer (Layer 5), runtime execution happens here: receiving queries, generating embeddings, searching vectors, re-ranking, augmenting prompts, calling LLMs, and post-processing. Libraries such as LlamaIndex and Haystack are often used to assemble these execution paths, while LangChain commonly serves as connective tissue between components rather than a durable orchestration engine on its own.

**State Management:** Long-running workflows require persistent state. LangGraph provides checkpointing for pause/resume. State connects to Data Layer (Layer 5) for persistence. Frameworks like LangGraph support checkpointing natively, while durable execution engines persist state to external stores provided by the Data Layer to ensure resilience across process restarts.

**Human-in-the-Loop:** Approval workflows for high-stakes actions, pausing execution for human review. Patterns defined by Governance (Layer 8) but executed here.

**Tool Invocation:** Agents do not call tools directly; they request tool usage through the AI Gateway, which enforces access policies and mediates execution. The orchestration layer incorporates tool responses into the ongoing workflow, allowing agents to reason over results while keeping side effects controlled and observable.

## Technology Options

**Agent Frameworks:** LangGraph, CrewAI, AutoGen, AWS Bedrock Agent Core, Agency Swarm (emerging)

**RAG Frameworks:** LlamaIndex, Haystack, LangChain

**Workflow Engines:** Temporal, Inngest for durable execution, cloud-native equivalents (e.g., serverless workflows, Kubernetes-native controllers)

## Layer 5: Data Layer

### Purpose and Responsibilities

The Data Layer serves as the enterprise’s AI memory, managing the knowledge infrastructure that powers AI applications. As ZBrain architecture demonstrates, modern agent platforms treat the knowledge graph and vector database as integral layers of the data and reasoning stack.

A defining characteristic of this layer is that agents, not humans, are the primary consumers. This shifts architectural priorities. Systems must support isolation by default (per-tenant or per-agent boundaries), online change during business hours (schemas and indexes evolving within SLOs), intelligent data placement (hot data near low-latency compute, cold data in durable storage), and aggressive lifecycle automation so memory can be created and retired quickly. These requirements differ substantially from traditional analytics or reporting platforms.(See my previous post on A [gentic Data Architectures](https://medium.com/@martin_rodek/designing-the-data-architecture-for-agentic-ai-systems-6de56787da8b))

### Core Capabilities

**Vector Databases and Semantic Search:** Vector databases store embeddings that represent meaning rather than exact values, enabling similarity search over unstructured content. Architecturally, these systems typically separate embedding storage from query execution, allowing storage capacity to scale independently from query throughput. This decoupling is critical as enterprises accumulate large volumes of embedded content while maintaining predictable query performance.

Vector infrastructure supports multiple upstream consumers. It feeds semantic caching at the AI Gateway and powers retrieval during RAG execution in the runtime orchestration layer. Some low-latency systems, such as Amazon ElastiCache or Amazon MemoryDB, are often used for ephemeral or short-term memory patterns, where immediacy matters more than durability. These systems complement, rather than replace, durable vector stores.

**Knowledge Graphs:** Knowledge graphs provide a complementary form of memory. While vectors excel at semantic recall, graphs encode structure, relationships, and constraints that are difficult to infer from embeddings alone. Modern graph systems increasingly support hybrid access patterns that combine graph traversal, keyword search, and vector similarity. This allows agents to reason over both meaning and structure. Architectures such as those described by Neo4j’s Graphiti illustrate how graphs can be updated incrementally, track temporal validity, and coexist with vector-based representations. In practice, knowledge graphs are often scoped, shared within a domain or use case rather than globally to balance reuse with isolation.

**Agent Memory Systems:** [AWS Database Blog](https://aws.amazon.com/blogs/database/build-persistent-memory-for-agentic-ai-applications-with-mem0-open-source-amazon-elasticache-for-valkey-and-amazon-neptune-analytics/) describes how agentic memory handles persistence, encoding, storage, retrieval, and summarization of knowledge gained through interactions. This includes short-term memory, such as conversational context within a session, and long-term memory, such as preferences, prior decisions, or historical outcomes. These systems are typically composed from multiple underlying stores, vector databases for semantic recall, key-value stores for fast lookups, and graphs for relational context. Tools like Mem0 and Zep provide higher-level abstractions over these patterns, but many enterprises assemble similar capabilities using native cloud services.

**Feature Stores:** Feature stores are the key data layer in MLOps, serving as a central hub for feature data and metadata. They store historical features in offline stores for training, recent features in online stores for low-latency inference, and embeddings in vector databases. This ensures training-serving consistency.

**Source-of-truth knowledge:** Source-of-truth knowledge refers to the material an organization already relies on: policies, procedures, runbooks, tickets, internal documentation, reference tables, and product definitions. Some of this information is structured, much of it is not, and while it generally changes slowly, it still requires active freshness management. This data is what grounds AI responses, enables retrieval-augmented generation, and, most importantly, establishes trust: when someone asks where an answer came from, this is the layer they are implicitly referencing. From an architectural standpoint, this layer is durability-first, with priorities such as correctness, versioning, lineage, and access control taking precedence over latency. As a result, it typically resides in object storage, document management systems, data lakes, or data warehouses, with relational databases used primarily to manage metadata, ownership, and governance.

**RAG Infrastructure:** RAG infrastructure includes document ingestion pipelines, chunking strategies, embedding generation, indexing, and hybrid retrieval. Treating RAG as a feature rather than a platform capability is a common failure mode. At scale, ingestion quality, retrieval tuning, and validation become ongoing operational concerns. Runtime orchestration executes against this infrastructure, but the responsibility for maintaining and evolving it lives here.

## Technology Options

**Vector Databases:** Pinecone, Milvus, Qdrant, Weaviate, Chroma, MemoryDB

**Knowledge Graphs:** Neo4j, Amazon Neptune, FalkorDB

**Agent Memory:** Mem0, Zep/Graphiti, Dynamo, MemoryDB

**Feature Stores:** Feast, Tecton, Hopsworks, AWS Sagemaker Feature Store

## Layer 6: Model Management

### Purpose and Responsibilities

The Model Management layer governs the lifecycle of AI models from initial registration through evaluation, deployment, and eventual retirement. It is intentionally distinct from the Data Layer, which manages knowledge and memory infrastructure. While data may change continuously through ingestion and interaction, models are expected to change deliberately, under controlled conditions, and with clear traceability.

This layer exists to make model behavior intentional. Its primary responsibility is not experimentation speed, but controlled promotion, reproducibility, and operational safety as models move into shared use.

### Core Capabilities

**Model Registry:** Registries provide a canonical catalog of model versions, associated metadata, evaluation results, and deployment status. They distinguish between experimental artifacts and models that are approved for production use. Platforms such as MLflow and Google Vertex AI Model Registry track lineage, parameters, metrics, and artifacts across the lifecycle, and integrate with CI/CD pipelines to enforce promotion gates. While tools like MLflow surface in developer environments and pipelines, their role in this layer is specifically to serve as the system of record for approved model versions and promotion state. In mature environments, registries also support rollback and deprecation workflows so models can be safely retired or reverted when issues arise.

**Fine-Tuning Infrastructure:** Enterprises increasingly fine-tune foundation models for domain-specific tasks, though it is used more selectively than often implied. When enterprises fine-tune foundation models, it is typically for narrow, high-value tasks and done infrequently. Techniques such as LoRA and QLoRA reduce training cost and memory requirements, making adaptation more practical without retraining full models. Fine-tuning jobs execute on shared compute infrastructure but are governed here to ensure training data, configurations, and resulting artifacts are fully traceable.Fine-tuning jobs execute on the Compute Layer (Layer 7).

**Model Evaluation:** This includes systematic comparison of candidate models against benchmark datasets, stress tests for edge cases, and regression analysis against previously approved versions. Tools such as Braintrust are often used to automate evaluations and incorporate human review where automated metrics fall short. Evaluation outputs feed directly into CI/CD decisions, but are scoped to model behavior rather than end-to-end application performance. Evaluation results inform promotion decisions in CI/CD (Layer 3).

**Inference Serving:** Model serving infrastructure exposes approved models as production-grade endpoints with defined latency, throughput, and cost characteristics. Managed platforms such as Amazon SageMaker provide endpoint management, autoscaling, and multi-model hosting, while specialized serving engines like vLLM and NVIDIA Triton optimize low-latency inference on GPUs. Requests to these endpoints are routed through the Layer 2 AI Gateway, which applies access controls, routing logic, and observability.

**Model Registry:** MLflow, Vertex AI Model Registry, SageMaker Model Registry

**Serving:** vLLM, TensorRT-LLM, NVIDIA Triton Inference Server

**Fine-Tuning:** Hugging Face, Axolotl, Modal

## Layer 7: Compute & Resource

### Purpose and Responsibilities

The Compute Layer provides foundational infrastructure for all AI workloads. It serves all upper layers: Developer Control Plane provisions environments, AI Gateway runs inference, CI/CD executes training, Runtime Orchestration runs workflows, Data Layer processes embeddings, and Model Management serves models.

### Core Capabilities

**GPU Orchestration:** AI workloads are bursty, heterogeneous, and often poorly aligned with static allocation models. Platforms such as **NVIDIA Run:ai** extend Kubernetes with GPU-aware scheduling, enabling fractional GPU allocation, priority queues, quota enforcement, and preemption. These systems allow training, inference, and experimentation workloads to share clusters without leaving expensive accelerators idle.

**Kubernetes-Native Infrastructure:** Kubernetes has become the dominant control plane for production inference and agent execution, while operators such as the NVIDIA GPU Operator automate driver installation, CUDA configuration, and device plugin management. Providers like **CoreWeave** offer specialized GPU infrastructure with tight Kubernetes integration, automated provisioning, and high-bandwidth networking, effectively acting as GPU-focused hyperscalers rather than generic infrastructure vendors.

**Distributed Training:** When required, the layer must support multi-GPU and multi-node training with high-speed interconnects such as InfiniBand and GPUDirect RDMA to minimize communication overhead. These capabilities enable large-scale fine-tuning and training jobs to complete efficiently, even if they represent a minority of total workloads.

**Inference Scaling:** Inference workloads place different demands on infrastructure than training jobs: they are latency-sensitive, concurrency-heavy, and often require isolation from long-running training tasks. Autoscaling mechanisms expand capacity during peak demand and contract it during quieter periods, while scheduling policies ensure inference workloads are not starved by background jobs.

## Technology Options

**GPU Cloud:** CoreWeave, Hyperstack, Lambda Labs

**Hyperscalers:** AWS EC2 P4/P5, Azure ND-series, GCP A3

**Orchestration:** NVIDIA Run:ai, Kubernetes GPU Operator, Slurm

## Layer 8: Governance & Observability

### Purpose and Responsibilities

The Governance and Observability layer spans all other layers in the architecture. It does not execute workloads or store knowledge; instead, it provides the visibility, policy definition, and accountability mechanisms that make the rest of the platform operable at scale. This layer defines the rules of the system and ensures there is evidence that those rules are being followed.

Governance is enforced, not centralized. The Developer Control Plane validates access and entitlements, the AI Gateway applies runtime guardrails, CI/CD validates compliance before promotion, Runtime Orchestration logs actions and decisions, the Data Layer tracks lineage and access, Model Management monitors behavior over time, and the Compute layer reports utilization and cost. This layer ties those signals together into a coherent control plane.

### Core Capabilities

**LLMOps:** Traditional application monitoring is insufficient for probabilistic systems whose behavior depends on prompts, retrieved context, and model state. LLMOps tooling captures fine-grained traces of AI execution, recording inputs, outputs, token usage, latency, errors, and associated metadata for each model invocation. In complex agent workflows, this produces distributed traces that span many model calls, tools, and decision points, making it possible to understand how outcomes were produced rather than just that they occurred.

**Security Configuration:** Governance policies specify what models may be used for which workloads, what data can be accessed, what tools an agent is allowed to invoke, and what actions require human approval. These policies are enforced at runtime — most visibly at the Layer 2 AI Gateway — but they are authored and audited here. Content safety is one aspect, but enterprise governance also includes access boundaries, action constraints, and environment-specific rules.

**Cost Management:** AI costs are multidimensional, spanning token usage, GPU and CPU consumption, storage, and network egress. This layer aggregates usage data across the platform and attributes it to teams, applications, or business units. Without this capability, cost discussions quickly become anecdotal rather than evidence-based, and optimization efforts tend to stall.

**Audit Trails:** Immutable logs record model registrations and deployments, agent actions, policy changes, and data lineage events. These records support regulatory audits, internal reviews, and post-incident investigations. Importantly, auditability is retrospective: the system must be able to explain what happened after the fact, not just enforce rules in the moment.

## Technology Options

**LLMOps:** Langfuse, Langsmith, Arize, Braintrust

**Governance:** Fiddler, Lasso Security, Bedrock Guardrails

**Observability:** Datadog, Prometheus/Grafana

## Cross-Cutting Capabilities (Summary)

Some capabilities in an enterprise AI platform do not belong to any single layer. They emerge from coordinated behavior across the system. When responsibilities are clearly separated, the platform remains understandable. When they are collapsed or blurred, failures become difficult to trace and harder to explain.

**Retrieval-augmented generation** is a clear example. It spans build-time ingestion and indexing, runtime retrieval and augmentation, durable storage of embeddings and metadata, and ongoing monitoring of retrieval quality and access. No single layer owns RAG end to end. It works only when each layer plays a specific role and the handoffs between them are explicit.

**Agentic workflows** follow the same pattern. Gateways control access to models and tools, CI/CD deploys agent logic and interfaces, runtime orchestration executes workflows and manages state, data systems provide memory, and governance systems observe and audit behavior. As agents become more autonomous and multi-step, preserving these boundaries becomes essential to maintaining control and explainability.

**Continuous training and model evolution** close the loop. Governance detects drift, CI/CD triggers retraining, data platforms supply curated features, model management evaluates and registers new versions, and shared compute executes training jobs. “Continuous” here implies controlled iteration, not constant change.

In practice, these cross-layer behaviors are supported by a collection of different tools, each optimized for a specific phase of the lifecycle: development workbenches, experiment tracking systems, prompt tooling, runtime gateways, registries, and observability platforms. The resulting developer experience is fragmented across multiple surfaces. That fragmentation is largely the product of organic evolution rather than deliberate design. Most vendors began by solving a narrow, high-value problem and, as adoption grew, expanded into adjacent layers of the architecture. Over time, this incremental expansion produced overlapping capabilities across tools, less a coordinated system than a series of successful responses to real production needs.

The core takeaway is that the most important behaviors in an enterprise AI platform are cross-layer behaviors. The role of architecture is not to collapse these capabilities into a single system or interface, but to make their interactions explicit and manageable. At this point, the architecture should feel less like a blueprint and more like a way of thinking. Most organizations already operate fragments of these layers today; the difference is intentionality. When responsibilities are clear and lifecycles are respected, AI systems remain understandable as they scale. When they are not, complexity accumulates quietly until it becomes the system’s defining characteristic.

***I also share lighter, more time-sensitive research notes in my newsletter,*** [***The Research Gap — Field Notes***](https://www.linkedin.com/build-relation/newsletter-follow?entityUrn=7430246292540272641)***. Subscribe on*** [***LinkedIn***](https://www.linkedin.com/build-relation/newsletter-follow?entityUrn=7430246292540272641)