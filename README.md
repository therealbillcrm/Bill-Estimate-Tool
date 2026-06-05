# VS Code Azure Estimation Agents

A collection of VS Code Copilot agents and skills designed for the **GTM Solution Architect** to **design, estimate, and validate Azure, Power Platform, data, AI, and data science workloads** across pre-sales, conceptual design, and logical design engagements. The structured artifacts produced — architecture blueprints, cost models, RFP response sets, diagrams, and ADO backlogs — are shared with and consumed by delivery teams (Data & AI Architects, ML Engineers, Cloud Architects, and Developer teams). These tools bring together architectural guidance, real-time pricing, documentation research, critical-thinking workflows, RFP response authoring, and delivery backlog generation into a unified AI-assisted experience.

---

## Agents

Agents are specialized Copilot modes that change how GitHub Copilot thinks, responds, and what tools it can access. Switch to an agent when you need a focused, persona-driven workflow.

### Azure Principal Architect

> *"Provide expert Azure architecture guidance using Azure Well-Architected Framework principles and Microsoft best practices."*

This agent acts as a senior Azure Principal Architect. It evaluates every recommendation across all five pillars of the [Azure Well-Architected Framework (WAF)](https://learn.microsoft.com/azure/well-architected/):

| WAF Pillar | Focus |
|---|---|
| **Security** | Identity, data protection, network security, governance |
| **Reliability** | Resiliency, availability, disaster recovery, monitoring |
| **Performance Efficiency** | Scalability, capacity planning, optimization |
| **Cost Optimization** | Resource optimization, spend monitoring, governance |
| **Operational Excellence** | DevOps, automation, monitoring, management |

Before answering, it searches live Microsoft documentation to ensure recommendations reflect current Azure best practices. It asks clarifying questions when requirements are ambiguous (SLAs, compliance, budget constraints) rather than making assumptions, and links responses to Azure Architecture Center reference architectures.

**Best used for:** Designing new workloads, reviewing architectures, choosing between Azure services, and validating trade-offs before committing to an approach.

**Example prompts:**
```
We're building a multi-tenant SaaS platform on Azure for 10,000 SMB customers.
 Recommend an application and data architecture. Evaluate all WAF pillars and
call out the top 3 trade-offs we need to decide on.
```
```
Our on-premises Oracle database hosts 2TB of transactional data. What Azure
database services should we consider for a lift-and-shift vs. modernization
approach? Include cost, performance, and migration risk trade-offs.
```
```
Design a zero-trust security architecture for an Azure workload that handles
PII data for EU customers. Cover identity, network segmentation, data
encryption, and compliance with GDPR.
```

---

### Critical Thinking

> *"Challenge assumptions and encourage critical thinking to ensure the best possible solution and outcomes."*

This agent is a Socratic coach, not a code editor. It asks probing "Why?" questions to surface hidden assumptions, expose potential risks, and pressure-test architectural and engineering decisions. It plays devil's advocate, explores long-term implications, and encourages you to consider alternative approaches — one focused question at a time.

**Best used for:** Validating architecture decisions before implementation, stress-testing estimates, reviewing technology choices, and ensuring you haven't overlooked critical factors in a design.

**Example prompts:**
```
We've decided to use Azure Kubernetes Service for all our microservices.
Challenge this decision — are there scenarios where this is the wrong choice?
```
```
Our delivery timeline is 6 months for a full Azure migration of a 10-year-old
monolith. What assumptions are we making that could put this at risk?
```
```
We're planning to skip a disaster recovery environment to save costs.
What are the implications we may not have fully considered?
```

---

### Idea Generator

> *"Brainstorm and develop new application ideas through fun, interactive questioning until ready for specification creation."*

A high-energy creative partner that helps turn vague problems into defined application concepts. Through guided questioning across three phases — sparking imagination, digging into user needs, and a technical reality check — it helps translate "I have an idea" into a concrete specification ready for architecture and estimation.

**Best used for:** Early-stage discovery, prototyping conversations, and scoping new workloads before a formal architecture review.

**Example prompts:**
```
I want to build something that helps field service teams manage their work
orders without going back to the office. What should we build?
```
```
We have a problem where our sales team wastes hours each week manually
pulling reports from three different systems. Can you help me turn this
into an app idea worth building on Azure?
```

---

### ADO Backlog Generator

> *"Use when generating an Azure DevOps backlog CSV for bulk import. Triggered by: ADO backlog, work items, CSV import, Azure DevOps import, Epic Feature User Story Task hierarchy, sprint planning, requirements to backlog, architecture to backlog, Agile process template."*

This agent converts requirements documents, architecture blueprints, or free-form descriptions into a **structured Azure DevOps backlog in CSV format**, ready for bulk import using the Agile process template. It generates a complete four-level work item hierarchy (Epics → Features → User Stories → Tasks), enforces proper field population (Area Path, Iteration Path, Acceptance Criteria), and supports custom ADO column structures.

**Best used for:** Translating architecture blueprints and requirements into sprint-ready backlogs, bootstrapping new ADO projects, and converting estimation outputs into actionable delivery plans.

**Example prompts:**
```
Here is our solution architecture document for the Azure healthcare portal.
Generate an ADO backlog CSV for project "HealthPortal" covering the
application, data, and integration workstreams.
```
```
We have completed the architecture review for a multi-tenant SaaS platform.
Break this down into Epics, Features, User Stories, and Tasks for our
Azure DevOps project "SaaS-Platform" with sprint-ready acceptance criteria.
```
```
Generate an Azure DevOps backlog for a zero-trust security implementation.
Include all WAF Security pillar recommendations as actionable work items
ready for import into ADO project "SecureCloud".
```

---

### Azure RFP Response Architect

> *"Authors win-ready Microsoft-platform RFP responses for the Hitachi Solutions Azure Practice. Operates across two solution tracks — Azure cloud-native and Azure PaaS."*

A presales authoring agent that generates a **complete Hitachi numbered response set** (00–11 markdown files) from a source RFP document and the workspace rate card. It covers business context, solution architecture, delivery plan, staffing, pricing, and a requirements traceability matrix — all grounded in the source RFP and live Microsoft documentation. Every architectural recommendation is evaluated against all five WAF pillars with explicit trade-offs.

**Solution tracks:**

| Track | Stack |
|---|---|
| **Azure cloud-native** | Container Apps / AKS, ASP.NET Web API / FastAPI, Azure SQL / Cosmos DB, Semantic Kernel, Bicep |
| **Azure PaaS** | App Service / Functions, APIM, Service Bus, Azure SQL / Cosmos DB, Fabric, Bicep |

**Handoff:** This agent owns Azure infrastructure scope exclusively. Power Platform scope is delegated to the Power Platform RFP Response Architect.

**Best used for:** Responding to client RFPs that target Azure-hosted workloads — custom applications, data platforms, AI/ML solutions, and integration architectures.

> **Prerequisite — RFP must be in Markdown.** This agent reads files from `docs/rfp-request/`. If your RFP is a `.docx`, `.pdf`, or `.pptx`, convert it to Markdown first using the **Convert to Markdown** skill before invoking the agent. See [Using the RFP Agents](#using-the-rfp-agents) below.

**Example prompts:**
```
Use solution track azure-cloud-native. The source RFP is at docs/rfp-request/.
The rate card is at docs/reference/fy25-rate-card.md. Generate the full
Hitachi numbered response set.
```
```
Use solution track azure-paas. Read the RFP at docs/rfp-request/ and
generate sections 00 through 11. Client is a mid-market healthcare org
migrating from on-premises to Azure managed services.
```

---

### Power Platform RFP Response Architect

> *"Authors win-ready Power Platform RFP responses for the Hitachi Solutions Azure Practice. Operates across two solution tracks — Power Platform low-code/fusion and Power Platform Code Apps (code-first)."*

A presales authoring agent that generates the same **Hitachi numbered response set** (00–11 markdown files) tailored to Power Platform licensing, governance, and architecture patterns. Covers Power Apps (canvas, model-driven, and Code Apps), Power Automate, Copilot Studio, Dataverse, AI Builder, and the full Power Platform connector ecosystem.

**Solution tracks:**

| Track | Stack |
|---|---|
| **Power Platform low-code** | Canvas & model-driven apps, Power Automate, Copilot Studio, Dataverse, AI Builder, 1,500+ connectors |
| **Power Platform Code Apps** | Code Apps (React/Vue/any framework), Managed Host, 1,400+ connectors from JS, Dataverse, Power Automate, Copilot Studio |

Code Apps entered GA in February 2026 with framework-agnostic development, zero-config Entra ID authentication via Managed Host, runtime DLP enforcement, and diagnostics through Power Platform Monitor.

**Handoff:** This agent owns Power Platform scope exclusively. Azure infrastructure scope is delegated to the Azure RFP Response Architect.

**Best used for:** Responding to client RFPs that target Power Platform workloads — citizen-developer apps, fusion development, process automation, and conversational AI within the Microsoft 365 ecosystem.

> **Prerequisite — RFP must be in Markdown.** This agent reads files from `docs/rfp-request/`. If your RFP is a `.docx`, `.pdf`, or `.pptx`, convert it to Markdown first using the **Convert to Markdown** skill before invoking the agent. See [Using the RFP Agents](#using-the-rfp-agents) below.

**Example prompts:**
```
Use solution track power-platform-lowcode. The source RFP is at
docs/rfp-request/. The rate card is at docs/reference/fy25-rate-card.md.
Generate the full Hitachi numbered response set.
```
```
Use solution track power-platform-codeapps. Read the RFP at docs/rfp-request/.
Client needs a custom React-based application with Dataverse integration
and complex workflow automation.
```

---

### Power Platform Expert

> *"Power Platform expert providing guidance on Code Apps, canvas apps, Dataverse, connectors, and Power Platform best practices."*

A technical guidance agent specializing in the **Microsoft Power Platform ecosystem** — Power Apps (canvas, model-driven, and Code Apps), Power Automate, Dataverse, Copilot Studio, connectors, ALM, and governance. Provides architecture guidance, best practices, and implementation patterns for Power Platform workloads.

**Best used for:** Power Platform architecture decisions, Dataverse data modeling, connector selection, Code Apps development patterns, environment strategy, and ALM pipeline design.

**Example prompts:**
```
We need to build a field service app with offline support and complex
forms. Compare canvas apps vs. model-driven apps vs. Code Apps for
this scenario, including licensing implications.
```
```
Design a Dataverse data model for a multi-tenant case management
system with role-based security and audit logging.
```
```
What is the recommended ALM strategy for a Power Platform solution
with 3 environments (dev, test, prod) using managed solutions
and Power Platform Pipelines?
```

---

## Skills

Skills are reusable knowledge packages that GitHub Copilot can invoke from any agent mode. They give Copilot deep, domain-specific expertise on demand — from live pricing data to documentation search to structured review frameworks.

### Azure Pricing

Fetches **real-time Azure retail pricing** directly from the [Azure Retail Prices API](https://prices.azure.com) (no authentication required) and estimates Copilot Studio agent credit consumption. Covers every Azure service family: compute, storage, networking, databases, AI, Copilot Studio, and more.

**Use it to:**
- Get current pay-as-you-go, reserved instance, savings plan, and spot prices for any Azure SKU
- Compare pricing across regions and service tiers
- Build cost estimates for full workload architectures
- Estimate Copilot Studio agent credit consumption and billing

*Works seamlessly alongside the Azure Principal Architect agent to produce cost-aware architecture recommendations.*

**Example prompts:**
```
Estimate the monthly Azure cost for: 2x D8s v5 VMs (Linux, East US),
500GB Azure SQL Business Critical, 10TB Blob Storage (hot), and
Azure Front Door Standard with 20TB outbound/month.
```
```
Compare pay-as-you-go vs. 1-year reserved vs. 3-year reserved pricing
for an E4s v5 VM running 24/7 in West Europe.
```
```
What is the estimated Copilot Studio credit consumption for an agent
handling 50,000 conversations/month with an average of 8 turns each?
```

---

### Agentic Evaluation

Provides patterns and techniques for **evaluating and iteratively improving AI agent outputs** through structured feedback loops. Implements the `Generate → Evaluate → Critique → Refine → Output` cycle using rubric-based scoring, LLM-as-judge techniques, and test-driven refinement workflows.

**Use it to:**
- Add self-critique and reflection to agent-generated outputs (cost estimates, architecture documents, reports)
- Build evaluator-optimizer pipelines for quality-critical generation
- Design rubric-based or LLM-as-judge evaluation systems
- Measure and systematically improve Copilot response quality

*Particularly useful when generating complex cost estimates or architecture blueprints that need iterative validation.*

**Example prompts:**
```
Review this architecture recommendation I generated and score it against
a rubric covering completeness, WAF pillar coverage, and specificity.
Suggest what's missing.
```
```
I've drafted a TCO estimate for migrating to Azure. Evaluate it for
hidden costs, incorrect assumptions, and coverage gaps. Then produce
an improved version.
```

---

### Azure DevOps CLI

Provides expert guidance on managing **Azure DevOps resources via the Azure CLI**. Covers projects, repositories, pipelines, builds, pull requests, work items, artifacts, and service endpoints — including authentication, configuration, and automation patterns.

**Use it to:**
- Automate CI/CD pipeline creation and management for Azure workloads
- Query and update work items, builds, and releases programmatically
- Set up service endpoints and artifact feeds
- Script repeatable DevOps operations across environments

*Useful when translating an architecture estimate into a deployment pipeline.*

**Example prompts:**
```
Create an Azure DevOps pipeline that builds and tests a .NET 8 API,
pushes a container image to Azure Container Registry, and deploys to
Azure Container Apps with a manual approval gate between staging and prod.
```
```
Set up an Azure DevOps project with three teams (App, Data, Infra),
create area paths per team, a backlog with epic/feature/story hierarchy,
and link it to a new Git repo.
```

---

### Microsoft Docs

Queries **official Microsoft documentation** across the entire Microsoft technology ecosystem — Azure, .NET, Agent Framework, Aspire, VS Code, GitHub, and more. Uses the Microsoft Learn MCP server as the primary source, with fallback to Context7 and Aspire MCP for content outside learn.microsoft.com.

**Use it to:**
- Find current Azure service documentation, tutorials, and configuration references
- Retrieve working code samples for Azure SDKs and APIs
- Research Semantic Kernel, Agent Framework, and Aspire patterns
- Validate architecture choices against official Microsoft guidance

*Automatically invoked by the Azure Principal Architect agent to ground recommendations in current documentation.*

**Example prompts:**
```
Find the latest Microsoft documentation on Azure Container Apps networking
and private endpoints, including configuration examples.
```
```
What are the current best practices for implementing Semantic Kernel agents
with Azure OpenAI and Cosmos DB for state management?
```
```
Find the AZ-305 learning path on Azure architecture design and return
the modules most relevant to data and storage decisions.
```

---

### Fabric Lakehouse

Provides deep context on **Microsoft Fabric Lakehouse** architecture, components, and best practices. Covers OneLake storage, Delta Lake format, SQL analytics endpoints, Power BI semantic model integration, schemas, shortcuts, and access control.

**Use it to:**
- Design and optimize Lakehouse solutions for analytics workloads
- Understand data organization patterns (tabular vs. non-tabular, schemas, shortcuts)
- Estimate storage and compute requirements for Fabric-based architectures
- Generate documentation explaining Lakehouse capabilities to stakeholders

*Complements Azure cost estimation when Fabric is part of the workload being architected.*

**Example prompts:**
```
Design a Fabric Lakehouse architecture for ingesting data from Azure SQL,
Azure Event Hubs, and REST APIs. Include schemas, shortcuts, and access
control recommendations for a team of 5 data engineers and 20 analysts.
```
```
Explain the difference between Fabric Lakehouse shortcuts and data copies,
and when to use each pattern for a medallion architecture.
```

---

### Power BI Model Design Review

A structured **review framework for Power BI data models**, evaluating schema architecture, table design, relationships, DAX patterns, and performance optimization opportunities. Uses a comprehensive checklist covering star schema compliance, naming conventions, data types, relationship cardinality, and more.

**Use it to:**
- Review Power BI data models for architectural correctness and performance risks
- Identify opportunities to optimize model size and query performance
- Ensure adherence to star schema best practices
- Validate models that are part of a larger Azure analytics architecture

**Example prompts:**
```
Review this Power BI data model: [paste model description or schema].
Evaluate it against star schema best practices, identify relationship
issues, and recommend optimizations for query performance.
```
```
Our Power BI model has 40 tables and 200+ measures. Identify patterns
that suggest over-complexity and recommend a simplified structure.
```

---

### Project Workflow Analysis & Blueprint Generator

A **technology-agnostic prompt generator** that documents end-to-end application workflows. Auto-detects architecture patterns (.NET, Java/Spring, React, microservices, etc.), entry points, persistence layers, and data flow to produce detailed implementation blueprints including sequence diagrams, service layers, error handling, and testing approaches.

**Use it to:**
- Document existing application workflows before migrating to Azure
- Generate implementation blueprints for new workloads being estimated
- Produce architecture documentation as an input to cost estimation
- Capture end-to-end data flows across layered, clean, CQRS, or event-driven architectures

**Example prompts:**
```
Analyze this .NET 8 Web API project and generate a full implementation
blueprint covering entry points, service layers, data access patterns,
error handling, and testing approaches.
```
```
Document the end-to-end workflow for a customer order submission process
in our microservices architecture, including sequence diagrams and
identification of failure points.
```

---

### Excalidraw Diagram Generator

Generates **Excalidraw diagrams from natural language descriptions**, producing `.excalidraw` JSON files that can be opened directly in the [Excalidraw VS Code extension](https://marketplace.visualstudio.com/items?itemName=pomdtr.excalidraw-editor) or at [excalidraw.com](https://excalidraw.com). Supports a wide range of diagram types including flowcharts, architecture diagrams, mind maps, swimlane flows, sequence diagrams, ER diagrams, and class diagrams.

**Use it to:**
- Visualize Azure architecture designs and component relationships
- Create process flowcharts and swimlane diagrams for blueprint documentation
- Generate sequence diagrams showing system interactions and data flows
- Produce ER diagrams for data model design reviews
- Turn brainstorming sessions into structured mind maps
- Rapidly produce shareable diagrams without manual drawing

*Pairs naturally with the Azure Principal Architect agent — describe an architecture verbally and get a diagram instantly.*

**Example prompts:**
```
Create an architecture diagram showing an Azure API Management gateway
fronting three microservices (Orders, Inventory, Notifications), each
with their own Azure SQL database, and an Azure Service Bus connecting them.
```
```
Generate a swimlane diagram for a customer onboarding process with three
actors: Customer, Sales Team, and Azure B2C. Show the steps from
registration through identity verification to first login.
```
```
Draw a sequence diagram showing how a React frontend authenticates with
Entra ID using MSAL, calls an Azure API Management endpoint, which
forwards to a .NET backend that queries Azure SQL.
```
```
Create a mind map breaking down the Azure Well-Architected Framework
pillars and their key design principles.
```

---

## Using the RFP Agents

Both RFP Response Architect agents (**Azure** and **Power Platform**) read source material exclusively from `docs/rfp-request/` — and they can only read **Markdown** files. GitHub Copilot agents cannot open or parse binary document formats (`.docx`, `.pdf`, `.pptx`) directly.

### Folder layout

```
docs/
  rfp-request/
    RFP - Client Name.docx          ← original file (keep for reference)
    rfp-client-name.docx.md         ← converted Markdown (required by agents)
  rfp-response/
    00-cover-letter.md              ← generated by the RFP agent
    01-executive-summary.md
    ...
  reference/
    fy25-rate-card.md               ← required for pricing sections
```

### Step 1 — Convert the RFP to Markdown

Before invoking either RFP agent, convert the source document using the **Convert to Markdown** skill. This runs a local Python extractor (`extract.py`) against the binary file and produces a semantically faithful `.md` alongside it.

**In Copilot Chat (agent mode):**
```
Convert the RFP at docs/rfp-request/RFP - Client Name.docx to Markdown.
```

The skill will:
1. Run `python .github/skills/convert-to-markdown/scripts/extract.py <path>` to surface the document text
2. Write a condensed, structure-preserving `.md` file to the same folder
3. Preserve headings, tables, requirement IDs, and acceptance criteria

**One-time setup** — install the extractor's dependencies if not already present:
```powershell
pip install -r .github/skills/convert-to-markdown/scripts/requirements.txt
```

> The `terminal` tool must be enabled in VS Code Copilot Chat for the skill to run the extractor. If you see a tool-disabled error, check **Chat Settings → Configure Tools** and ensure Terminal is toggled on.

### Step 2 — Run the RFP agent

Once the `.md` file exists in `docs/rfp-request/`, invoke the agent:

```
[Azure RFP Response Architect]
Use solution track azure-cloud-native.
Source RFP: docs/rfp-request/rfp-client-name.docx.md
Rate card: docs/reference/fy25-rate-card.md
Generate the full Hitachi numbered response set.
```

```
[Power Platform RFP Response Architect]
Use solution track power-platform-lowcode.
Source RFP: docs/rfp-request/rfp-client-name.docx.md
Rate card: docs/reference/fy25-rate-card.md
Generate the full Hitachi numbered response set.
```

The agent will read the Markdown RFP, ground itself in the rate card, search live Microsoft documentation for current service guidance, and write the numbered response set (00–11) to `docs/rfp-response/`.

---

## Getting Started

1. Open this repository in VS Code with [GitHub Copilot](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat) installed
2. Open the Copilot Chat panel and select an **Agent** from the agent picker to switch modes
3. Skills are invoked automatically by Copilot when relevant — no manual activation needed
4. Start with the **Azure Principal Architect** agent for workload design, use **Azure Pricing** skill for cost estimates, and switch to **Critical Thinking** to validate your decisions

---

## Blueprint Walkthrough: Agents & Skills in Action

The diagram below represents the **Anatomy of a Solution Blueprint** — a structured framework for capturing both the technical and business dimensions of an Azure workload engagement.

![Anatomy of a Solution Blueprint](diagrams/architecture-blueprint.png)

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

The sections below show which agents and skills to use for each dimension of the blueprint, with example prompts you can use directly in Copilot Chat.

---

### Solution Blueprint — Technical Architecture Dimensions

#### Process
*Mapping business processes to Azure workload components.*

**Agent:** Azure Principal Architect | **Skills:** Project Workflow Analysis & Blueprint Generator, Microsoft Docs

**Example prompts:**
```
[Azure Principal Architect]
We have an order management process that currently runs in a monolithic .NET app.
Map the key process steps to Azure services optimized for reliability and scale.
```
```
[Project Workflow Analysis & Blueprint Generator]
Analyze this order management workflow and generate a full implementation blueprint
showing entry points, service layers, and data flow for an Azure-hosted solution.
```

---

#### Application
*Selecting the right application platform, runtime, and hosting model.*

**Agent:** Azure Principal Architect | **Skills:** Microsoft Docs, Azure Pricing

**Example prompts:**
```
[Azure Principal Architect]
We need to host a React frontend and a .NET 8 API. Compare Azure App Service,
Azure Container Apps, and AKS. Evaluate trade-offs across WAF pillars and
recommend a hosting strategy for a team of 5 developers.
```
```
[Azure Pricing]
What is the monthly cost of an Azure Container Apps consumption plan vs.
a Standard App Service Plan (P2v3) in East US for a workload with
~500K requests/day?
```

---

#### Data
*Choosing data platforms, storage tiers, and data architecture patterns.*

**Agent:** Azure Principal Architect | **Skills:** Fabric Lakehouse, Azure Pricing, Microsoft Docs

**Example prompts:**
```
[Azure Principal Architect]
Our solution needs an operational database for transactions and an analytics
layer for reporting. Recommend an Azure data architecture using WAF principles,
covering Azure SQL, Cosmos DB, and Fabric Lakehouse.
```
```
[Fabric Lakehouse]
Explain how to structure a Fabric Lakehouse with OneLake shortcuts to ingest
data from Azure SQL and Blob Storage. Include access control recommendations.
```
```
[Azure Pricing]
Compare the cost of Azure SQL Hyperscale vs. Azure Cosmos DB serverless
for a workload with 10 million reads and 2 million writes per day in West Europe.
```

---

#### Deployment
*Designing CI/CD pipelines, infrastructure-as-code, and deployment patterns.*

**Agent:** Azure Principal Architect | **Skills:** Azure DevOps CLI, Microsoft Docs

**Example prompts:**
```
[Azure Principal Architect]
Design a deployment architecture for a multi-region Azure workload using
blue/green deployments. Include Azure Front Door, deployment slots, and
a rollback strategy aligned with the WAF Reliability pillar.
```
```
[Azure DevOps CLI]
Create an Azure DevOps pipeline that builds a .NET 8 app, runs tests,
pushes a container image to Azure Container Registry, and deploys to
Azure Container Apps using a staged release with approval gates.
```

---

#### Integration
*Connecting services, APIs, and external systems.*

**Agent:** Azure Principal Architect | **Skills:** Microsoft Docs, Azure Pricing

**Example prompts:**
```
[Azure Principal Architect]
We need to integrate with three third-party REST APIs and an on-premises
SAP system. Recommend an Azure integration architecture using API Management,
Service Bus, and Logic Apps. Assess WAF Security and Reliability trade-offs.
```
```
[Microsoft Docs]
Find the latest Azure API Management policies for rate limiting and
JWT validation with Entra ID, including code examples.
```
```
[Azure Pricing]
What is the monthly cost of Azure API Management (Developer vs. Standard tier)
and Azure Service Bus (Standard vs. Premium) for a workload with
1 million API calls/day and 500K messages/day in East US?
```

---

#### Security
*Identity, data protection, network security, and compliance.*

**Agent:** Azure Principal Architect | **Skills:** Microsoft Docs

**Example prompts:**
```
[Azure Principal Architect]
Design a zero-trust network architecture for an Azure workload serving
external customers. Cover Entra ID, Private Endpoints, Azure Firewall,
Defender for Cloud, and Key Vault — evaluate against the WAF Security pillar.
```
```
[Critical Thinking]
We're planning to store PII in Azure Blob Storage with customer-managed keys.
Challenge our assumptions about data residency, key rotation, and access logging.
```

---

### Implementation Dimensions

#### Business Value
*Quantifying ROI, cost savings, and strategic outcomes.*

**Agent:** Azure Principal Architect | **Skills:** Azure Pricing, Agentic Evaluation

**Example prompts:**
```
[Azure Principal Architect]
Help me build a business case for migrating our on-premises SQL Server
cluster to Azure SQL Managed Instance. Include licensing savings (AHB),
operational overhead reduction, and DR cost avoidance.
```
```
[Azure Pricing]
Compare the 3-year total cost of ownership for an on-premises SQL Server
Enterprise cluster (16 cores) vs. Azure SQL Managed Instance Business Critical
with Azure Hybrid Benefit and 3-year reserved capacity in East US.
```
```
[Agentic Evaluation]
Review this TCO estimate I've drafted and score it against a rubric covering
completeness, accuracy, and hidden cost coverage. Suggest specific improvements.
```

---

#### Organization
*Team structure, roles, and skills required to deliver the solution.*

**Agent:** Critical Thinking | **Skills:** Microsoft Docs

**Example prompts:**
```
[Critical Thinking]
We plan to have one team own both the Azure infrastructure and the application
code. Challenge this assumption — what risks does this introduce at scale,
and what team topology would better align with our Azure architecture?
```

---

#### Schedule / Roadmap
*Phasing delivery, identifying dependencies, and sequencing workstreams.*

**Agent:** Azure Principal Architect + Critical Thinking | **Skills:** Project Workflow Analysis & Blueprint Generator

**Example prompts:**
```
[Azure Principal Architect]
Break this Azure migration into delivery phases: assess, pilot, migrate,
and optimize. Identify the critical path dependencies between the data,
application, and integration workstreams.
```
```
[Critical Thinking]
Our roadmap has the security workstream starting in Phase 3. Challenge
whether this sequencing introduces risk and what the consequences are
of deferring zero-trust controls until after go-live.
```

---

#### Resources
*Estimating compute, storage, and Azure service consumption.*

**Agent:** Azure Principal Architect | **Skills:** Azure Pricing, Microsoft Docs

**Example prompts:**
```
[Azure Pricing]
Estimate the monthly Azure cost for the following workload:
- 3x D4s v5 VMs (Linux) in East US with 1-year reserved pricing
- 500 GB Azure SQL General Purpose storage
- 1 TB Azure Blob Storage (hot tier) with 10M read operations/month
- Azure Front Door Standard with 50TB outbound/month
```
```
[Azure Principal Architect]
Right-size our Azure VM fleet. We have 10 on-premises servers averaging
20% CPU and 40% memory utilization. Recommend appropriate Azure VM SKUs
using Azure Migrate best practices.
```

---

#### Methodology
*Delivery approach, governance, and engineering practices.*

**Agent:** Azure Principal Architect | **Skills:** Azure DevOps CLI, Microsoft Docs

**Example prompts:**
```
[Azure Principal Architect]
Recommend an Agile delivery methodology for an Azure-native development
project. Cover sprint cadence, Azure DevOps board structure, definition
of done, and how to integrate WAF reviews into the delivery process.
```
```
[Azure DevOps CLI]
Create an Azure DevOps project with boards, repos, and pipelines configured
for a 3-team agile delivery using area paths per workstream (Data, App, Infra).
```

---

#### Organizational Readiness
*Assessing skills gaps, training needs, and change management.*

**Agent:** Critical Thinking + Idea Generator | **Skills:** Microsoft Docs

**Example prompts:**
```
[Critical Thinking]
Our team has strong .NET skills but limited Azure experience. We plan to
go live in 6 months with a full Azure-native solution. Challenge our
readiness assumptions and identify the highest-risk skill gaps.
```
```
[Microsoft Docs]
Find the Microsoft learning paths and certifications recommended for a
.NET development team adopting Azure Container Apps and Azure SQL
for the first time, including AZ-204 and AZ-305 content.
```

---

### End-to-End Example: Healthcare Patient Portal on Azure

Here's how you might use multiple agents and skills together to complete a full blueprint engagement:

| Blueprint Section | Agent / Skill | Example Use |
|---|---|---|
| **Process** | Project Workflow Blueprint | Generate end-to-end workflow for patient appointment booking |
| **Application** | Azure Principal Architect + Azure Pricing | Choose between App Service and Container Apps; estimate hosting cost |
| **Data** | Azure Principal Architect + Fabric Lakehouse | Design HIPAA-compliant data architecture with Fabric analytics layer |
| **Deployment** | Azure DevOps CLI | Scaffold CI/CD pipeline with SAST scanning and environment gates |
| **Integration** | Azure Principal Architect + Microsoft Docs | Design HL7 FHIR API integration with Azure API Management |
| **Security** | Azure Principal Architect + Critical Thinking | Zero-trust design; challenge assumptions on data residency and PHI handling |
| **Business Value** | Azure Pricing + Agentic Evaluation | Build and validate 3-year TCO vs. on-premises EMR hosting |
| **Resources** | Azure Pricing | Full monthly cost estimate for all Azure services in scope |
| **Schedule** | Critical Thinking | Pressure-test the 9-month delivery timeline against known dependencies |
| **Org Readiness** | Critical Thinking + Microsoft Docs | Identify HIPAA compliance skill gaps and recommend training paths |
| **Diagrams** | Excalidraw Diagram Generator | Generate architecture, swimlane, and sequence diagrams for blueprint documentation |
| **RFP Response** | Azure RFP Response Architect or Power Platform RFP Response Architect | Generate the complete Hitachi numbered response set (00–11) from the source RFP and rate card |
| **Backlog** | ADO Backlog Generator | Convert the completed blueprint into an ADO-importable CSV backlog with full Epic → Feature → Story → Task hierarchy |
