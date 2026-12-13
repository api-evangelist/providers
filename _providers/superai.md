---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-12'
api_count: 1
apis:
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: Authentication operations for user authentication, authorization, and session management. Authentication endpoints handle user identity verification, token generation, and access control throughout th
  name: Super.ai Auth API
  slug: superai-auth-api
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: File download operations for retrieving files from gs:// storage URIs. When Super.AI Flows processes documents, task outputs often include file references as `gs://` URIs pointing to Google Cloud Stor
  name: Super.ai Files API
  slug: superai-files-api
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: Flow execution operations for running and monitoring workflows. Flow executions represent runtime instances of flows. When you execute a flow, a new flow execution is created with its own unique ID, s
  name: Super.ai Flow Executions API
  slug: superai-flow-executions-api
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: Flow management operations for defining and organizing workflows. Flows represent workflow definitions with tasks, dependencies, and execution logic. They serve as reusable templates that can be execu
  name: Super.ai Flows API
  slug: superai-flows-api
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: Human review task operations for creating and managing human-in-the-loop review workflows.
  name: Super.ai Human Review Tasks API
  slug: superai-human-review-tasks-api
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: 'Integration operations for connecting flows to external services and platforms. Integrations enable your workflows to interact with third-party services, databases, storage systems, and communication '
  name: Super.ai Integrations API
  slug: superai-integrations-api
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: 'Model operations for querying available AI models and their configurations. Model endpoints provide information about the AI models available through the platform. These endpoints enable discovery of '
  name: Super.ai Models API
  slug: superai-models-api
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: Organization operations for viewing credit balance and organization-scoped information.
  name: Super.ai Organizations API
  slug: superai-organizations-api
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: Plugin operations for managing integration plugin instances, OAuth flows, and webhooks.
  name: Super.ai Plugins API
  slug: superai-plugins-api
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: User profile operations for viewing and updating account information. Profile endpoints allow authenticated users to view and update their own account information and preferences. These endpoints oper
  name: Super.ai Profile API
  slug: superai-profile-api
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: Service account operations for managing programmatic API access credentials.
  name: Super.ai Service Accounts API
  slug: superai-service-accounts-api
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: Single Sign-On operations for configuring SAML-based SSO authentication.
  name: Super.ai SSO API
  slug: superai-sso-api
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: Task data operations for flow validation, schema discovery, and dynamic configuration. The task-data endpoint analyzes flow definitions to extract task output schemas, dynamic configuration options, a
  name: Super.ai Task Data API
  slug: superai-task-data-api
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: Task execution operations for tracking individual task runs within flow executions. Task executions represent individual task runs within a flow execution. Each task in a flow execution has its own ta
  name: Super.ai Task Executions API
  slug: superai-task-executions-api
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: Task executor operations for discovering available task types and their capabilities. Task executors define the available task types that can be used in flow definitions. Each executor specifies its i
  name: Super.ai Task Executors API
  slug: superai-task-executors-api
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: 'Task output operations for storing and retrieving task execution results. Task outputs store the results produced by task executions in a structured, queryable format. While task executions track the '
  name: Super.ai Task Outputs API
  slug: superai-task-outputs-api
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: Task tag operations for categorizing and organizing tasks with metadata. Task tags provide metadata and categorization for tasks within flow executions. Tags enable flexible organization, filtering, a
  name: Super.ai Task Tags API
  slug: superai-task-tags-api
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: Push data from external systems to a flow execution's waiting 'Wait for Webhook' task. A 2xx acknowledgment means the data is durably stored; identical redeliveries are idempotent.
  name: Super.ai Webhook Data API
  slug: superai-webhook-data-api
- baseURL: https://flows.super.ai/api
  baseurl_source: declared
  description: The worker-groups API from Super.ai — 3 operation(s) for worker-groups.
  name: Super.ai Worker Groups API
  slug: superai-worker-groups-api
artifact_total: 46
asyncapis:
- description: ''
  name: Superai Flows Webhooks
  slug: superai-flows-webhooks
collections:
- collection_type: open
  name: SuperAI Flow Platform auth API
  slug: open-superai-auth-api
- collection_type: open
  name: SuperAI Flow Platform auth files API
  slug: open-superai-files-api
- collection_type: open
  name: SuperAI Flow Platform auth flow-executions API
  slug: open-superai-flow-executions-api
- collection_type: open
  name: SuperAI Flow Platform auth flows API
  slug: open-superai-flows-api
- collection_type: open
  name: SuperAI Flow Platform auth integrations API
  slug: open-superai-integrations-api
- collection_type: open
  name: SuperAI Flow Platform auth models API
  slug: open-superai-models-api
- collection_type: open
  name: SuperAI Flow Platform auth organizations API
  slug: open-superai-organizations-api
- collection_type: open
  name: SuperAI Flow Platform auth plugins API
  slug: open-superai-plugins-api
- collection_type: open
  name: SuperAI Flow Platform auth profile API
  slug: open-superai-profile-api
- collection_type: open
  name: SuperAI Flow Platform auth service-accounts API
  slug: open-superai-service-accounts-api
- collection_type: open
  name: SuperAI Flow Platform auth sso API
  slug: open-superai-sso-api
- collection_type: open
  name: SuperAI Flow Platform auth task-data API
  slug: open-superai-task-data-api
- collection_type: open
  name: SuperAI Flow Platform auth task-executions API
  slug: open-superai-task-executions-api
- collection_type: open
  name: SuperAI Flow Platform auth task-executors API
  slug: open-superai-task-executors-api
- collection_type: open
  name: SuperAI Flow Platform auth task-outputs API
  slug: open-superai-task-outputs-api
- collection_type: open
  name: SuperAI Flow Platform auth task-tags API
  slug: open-superai-task-tags-api
- collection_type: open
  name: SuperAI Flow Platform auth webhook-data API
  slug: open-superai-webhook-data-api
- collection_type: open
  name: SuperAI Flow Platform auth worker-groups API
  slug: open-superai-worker-groups-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://super.ai/feed.xml
- group: other
  href: https://artifacts.apis.io/superai/capabilities/superai-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/superai-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.super.ai/
- group: auth
  href: https://artifacts.apis.io/superai/security/superai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/superai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/superai/security/superai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superai-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.flows.super.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.flows.super.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.flows.super.ai/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.flows.super.ai/quickstart
- group: company
  title: ''
  type: Blog
  url: https://super.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://super.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://flows.super.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://super.ai/terms_of_service.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://super.ai/trust/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mysuperai
- group: operate
  title: ''
  type: StatusPage
  url: https://status.super.ai
- group: auth
  title: ''
  type: Security
  url: https://super.ai/trust/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://super.ai/trust
- group: auth
  title: ''
  type: Compliance
  url: https://super.ai/trust/compliance
- group: build
  href: https://artifacts.apis.io/superai/packages/superai-packages.yml
  title: ''
  type: Packages
  url: packages/superai-packages.yml
- group: build
  href: https://artifacts.apis.io/superai/packages/superai-packages.yml
  title: ''
  type: SDKs
  url: packages/superai-packages.yml
- group: build
  href: https://artifacts.apis.io/superai/cli/superai-cli.yml
  title: ''
  type: CLI
  url: cli/superai-cli.yml
- group: agent
  href: https://artifacts.apis.io/superai/well-known/superai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/superai-well-known.yml
- group: auth
  href: https://artifacts.apis.io/superai/well-known/superai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/superai-security.txt
- group: agent
  href: https://artifacts.apis.io/superai/llms/superai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/superai-llms.txt
- group: agent
  href: https://artifacts.apis.io/superai/mcp/superai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/superai-mcp.yml
- group: other
  href: https://artifacts.apis.io/superai/overlays/superai-flows-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/superai-flows-overlay.yaml
- group: design
  href: https://artifacts.apis.io/superai/conformance/superai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/superai-conformance.yml
- group: design
  href: https://artifacts.apis.io/superai/errors/superai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/superai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/superai/lifecycle/superai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/superai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/superai/conventions/superai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/superai-conventions.yml
- group: design
  href: https://artifacts.apis.io/superai/data-model/superai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/superai-data-model.yml
- group: design
  href: https://artifacts.apis.io/superai/asyncapi/superai-flows-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/superai-flows-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/superai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/superai/terms/superai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/superai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/superai/privacy/superai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/superai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/superai/compliance/superai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/superai-compliance.yml
- group: other
  href: https://artifacts.apis.io/superai/eligibility/superai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/superai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/superai/data-license/superai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/superai-data-license.yml
created: '2026-07-17'
description: 'super.AI is an intelligent document processing (IDP) platform that automates the extraction and processing of complex, multi-page documents such as invoices, contracts, and bills of lading, improving accuracy as users correct its output. Its developer product, SuperAI Flows, is a workflow orchestration platform for building durable, AI-powered automations through a simple REST API: design flows that orchestrate AI models, data processing, human-review tasks, and business logic, then run them synchronously via polling or asynchronously via webhooks. The API covers flows, flow executions, task executions and outputs, human review, integrations (email, storage, databases), files, models, service accounts, SSO, and organization management, with JWT bearer and service-account API-key authentication. super.AI serves financial services, insurance, logistics, shared services, and testing/inspection/certification.'
image: https://super.ai/superai-logo.webp
layout: provider
modified: '2026-10-06'
name: Super.ai
nav: Providers
network: true
overview: 'Super.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Auth API, Files API, Flow Executions API, and 16 more. Tagged areas include Company, Ai Enterprise Software, Intelligent Document Processing, Document Processing, and Workflow Orchestration.


  The Super.ai catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Super.ai''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, CLI, and 32 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Super.ai API Rules
  rule_count: 55
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 13
  slug: superai-rules
score:
  band: strong
  composite: 61.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.64
      facet: regulatory
      mean: 15.1
      score: 32.7
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 52.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.89
  coverage:
    artifact_dirs: 34
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 59.7
    developer_ergonomics: 69.2
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 61.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.7
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 72.2
screenshot: https://apis.io/screenshots/superai/superai-2026-08-17T082158.png
security:
- kind: authentication
  name: Super.ai Authentication
  slug: superai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Super.ai Domain Security
  slug: superai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Super.ai Vulnerability Disclosure
  slug: superai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Super.ai Trust Center
  slug: superai-trust-center
  summary_line: SOC 2, GDPR
skill_count: 3
skills:
- name: Handle a human review task
  slug: superai-human-review
- name: Provision a service account and API key
  slug: superai-provision-service-account
- name: Run a document workflow and retrieve results
  slug: superai-run-document-workflow
slug: superai
tags:
- Company
- Ai Enterprise Software
- Intelligent Document Processing
- Document Processing
- Workflow Orchestration
- Automation
- Human-in-the-loop
- Artificial Intelligence
- REST API
website: https://www.super.ai/
---
