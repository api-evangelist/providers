---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Microsoft Azure Quantum Agentic Access
  operation_count: 27
  slug: microsoft-quantum-agentic-access
  summary_line: 27 operations · 13 acting
api_count: 2
apis:
- description: Q# is Microsoft's open-source, hardware-agnostic quantum programming language. The Modern QDK compiler is written in Rust, ships as a VS Code extension and Python package, and powers quantum.microsoft
  name: Q# Quantum Programming Language
  slug: qsharp-language
- description: Open-source post-layout physical resource estimator for fault-tolerant quantum algorithms. Compute qubit counts, T-state counts, runtime, and code-distance requirements across configurable qubit physi
  name: Microsoft Quantum Resource Estimator
  slug: resource-estimator
- description: Python SDK for submitting jobs to Azure Quantum. Supports Q#, Qiskit, Cirq, and pass-through provider input formats; manages workspaces, jobs, sessions, and target queries against the Workspace data-p
  name: Azure Quantum Python SDK
  slug: azure-quantum-python-sdk
- baseURL: https://management.azure.com
  baseurl_source: spec
  description: The Offerings API from Microsoft Azure Quantum — 1 operation(s) for offerings.
  name: Microsoft Azure Quantum Offerings API
  phrasing_intents:
  - id: Offerings_List
    intent: List quantum provider offerings in a region
    question: Which quantum hardware and software provider offerings are available in a given Azure region?
  phrasing_ops: 1
  slug: microsoft-quantum-offerings-api
- baseURL: https://management.azure.com
  baseurl_source: spec
  description: The Operations API from Microsoft Azure Quantum — 1 operation(s) for operations.
  name: Microsoft Azure Quantum Operations API
  phrasing_intents:
  - id: Operations_List
    intent: List the Azure Quantum resource provider operations
    question: What management operations does the Microsoft.Quantum resource provider support?
  phrasing_ops: 1
  slug: microsoft-quantum-operations-api
- description: The Subscriptions API from Microsoft Azure Quantum — 12 operation(s) for subscriptions.
  name: Microsoft Azure Quantum Subscriptions API
  phrasing_intents:
  - id: Jobs_Update
    intent: Change a quantum job's name, priority or tags
    question: Can I bump the priority of a quantum job that is already submitted?
  - id: Jobs_List
    intent: List quantum jobs in a workspace
    question: What quantum jobs have been submitted to my workspace?
  - id: Jobs_Get
    intent: Get a quantum job's status and results location
    question: Has my quantum job finished, and where are its output results?
  - id: Jobs_Create
    intent: Submit a new quantum job to a target
    question: How do I submit a quantum program to run on a specific hardware target?
  - id: Jobs_Delete
    intent: Delete a quantum job (legacy cancel)
    question: How do I delete a quantum job record from my workspace?
  - id: Jobs_Cancel
    intent: Cancel a running quantum job
    question: Can I stop a quantum job that is still queued or running?
  - id: Providers_List
    intent: Check the status of a workspace's quantum providers
    question: Which quantum providers are enabled in my workspace and are they online?
  - id: Quotas_List
    intent: List a quantum workspace's quotas
    question: How much of my quantum compute quota have I used in this workspace?
  phrasing_ops: 15
  slug: microsoft-quantum-subscriptions-api
- baseURL: https://management.azure.com
  baseurl_source: spec
  description: The SuiteOffers API from Microsoft Azure Quantum — 1 operation(s) for suiteoffers.
  name: Microsoft Azure Quantum SuiteOffers API
  phrasing_intents:
  - id: SuiteOffers_ListBySubscription
    intent: List quantum suite offers for my subscription
    question: Which Azure Quantum suite offers are associated with my subscription?
  phrasing_ops: 1
  slug: microsoft-quantum-suiteoffers-api
- baseURL: https://management.azure.com
  baseurl_source: spec
  description: The Workspaces API from Microsoft Azure Quantum — 6 operation(s) for workspaces.
  name: Microsoft Azure Quantum Workspaces API
  phrasing_intents:
  - id: Workspaces_CheckNameAvailability
    intent: Check if a quantum workspace name is available
    question: Is the quantum workspace name I want already taken in this region?
  - id: Workspaces_ListBySubscription
    intent: List quantum workspaces in a subscription
    question: Which Azure Quantum workspaces exist across my whole subscription?
  - id: Workspaces_ListByResourceGroup
    intent: List quantum workspaces in a resource group
    question: What quantum workspaces live in one particular resource group?
  - id: Workspaces_Get
    intent: Get a quantum workspace's details
    question: How do I look up the configuration of a specific quantum workspace?
  - id: Workspaces_CreateOrUpdate
    intent: Create or update a quantum workspace
    question: How do I create a new Azure Quantum workspace?
  - id: Workspaces_UpdateTags
    intent: Update a quantum workspace's tags
    question: Can I change only the resource tags on an existing quantum workspace?
  - id: Workspaces_Delete
    intent: Delete a quantum workspace
    question: How do I remove a quantum workspace I no longer use?
  - id: Workspaces_ListKeys
    intent: Get a quantum workspace's API keys
    question: Where do I get the access keys to call the Quantum REST APIs for my workspace?
  phrasing_ops: 9
  slug: microsoft-quantum-workspaces-api
arazzos:
- description: Look up a job, branch on whether it is still running, cancel it, and confirm cancellation.
  name: Azure Quantum Cancel a Running Job
  slug: microsoft-quantum-cancel-running-job-workflow
- description: List provider statuses in a workspace and branch on availability before selecting a target.
  name: Azure Quantum Discover an Available Target
  slug: microsoft-quantum-discover-available-target-workflow
- description: List workspace quotas, branch on remaining headroom, and stage storage when capacity exists.
  name: Azure Quantum Quota Capacity Check
  slug: microsoft-quantum-quota-capacity-check-workflow
- description: Open a session, submit a job into it, list its jobs, then close the session.
  name: Azure Quantum Session Lifecycle
  slug: microsoft-quantum-session-lifecycle-workflow
- description: Stage input, create a quantum job, poll it to a terminal state, and read the output URI.
  name: Azure Quantum Submit Job and Retrieve Results
  slug: microsoft-quantum-submit-job-poll-results-workflow
- description: Read a workspace, branch on provisioning state, list its keys, and list provider offerings.
  name: Azure Quantum Workspace Bootstrap
  slug: microsoft-quantum-workspace-bootstrap-workflow
artifact_total: 56
collections:
- collection_type: postman
  name: Azure Quantum Workspace Services
  slug: postman-azure-quantum-data-plane-openapi
- collection_type: postman
  name: Azure Quantum Management API
  slug: postman-azure-quantum-resource-manager-openapi
- collection_type: open
  name: Azure Quantum Workspace Services
  slug: open-azure-quantum-data-plane
- collection_type: open
  name: Azure Quantum Management API
  slug: open-azure-quantum-resource-manager
- collection_type: open
  name: Azure Quantum Workspace Services Offerings API
  slug: open-microsoft-quantum-offerings-api
- collection_type: open
  name: Azure Quantum Workspace Services Offerings Operations API
  slug: open-microsoft-quantum-operations-api
- collection_type: open
  name: Azure Quantum Workspace Services Offerings Subscriptions API
  slug: open-microsoft-quantum-subscriptions-api
- collection_type: open
  name: Azure Quantum Workspace Services Offerings SuiteOffers API
  slug: open-microsoft-quantum-suiteoffers-api
- collection_type: open
  name: Azure Quantum Workspace Services Offerings Workspaces API
  slug: open-microsoft-quantum-workspaces-api
common:
- group: design
  href: https://artifacts.apis.io/microsoft-quantum/rules/microsoft-quantum-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-quantum-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-quantum/rules/microsoft-quantum-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-quantum-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-quantum/vocabulary/microsoft-quantum-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-quantum-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/microsoft-quantum/data-model/microsoft-quantum-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-quantum-data-model.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-quantum/changelog/microsoft-quantum-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/microsoft-quantum-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: design
  href: https://artifacts.apis.io/microsoft-quantum/errors/microsoft-quantum-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-quantum-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-quantum/conformance/microsoft-quantum-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-quantum-conformance.yml
- group: other
  href: https://artifacts.apis.io/microsoft-quantum/overlays/microsoft-quantum-offerings-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/microsoft-quantum-offerings-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/microsoft-quantum/llms/microsoft-quantum-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-quantum-llms.txt
- group: auth
  href: https://artifacts.apis.io/microsoft-quantum/well-known/microsoft-quantum-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-quantum-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-quantum/well-known/microsoft-quantum-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-quantum-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-quantum/hosts/microsoft-quantum-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-quantum-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-quantum/vendors/microsoft-quantum-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-quantum-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-quantum/packages/microsoft-quantum-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-quantum-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/en-us
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: auth
  href: https://artifacts.apis.io/microsoft-quantum/security/microsoft-quantum-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/microsoft-quantum-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/
- group: other
  href: https://artifacts.apis.io/microsoft-quantum/capabilities/microsoft-quantum-capability-edges.yml
  title: Microsoft Azure Quantum Business Capability Map
  type: CapabilityMap
  url: capabilities/microsoft-quantum-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-quantum/agentic-access/microsoft-quantum-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-quantum-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-quantum/security/microsoft-quantum-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-quantum-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-quantum/security/microsoft-quantum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-quantum-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-quantum/authentication/microsoft-quantum-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-quantum-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-quantum/scopes/microsoft-quantum-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-quantum-scopes.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/microsoft-azure-quantum/overview
- group: design
  href: https://artifacts.apis.io/microsoft-quantum/arazzo/microsoft-quantum-cancel-running-job-workflow.yml
  title: Azure Quantum Cancel a Running Job
  type: Arazzo
  url: arazzo/microsoft-quantum-cancel-running-job-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-quantum/arazzo/microsoft-quantum-discover-available-target-workflow.yml
  title: Azure Quantum Discover an Available Target
  type: Arazzo
  url: arazzo/microsoft-quantum-discover-available-target-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-quantum/arazzo/microsoft-quantum-quota-capacity-check-workflow.yml
  title: Azure Quantum Quota Capacity Check
  type: Arazzo
  url: arazzo/microsoft-quantum-quota-capacity-check-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-quantum/arazzo/microsoft-quantum-session-lifecycle-workflow.yml
  title: Azure Quantum Session Lifecycle
  type: Arazzo
  url: arazzo/microsoft-quantum-session-lifecycle-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-quantum/arazzo/microsoft-quantum-submit-job-poll-results-workflow.yml
  title: Azure Quantum Submit Job and Retrieve Results
  type: Arazzo
  url: arazzo/microsoft-quantum-submit-job-poll-results-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-quantum/arazzo/microsoft-quantum-workspace-bootstrap-workflow.yml
  title: Azure Quantum Workspace Bootstrap
  type: Arazzo
  url: arazzo/microsoft-quantum-workspace-bootstrap-workflow.yml
- group: start
  title: Microsoft Quantum
  type: Portal
  url: https://quantum.microsoft.com/
- group: start
  title: Azure Quantum Product Page
  type: Portal
  url: https://azure.microsoft.com/en-us/products/quantum
- group: docs
  title: Azure Quantum Documentation
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/quantum/
- group: start
  title: What is Azure Quantum?
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/azure/quantum/overview-azure-quantum
- group: start
  title: Set up the Microsoft Quantum Development Kit
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/azure/quantum/install-overview-qdk
- group: start
  title: Create Your First Q# Program
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/azure/quantum/qsharp-quickstart
- group: docs
  title: Azure Quantum REST API Reference
  type: Documentation
  url: https://learn.microsoft.com/en-us/rest/api/azurequantum/
- group: docs
  title: Quantum Computing Targets List
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/quantum/qc-target-list
- group: other
  title: Provider Global Availability
  type: Regions
  url: https://learn.microsoft.com/en-us/azure/quantum/provider-global-availability
- group: operate
  title: QDK and Azure Quantum Release Notes
  type: ChangeLog
  url: https://learn.microsoft.com/en-us/azure/quantum/release-notes
- group: commercial
  title: Azure Quantum Pricing
  type: Pricing
  url: https://learn.microsoft.com/en-us/azure/quantum/pricing
- group: docs
  title: Understanding Job Costs and Billing
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/quantum/azure-quantum-job-cost-billing
- group: start
  title: Create an Azure Quantum Workspace
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/azure/quantum/how-to-create-workspace
- group: start
  title: Create Workspace in Azure Portal
  type: Signup
  url: https://ms.portal.azure.com/#create/Microsoft.AzureQuantum
- group: start
  title: Azure Free Account
  type: Signup
  url: https://azure.microsoft.com/en-us/free/
- group: start
  title: Free Azure Account for Students
  type: Signup
  url: https://azure.microsoft.com/en-us/free/students/
- group: operate
  title: Azure Status
  type: StatusPage
  url: https://status.azure.com/
- group: auth
  title: Microsoft Trust Center
  type: TrustCenter
  url: https://www.microsoft.com/en-us/trust-center
- group: commercial
  title: Microsoft Terms of Use
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: commercial
  title: Microsoft Privacy Statement
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: company
  title: Microsoft Azure Quantum Blog
  type: Blog
  url: https://cloudblogs.microsoft.com/quantum/
- group: docs
  title: Microsoft Quantum Research
  type: Documentation
  url: https://www.microsoft.com/research/research-area/quantum-computing/
- group: build
  title: Microsoft GitHub Organization
  type: GitHubOrganization
  url: https://github.com/microsoft
- group: build
  title: Azure GitHub Organization
  type: GitHubOrganization
  url: https://github.com/Azure
- group: docs
  title: Quantum Docs Source
  type: Documentation
  url: https://github.com/MicrosoftDocs/quantum-docs
- group: build
  title: Microsoft QDK (Q# Compiler, Resource Estimator, Quantum Katas)
  type: GitHubRepository
  url: https://github.com/microsoft/qdk
- group: build
  title: Q# Language Design Repository
  type: GitHubRepository
  url: https://github.com/microsoft/qsharp-language
- group: build
  title: Q# Compiler (legacy)
  type: GitHubRepository
  url: https://github.com/microsoft/qsharp-compiler
- group: build
  title: Q# Runtime (legacy)
  type: GitHubRepository
  url: https://github.com/microsoft/qsharp-runtime
- group: build
  title: Q# Quantum Libraries
  type: GitHubRepository
  url: https://github.com/microsoft/QuantumLibraries
- group: build
  title: Azure Quantum Python SDK
  type: SDKs
  url: https://github.com/microsoft/azure-quantum-python
- group: build
  title: azure-quantum on PyPI
  type: SDKs
  url: https://pypi.org/project/azure-quantum/
- group: build
  title: qsharp on PyPI
  type: SDKs
  url: https://pypi.org/project/qsharp/
- group: build
  title: Microsoft Quantum Development Kit Samples
  type: CodeExamples
  url: https://github.com/microsoft/Quantum
- group: learn
  title: Quantum Katas (Tutorials)
  type: Courses
  url: https://github.com/microsoft/QuantumKatas
- group: learn
  title: Quantum Curriculum Samples
  type: Courses
  url: https://github.com/microsoft/quantum-curriculum-samples
- group: build
  title: IQ# Jupyter Kernel
  type: Tools
  url: https://github.com/microsoft/iqsharp
- group: build
  title: quantum-viz.js Circuit Renderer
  type: Tools
  url: https://github.com/microsoft/quantum-viz.js
- group: build
  title: QDK Chemistry Toolkit
  type: Tools
  url: https://github.com/microsoft/qdk-chemistry
- group: build
  title: Quantum Computing Libraries (Noncommercial)
  type: Tools
  url: https://github.com/microsoft/Quantum-NC
- group: build
  title: Qubit Modeling Tools
  type: Tools
  url: https://github.com/microsoft/qmt
- group: build
  title: Azure Quantum REST API Specs (Source)
  type: GitHubRepository
  url: https://github.com/Azure/azure-rest-api-specs/tree/main/specification/quantum
- group: docs
  title: Azure CLI Quantum Extension
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/quantum/install-command-line-qdk
- group: learn
  title: Get Started with Azure Quantum (Learn Path)
  type: Training
  url: https://learn.microsoft.com/en-us/training/paths/quantum-computing-fundamentals/
- group: docs
  title: Hybrid Quantum Computing
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/quantum/hybrid-computing-overview
- group: docs
  title: Resource Estimator
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/quantum/intro-to-resource-estimation
- group: start
  title: Run Your First Resource Estimate
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/azure/quantum/quickstart-microsoft-resources-estimator
- group: docs
  title: Q# Language Overview
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/quantum/qsharp-overview
- group: docs
  title: Q# Standard Library Reference
  type: Documentation
  url: https://learn.microsoft.com/en-us/qsharp/api/
- group: docs
  title: IonQ Provider
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/quantum/provider-ionq
- group: docs
  title: Quantinuum Provider
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/quantum/provider-quantinuum
- group: docs
  title: Pasqal Provider
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/quantum/provider-pasqal
- group: docs
  title: Rigetti Provider
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/quantum/provider-rigetti
- group: docs
  title: Copilot in Microsoft Quantum
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/quantum/get-started-azure-quantum
- group: operate
  title: Q&A Forum
  type: Forums
  url: https://learn.microsoft.com/en-us/answers/tags/3/azure-quantum
- group: commercial
  href: https://artifacts.apis.io/microsoft-quantum/plans/microsoft-quantum-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-quantum-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-quantum/rate-limits/microsoft-quantum-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-quantum-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-quantum/finops/microsoft-quantum-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-quantum-finops.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-quantum/terms/microsoft-quantum-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-quantum-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/microsoft-quantum/privacy/microsoft-quantum-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/microsoft-quantum-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/microsoft-quantum/eligibility/microsoft-quantum-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-quantum-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-quantum/ai-preferences/microsoft-quantum-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-quantum-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-quantum/data-license/microsoft-quantum-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-quantum-data-license.yml
created: '2026-05-25T00:00:00.000Z'
description: Microsoft Azure Quantum is Microsoft's cloud quantum computing service — an open, multi-vendor platform that provides access to quantum hardware from IonQ, Quantinuum, Pasqal, and Rigetti alongside Microsoft's own Q# programming language, Quantum Development Kit (QDK), and post-layout fault-tolerant Resource Estimator. The Azure Quantum Workspace REST API exposes jobs, sessions, providers, quotas, items, and storage surfaces; the Microsoft.Quantum ARM provider handles workspace provisioning. The QDK is free and open source, ships as a VS Code extension and Python package, and supports Q#, Qiskit, Cirq, and OpenQASM. Azure Quantum Elements layers in chemistry, materials, and HPC simulation for scientific discovery, with Copilot-assisted workflows on quantum.microsoft.com.
examples:
- key_count: 3
  name: Azure Quantum Provider Status Example
  slug: azure-quantum-provider-status-example
- key_count: 3
  name: Azure Quantum Submit Job Example
  slug: azure-quantum-submit-job-example
features:
- Azure Quantum Workspace — managed cloud control plane for submitting and tracking quantum jobs across multiple hardware providers
- Q# programming language — open-source, hardware-agnostic quantum DSL with a modern Rust-based compiler
- Microsoft Quantum Development Kit (QDK) — free, open-source SDK with VS Code extension, Python package, Jupyter widgets, and language service
- Microsoft Quantum Resource Estimator — fault-tolerant resource estimation with configurable qubit parameters, QEC codes, and error budgets
- Multi-provider hardware access — IonQ (trapped ion, 25–36 qubits), Quantinuum (trapped ion, H2 series 20–32 qubits), Pasqal (neutral atom, 100 qubits), Rigetti (superconducting, 108 qubits)
- Built-in support for Qiskit, Cirq, OpenQASM in addition to Q#
- Sessions API for low-latency hybrid quantum-classical workflows
- Azure Quantum Credits program — USD 500 in free provider credits for new workspaces
- Azure Quantum Elements — chemistry, materials, and HPC simulation stack (Generative Chemistry, Accelerated DFT) integrated with the quantum platform
- Copilot in Microsoft Quantum — AI-assisted Q# code generation and chemistry workflows on quantum.microsoft.com
- Azure CLI `az quantum` extension for workspace and job management from the terminal
- ARM resource manager API for Infrastructure-as-Code provisioning
- Storage SAS URI delegation for direct blob upload of job inputs/outputs
- TypeSpec-defined OpenAPI specs published to Azure/azure-rest-api-specs
- Azure-native integrations (RBAC, Entra ID, Storage, Monitor) and per-region provider availability
finops:
- has_sources: true
  method: derived
  name: Microsoft Azure Quantum Finops
  primary_unit: 1-qubit-gate shot
  service_category: ''
  slug: microsoft-quantum-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/microsoft-quantum.png
json_schemas:
- name: AzureQuantumJob
  property_count: 21
  slug: azure-quantum-job
- name: AzureQuantumProviderStatus
  property_count: 3
  slug: azure-quantum-provider-status
- name: AzureQuantumSession
  property_count: 11
  slug: azure-quantum-session
jsonld:
- class_count: 0
  name: Microsoft Quantum Context
  property_count: 7
  slug: microsoft-quantum-context
layout: provider
modified: '2026-05-25'
name: Microsoft Azure Quantum
nav: Providers
network: true
overview: 'Microsoft Azure Quantum publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Offerings API, Operations API, Subscriptions API, and 5 more. Tagged areas include Quantum, Quantum Computing, Microsoft Azure, Microsoft, and Q#.


  The Microsoft Azure Quantum catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Microsoft Azure Quantum''s developer surface includes changelog, support, authentication, developer portal, documentation, getting-started guide, pricing, and 89 more developer resources.'
plans:
- name: Microsoft Azure Quantum Plans Pricing
  plan_count: 10
  slug: microsoft-quantum-plans-pricing
- name: Microsoft Azure Quantum Price Estimates
  plan_count: 0
  slug: microsoft-quantum-price-estimates
random_paper: 6
rate_limits:
- limit_count: 8
  name: Microsoft Azure Quantum Rate Limits
  slug: microsoft-quantum-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Microsoft Azure Quantum — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: microsoft-quantum-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Microsoft Azure Quantum API Rules
  rule_count: 59
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 8
  slug: microsoft-quantum-rules
scopes:
- name: Microsoft Azure Quantum Scopes
  scope_count: 2
  slug: microsoft-quantum-scopes
  summary_line: 2 scopes · implicit/clientCredentials
score:
  band: exemplar
  composite: 71.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 64.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.29
  coverage:
    artifact_dirs: 42
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 22.0
    contract_quality: 59.3
    developer_ergonomics: 66.3
    discoverability: 76.8
    operational_transparency: 50.0
  previous_composite: 71.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 80.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/microsoft-quantum/microsoft-quantum-2026-06-20T185529.png
security:
- kind: authentication
  name: Microsoft Azure Quantum Authentication
  slug: microsoft-quantum-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Microsoft Azure Quantum Domain Security
  slug: microsoft-quantum-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Microsoft Azure Quantum Vulnerability Disclosure
  slug: microsoft-quantum-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Microsoft Azure Quantum Trust Center
  slug: microsoft-quantum-trust-center
  summary_line: GDPR
slug: microsoft-quantum
tags:
- Quantum
- Quantum Computing
- Microsoft Azure
- Microsoft
- Q#
- QDK
- Resource Estimation
- IonQ
- Quantinuum
- Pasqal
- Rigetti
- Hybrid Quantum
- Fault Tolerance
website: https://www.microsoft.com/
---
