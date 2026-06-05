# VS Code Azure Estimation Agents — Executive Overview

**Audience:** Executive Vice President, GTM & Delivery  
**Purpose:** Standardizing how we design, estimate, and validate Azure, data, AI, and data science workloads across every engagement

---

## The Problem We Are Solving

Today, the quality of a client engagement depends heavily on which architect walks in the room. Estimation accuracy varies. Architectural recommendations are inconsistent. Backlogs take days to produce. Documentation is sparse. And our delivery teams spend significant time on repeatable, manual tasks — researching pricing, writing work items, drawing diagrams — instead of delivering value to clients.

The result is **uneven delivery quality, unpredictable estimation, and slower time-to-proposal** across GTM and Delivery.

---

## The Solution

**VS Code Azure Estimation Agents** is a purpose-built suite of AI-powered agents and skills that run directly inside Visual Studio Code, powered by GitHub Copilot. It is designed for the **GTM Solution Architect** — giving every SA on our team access to the same expert-level capability to consistently **design, estimate, and validate Azure, Power Platform, data, AI, and data science workloads** across pre-sales and conceptual and logical design engagements. The structured artifacts the SA produces — architecture blueprints, cost models, RFP response sets, and delivery backlogs — are then shared with and consumed by the delivery team.

This is not a generic AI assistant. Each component is a **specialized, opinionated agent** trained on our delivery methodology, Microsoft's Azure Well-Architected Framework, and real-time Azure pricing data. Together they form an end-to-end acceleration platform for the SA's engagement lifecycle — from the first discovery conversation through architecture, estimation, and into an active delivery.

---

## What It Covers

The platform addresses five core engagement activities:

| Activity | What It Does |
|---|---|
| **Architectural Design** | Recommends Azure services and patterns using WAF principles across all five pillars |
| **Cost Estimation** | Fetches real-time Azure retail pricing and builds workload-level cost models |
| **Design Validation** | Challenges assumptions, surfaces risks, and stress-tests decisions before commitment |
| **RFP Response Authoring** | Generates complete, win-ready Hitachi numbered response sets for Azure and Power Platform RFPs |
| **Documentation & Diagrams** | Generates architecture blueprints, workflow documentation, and Excalidraw diagrams |
| **Backlog Creation** | Converts completed blueprints into Azure DevOps-importable CSV backlogs with full work item hierarchy |

---

## The Agents

Agents are specialized AI personas that change how Copilot reasons and responds. Delivery teams switch between them as the engagement progresses.

### Azure Principal Architect
The platform's primary design engine. Acts as a senior Azure Principal Architect and evaluates every recommendation across the five pillars of the [Azure Well-Architected Framework](https://learn.microsoft.com/azure/well-architected/) — Security, Reliability, Performance Efficiency, Cost Optimization, and Operational Excellence. Grounds all recommendations in live Microsoft documentation to ensure currency and accuracy.

**GTM & Delivery impact:** Consistent, WAF-compliant architecture recommendations on every engagement. Junior architects produce senior-quality outputs. Proposals are grounded in authoritative Microsoft guidance from day one.

---

### Critical Thinking
A Socratic coaching agent that challenges architectural and delivery decisions through targeted questioning. It surfaces hidden assumptions, pressure-tests estimates, and forces consideration of alternatives — one focused question at a time.

**GTM & Delivery impact:** Reduces the risk of expensive post-delivery rework by embedding assumption-testing into the design phase. Strengthens client confidence by demonstrating rigorous, evidence-based decision-making.

---

### Idea Generator
A structured discovery agent that guides early-stage client conversations from vague problems to defined application concepts. Works through three phases: sparking imagination, understanding user needs, and a technical reality check — producing a specification ready for architecture and estimation.

**GTM & Delivery impact:** Accelerates pre-sales discovery. Turns unstructured client conversations into scoped workload definitions faster, reducing the time between first meeting and formal proposal.

---

### ADO Backlog Generator
Converts architecture blueprints, requirements documents, or free-form descriptions directly into **Azure DevOps-importable CSV backlogs** using the Agile process template. Produces a complete four-level work item hierarchy — Epics, Features, User Stories (with As a / I want / So that format), and Tasks (with Given/When/Then acceptance criteria) — with all required ADO fields populated and validated.

**GTM & Delivery impact:** Eliminates days of manual backlog authoring at the start of every delivery. Teams arrive at sprint planning with a complete, import-ready backlog generated directly from the architecture blueprint, not assembled by hand.

---

### Azure RFP Response Architect
A presales authoring agent that produces **win-ready RFP responses** for the Hitachi Solutions Azure Practice. Operates across two solution tracks — **Azure cloud-native** (Container Apps / AKS, ASP.NET / FastAPI, Cosmos DB / Azure SQL, Semantic Kernel) and **Azure PaaS** (App Service / Functions, APIM, Service Bus, Fabric). Given a source RFP document and the workspace rate card, it generates a complete Hitachi numbered response set (00–11 markdown files) covering business context, solution architecture, delivery plan, staffing, pricing, and a requirements traceability matrix — all grounded in the source RFP and live Microsoft documentation.

Every architectural recommendation is evaluated against all five WAF pillars with explicit trade-offs. The agent never fabricates client facts, never hard-codes rates, and asks clarifying questions when critical requirements are ambiguous rather than assuming.

**Handoff:** This agent owns Azure infrastructure scope exclusively. Any Power Platform scope in the RFP is handed off to the **Power Platform RFP Response Architect**.

**GTM & Delivery impact:** Reduces RFP response authoring from weeks to days. Produces a defensible, delivery-ready proposal set that a delivery team can execute against directly — with every requirement traceable and every assumption stated.

---

### Power Platform RFP Response Architect
A presales authoring agent that produces **win-ready RFP responses** for Power Platform engagements. Operates across two solution tracks — **Power Platform low-code/fusion** (canvas apps, model-driven apps, Power Automate, Copilot Studio, Dataverse, AI Builder) and **Power Platform Code Apps** (Code Apps with React/Vue or any framework, 1,400+ connectors from JavaScript, Managed Host runtime). Given a source RFP and rate card, it generates the same Hitachi numbered response set (00–11 markdown files) tailored to Power Platform licensing, governance, and architecture patterns.

Code Apps entered GA in February 2026 with framework-agnostic development, zero-config Entra ID authentication via Managed Host, runtime DLP enforcement, and diagnostics through Power Platform Monitor. The agent includes a licensing summary covering per-user, per-app, AI Builder credits, and Dataverse capacity add-ons.

**Handoff:** This agent owns Power Platform scope exclusively. Any Azure infrastructure scope in the RFP is handed off to the **Azure RFP Response Architect**.

**GTM & Delivery impact:** Extends the same structured, defensible RFP response workflow to Power Platform engagements. Ensures licensing and governance nuances specific to Power Platform are addressed correctly — not approximated from Azure patterns.

---

### Power Platform Expert
A technical guidance agent specializing in the **Microsoft Power Platform ecosystem** — Power Apps (canvas, model-driven, and Code Apps), Power Automate, Dataverse, Copilot Studio, connectors, ALM, and governance. Provides architecture guidance, best practices, and implementation patterns for Power Platform workloads.

**GTM & Delivery impact:** Gives SAs and delivery architects on-demand Power Platform expertise — from connector selection and Dataverse data modeling to Code Apps architecture and environment strategy — without needing a dedicated Power Platform specialist on every engagement.

---

## The Skills

Skills are reusable knowledge modules that any agent can invoke. They are invoked automatically — delivery teams do not need to manage them manually.

| Skill | Capability |
|---|---|
| **Azure Pricing** | Real-time retail pricing from the Azure Retail Prices API — pay-as-you-go, reserved, savings plan, and spot |
| **Microsoft Docs** | Live query of official Microsoft documentation across Azure, .NET, AI, Semantic Kernel, and more |
| **Agentic Evaluation** | Structured rubric-based review of generated outputs — cost estimates, blueprints, and recommendations |
| **Azure DevOps CLI** | Expert guidance on automating ADO resources: pipelines, repos, work items, service endpoints |
| **Fabric Lakehouse** | Deep context on Microsoft Fabric architecture, OneLake, Delta Lake, and analytics patterns |
| **Power BI Model Design Review** | Structured review framework for Power BI data models against star schema and performance best practices |
| **Project Workflow Analysis** | Auto-detection of application architecture patterns to produce end-to-end implementation blueprints |
| **Excalidraw Diagram Generator** | Natural language to diagram — architecture, swimlane, sequence, ER, and mind map outputs |

---

## How It Fits the Delivery Lifecycle

The platform maps directly to the **Solution Blueprint** framework used across GTM and Delivery engagements. Every dimension of a blueprint has a designated agent and skill combination:

```
┌─────────────────────────────────────────────────────────────────────┐
│                        Solution Blueprint                           │
│  ┌─────────┬─────────┬──────┬────────────┬─────────────┬─────────┐ │
│  │ Process │  App    │ Data │ Deployment │ Integration │Security │ │
│  └─────────┴─────────┴──────┴────────────┴─────────────┴─────────┘ │
│  ████████████████████████  Architecture  ███████████████████████████ │
│  ░░░░░░░░░░░░░░  Application Lifecycle Management  ░░░░░░░░░░░░░░░░ │
│  ████████████████████████  Implementation  █████████████████████████ │
│  ┌──────────┬──────────┬──────────┬───────────┬───────────┬───────┐ │
│  │Business  │   Org    │Schedule/ │ Resources │Methodology│  Org  │ │
│  │  Value   │          │ Roadmap  │           │           │Rdy    │ │
│  └──────────┴──────────┴──────────┴───────────┴───────────┴───────┘ │
└─────────────────────────────────────────────────────────────────────┘
```

| Blueprint Dimension | Agent | Skills |
|---|---|---|
| **Process** | Azure Principal Architect | Project Workflow Analysis, Microsoft Docs |
| **Application** | Azure Principal Architect | Microsoft Docs, Azure Pricing |
| **Data & AI** | Azure Principal Architect | Fabric Lakehouse, Azure Pricing, Microsoft Docs |
| **Deployment** | Azure Principal Architect | Azure DevOps CLI, Microsoft Docs |
| **Integration** | Azure Principal Architect | Microsoft Docs, Azure Pricing |
| **Security** | Azure Principal Architect + Critical Thinking | Microsoft Docs |
| **Business Value** | Azure Principal Architect | Azure Pricing, Agentic Evaluation |
| **Organization** | Critical Thinking | Microsoft Docs |
| **Schedule / Roadmap** | Azure Principal Architect + Critical Thinking | Project Workflow Analysis |
| **Resources** | Azure Principal Architect | Azure Pricing |
| **Methodology** | Azure Principal Architect | Azure DevOps CLI |
| **Org Readiness** | Critical Thinking + Idea Generator | Microsoft Docs |
| **Diagrams** | — | Excalidraw Diagram Generator |
| **RFP Response** | Azure RFP Response Architect or Power Platform RFP Response Architect | — |
| **Backlog** | ADO Backlog Generator | — |

---

## Business Impact

### Consistency at Scale
Every architect — regardless of seniority — works from the same WAF-based framework, the same live pricing data, and the same documentation sources. Engagement quality no longer depends on who is in the room.

### Speed to Proposal
Architecture recommendations, cost estimates, diagrams, and a delivery backlog that previously took a week to produce can be assembled in a single working session. Pre-sales cycles shorten. Proposal quality improves.

### Reduced Delivery Risk
The Critical Thinking agent embeds structured challenge and assumption testing into the design phase — before commitments are made. Expensive rework caused by missed assumptions is caught early, not post-delivery.

### Standardized Delivery Artifacts
Every engagement produces the same set of structured outputs: a WAF-evaluated architecture, a costed resource estimate, an Excalidraw architecture diagram, an RFP response set, and an ADO backlog — all generated directly from the same blueprint conversation.

### Accelerated RFP Response
The Azure and Power Platform RFP Response Architects transform RFP response authoring from a weeks-long, architect-dependent effort into a structured, repeatable process. Both agents produce complete Hitachi numbered response sets — with business context, solution architecture, delivery plan, pricing, and requirements traceability — in a single working session. Clean handoff boundaries between the two agents ensure Azure infrastructure and Power Platform scope are authored by the right specialist, never approximated.

### Accelerated Backlog Authoring
The ADO Backlog Generator eliminates the most manual and error-prone step at the start of every delivery — writing work items. A complete, import-ready backlog is produced directly from the architecture blueprint in minutes, not days.

---

## Who Uses It and When

### Primary User: GTM Solution Architect

The platform is used directly by the **GTM Solution Architect** across three phases of every engagement:

| Engagement Phase | SA Activity | Primary Agents / Skills |
|---|---|---|
| **Pre-Sales & Discovery** | Scope the workload, define the problem, validate feasibility | Idea Generator, Critical Thinking |
| **Conceptual & Logical Design** | Design Azure, data, AI, and data science architectures across all WAF pillars; produce blueprint and diagrams | Azure Principal Architect, Power Platform Expert, Project Workflow Analysis, Excalidraw, Microsoft Docs |
| **Estimation** | Build real-time cost models, validate assumptions, iterate to a final estimate | Azure Pricing, Critical Thinking, Agentic Evaluation |
| **RFP Response** | Author complete, win-ready RFP responses grounded in the source RFP and rate card | Azure RFP Response Architect, Power Platform RFP Response Architect |
| **SOW & Delivery Enablement** | Produce the ADO backlog and scaffold the delivery project; remain engaged through delivery | ADO Backlog Generator, Azure DevOps CLI |

### Output Consumers: Delivery Team

The SA's outputs — architecture blueprint, cost model, diagrams, and ADO backlog — are shared with and consumed by the delivery team. These roles do not use the platform directly, but depend on its outputs to begin and execute delivery:

| Delivery Role | What They Receive from the SA |
|---|---|
| **Data & AI Architect** | Architecture blueprint and data/AI workload design; WAF-evaluated recommendations |
| **Data Science / ML Engineer** | Conceptual and logical design for ML and AI components; scoped User Stories and Tasks |
| **Cloud / Infrastructure Architect** | Azure infrastructure design, service selections, and deployment patterns |
| **Developer / Engineering Team** | Sprint-ready ADO backlog with Epics, Features, User Stories, and acceptance criteria |

---

## GTM Solution Architect: Pre-Sales to SOW Lifecycle

The diagram below shows how a GTM Solution Architect moves through the full engagement lifecycle — from the first client conversation through pre-sales, conceptual and logical design, estimation, SOW, and into active delivery — using the platform at each stage. The SA remains engaged throughout; the delivery team receives and acts on the SA's outputs.

```mermaid
flowchart TD
    CLIENT([Client Opportunity]) --> DISC

    subgraph PRE_SALES["① Pre-Sales & Discovery"]
        DISC["Scope the problem\n& define the workload"]
        DISC --> IDEA["Idea Generator\n─────────────────\nGuided discovery questions\nTurn vague problems into\ndefined app concepts"]
        IDEA --> CRIT1["Critical Thinking\n─────────────────\nChallenge scope assumptions\nSurface risks early\nValidate feasibility"]
    end

    CRIT1 --> ARCH

    subgraph ARCH_DESIGN["② Architecture Design"]
        ARCH["Design the Azure\nworkload architecture"]
        ARCH --> APA["Azure Principal Architect\n─────────────────\nWAF-evaluated recommendations\nService selection & trade-offs\nLive Microsoft Docs grounding"]
        APA --> WFLOW["Project Workflow Analysis\n─────────────────\nEnd-to-end blueprint\nEntry points, services,\ndata flows, sequence diagrams"]
        WFLOW --> DIAG["Excalidraw Diagram Generator\n─────────────────\nArchitecture diagrams\nSwimlane & sequence diagrams\nShareable visual artifacts"]
    end

    DIAG --> EST

    subgraph ESTIMATION["③ Estimation & Validation"]
        EST["Build the cost estimate\n& validate assumptions"]
        EST --> PRICE["Azure Pricing Skill\n─────────────────\nReal-time retail pricing\nPAYG / Reserved / Savings Plan\nFull workload cost model"]
        PRICE --> CRIT2["Critical Thinking\n─────────────────\nPressure-test the estimate\nChallenge timeline & resources\nExpose hidden assumptions"]
        CRIT2 --> EVAL["Agentic Evaluation\n─────────────────\nRubric-based review\nScore completeness & accuracy\nIterate to final estimate"]
    end

    EVAL --> RFP_PHASE

    subgraph RFP_RESPONSE["④ RFP Response"]
        RFP["Author the client-facing\nRFP response"]
        RFP --> AZURE_RFP["Azure RFP Response Architect\n─────────────────\nAzure cloud-native or PaaS tracks\nHitachi numbered response set\n00–11 markdown files"]
        RFP --> PP_RFP["Power Platform RFP Architect\n─────────────────\nLow-code or Code Apps tracks\nHitachi numbered response set\nPlatform-specific licensing"]
        AZURE_RFP --> RFP_OUT["✓ Complete proposal set\n✓ WAF-evaluated architecture\n✓ Requirements traceability\n✓ Staffing & pricing"]
        PP_RFP --> RFP_OUT
    end

    RFP_OUT --> SOW_PHASE

    subgraph SOW_PHASE["⑤ SOW & Delivery Enablement"]
        SOW["Package artifacts for delivery\n& remain engaged throughout"]
        SOW --> BACKLOG["ADO Backlog Generator\n─────────────────\nEpics → Features → Stories → Tasks\nAcceptance criteria included\nImport-ready ADO CSV"]
        BACKLOG --> ADOCLI["Azure DevOps CLI Skill\n─────────────────\nScaffold ADO project structure\nCreate boards, repos, pipelines\nConfigure area paths & teams"]
        ADOCLI --> SIGNED["✓ Signed SOW\n✓ Delivery backlog in ADO\n✓ Architecture blueprint shared\n✓ SA engaged through delivery"]
    end

    SIGNED --> DELIVERY

    subgraph DELIVERY_TEAM["⑥ Delivery Team — Output Consumers"]
        DELIVERY["SA shares artifacts with delivery"]
        DELIVERY --> DA["Data & AI Architect\nReceives: AI/data blueprint"]
        DELIVERY --> DS["Data Science / ML Engineer\nReceives: ML design + stories"]
        DELIVERY --> INFRA["Cloud / Infra Architect\nReceives: Infra design + patterns"]
        DELIVERY --> DEV["Engineering Team\nReceives: ADO backlog + criteria"]
    end

    style PRE_SALES fill:#1a3a5c,color:#fff,stroke:#4a90d9
    style ARCH_DESIGN fill:#1a3a2a,color:#fff,stroke:#4a9d6f
    style ESTIMATION fill:#3a2a1a,color:#fff,stroke:#d9944a
    style RFP_RESPONSE fill:#3a1a2a,color:#fff,stroke:#d94a6f
    style SOW_PHASE fill:#2a1a3a,color:#fff,stroke:#9d4ad9
    style DELIVERY_TEAM fill:#2a2a1a,color:#fff,stroke:#d9d94a
    style CLIENT fill:#0d0d0d,color:#fff,stroke:#888
    style SIGNED fill:#1a3a1a,color:#fff,stroke:#4ad94a
```

**Key principle:** Each phase flows directly into the next. The architecture blueprint produced in Phase 2 drives the cost model in Phase 3. The validated estimate feeds the RFP response in Phase 4 — where the Azure or Power Platform RFP agent generates the complete proposal set. That proposal and backlog together enable Phase 5. The SA does not exit at SOW — they remain engaged as the delivery team acts on the artifacts. Nothing is re-authored from scratch; every output builds on the last.

---

## Technology Foundation

The platform runs inside **Visual Studio Code** using **GitHub Copilot** — tools already present in every developer and architect environment. There is no new infrastructure to provision, no new platform to onboard, and no licensing beyond existing Copilot subscriptions.

Agents and skills are version-controlled as Markdown files in this repository. Updates are distributed through standard Git workflows, making the platform easy to maintain, extend, and govern centrally.

---

## Summary

VS Code Azure Estimation Agents puts the GTM Solution Architect at the center of the engagement lifecycle — from pre-sales discovery through conceptual and logical design, estimation, RFP response, and SOW — covering Azure, Power Platform, data, AI, and data science workloads end-to-end. The SA produces a consistent set of high-quality artifacts that the delivery team — Data & AI Architects, ML Engineers, Cloud Architects, and Developers — can act on immediately. It makes our best architectural thinking repeatable, our estimates defensible, our RFP responses win-ready, and every delivery team's starting point stronger — on every engagement, every time.
