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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 85
  human_in_the_loop: 0
  name: Coval Agentic Access
  operation_count: 151
  slug: coval-agentic-access
  summary_line: 151 operations · 85 acting
api_count: 20
apis:
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: CRUD operations for AI agent configurations
  name: Coval Agents API
  slug: coval-agents-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: Manage API keys for your organization
  name: Coval API Keys API
  slug: coval-api-keys-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: Upload audio for evaluation and access conversation audio files
  name: Coval Audio API
  slug: coval-audio-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: Submit and manage real-world conversation monitoring evaluations
  name: Coval Conversations API
  slug: coval-conversations-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: Dashboard CRUD operations
  name: Coval Dashboards API
  slug: coval-dashboards-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: Retrieve metric computation results for simulations
  name: Coval Metric Outputs API
  slug: coval-metric-outputs-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: CRUD operations for custom evaluation metrics
  name: Coval Metrics API
  slug: coval-metrics-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: Monitor evaluation event history
  name: Coval Monitor Events API
  slug: coval-monitor-events-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: CRUD operations for monitor definitions
  name: Coval Monitors API
  slug: coval-monitors-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: CRUD operations for agent configuration mutations
  name: Coval Mutations API
  slug: coval-mutations-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: Organization-level configuration for conversation metrics — the default and conditional metrics run on conversations.
  name: Coval Organization Conversations Config API
  slug: coval-organization-conversations-config-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: Persona CRUD operations
  name: Coval Personas API
  slug: coval-personas-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: CRUD operations for saved multi-run reports
  name: Coval Reports API
  slug: coval-reports-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: Annotation CRUD operations
  name: Coval Review Annotations API
  slug: coval-review-annotations-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: Project CRUD operations
  name: Coval Review Projects API
  slug: coval-review-projects-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: CRUD operations for reusable run configurations
  name: Coval Run Templates API
  slug: coval-run-templates-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: Launch and manage simulation runs
  name: Coval Runs API
  slug: coval-runs-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: CRUD operations for scheduled evaluations
  name: Coval Scheduled Runs API
  slug: coval-scheduled-runs-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: Launch and manage individual simulation executions
  name: Coval Simulations API
  slug: coval-simulations-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: CRUD operations for resource tags
  name: Coval Tags API
  slug: coval-tags-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: Operations for managing test cases
  name: Coval Test Cases API
  slug: coval-test-cases-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: Operations for managing test sets
  name: Coval Test Sets API
  slug: coval-test-sets-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: OTLP trace ingestion for simulations and monitoring conversations.
  name: Coval Traces API
  slug: coval-traces-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: CRUD operations for event webhooks
  name: Coval Webhooks API
  slug: coval-webhooks-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: Dashboard widget CRUD operations
  name: Coval Widgets API
  slug: coval-widgets-api
artifact_total: 86
asyncapis:
- description: ''
  name: Coval Webhooks
  slug: coval-webhooks
collections:
- collection_type: postman
  name: Coval Agents API
  slug: postman-coval-agents-api
- collection_type: postman
  name: Coval Agents API Keys API
  slug: postman-coval-api-keys-api
- collection_type: postman
  name: Coval Agents Audio API
  slug: postman-coval-audio-api
- collection_type: postman
  name: Coval Agents Conversations API
  slug: postman-coval-conversations-api
- collection_type: postman
  name: Coval Agents Dashboards API
  slug: postman-coval-dashboards-api
- collection_type: postman
  name: Coval Agents Metric Outputs API
  slug: postman-coval-metric-outputs-api
- collection_type: postman
  name: Coval Agents Metrics API
  slug: postman-coval-metrics-api
- collection_type: postman
  name: Coval Agents Monitor Events API
  slug: postman-coval-monitor-events-api
- collection_type: postman
  name: Coval Agents Monitors API
  slug: postman-coval-monitors-api
- collection_type: postman
  name: Coval Agents Mutations API
  slug: postman-coval-mutations-api
- collection_type: postman
  name: Coval Agents Organization Conversations Config API
  slug: postman-coval-organization-conversations-config-api
- collection_type: postman
  name: Coval Agents Personas API
  slug: postman-coval-personas-api
- collection_type: postman
  name: Coval Agents Reports API
  slug: postman-coval-reports-api
- collection_type: postman
  name: Coval Agents Review Annotations API
  slug: postman-coval-review-annotations-api
- collection_type: postman
  name: Coval Agents Review Projects API
  slug: postman-coval-review-projects-api
- collection_type: postman
  name: Coval Agents Run Templates API
  slug: postman-coval-run-templates-api
- collection_type: postman
  name: Coval Agents Runs API
  slug: postman-coval-runs-api
- collection_type: postman
  name: Coval Agents Scheduled Runs API
  slug: postman-coval-scheduled-runs-api
- collection_type: postman
  name: Coval Agents Simulations API
  slug: postman-coval-simulations-api
- collection_type: postman
  name: Coval Agents Tags API
  slug: postman-coval-tags-api
- collection_type: postman
  name: Coval Agents Test Cases API
  slug: postman-coval-test-cases-api
- collection_type: postman
  name: Coval Agents Test Sets API
  slug: postman-coval-test-sets-api
- collection_type: postman
  name: Coval Agents Traces API
  slug: postman-coval-traces-api
- collection_type: postman
  name: Coval Agents Webhooks API
  slug: postman-coval-webhooks-api
- collection_type: postman
  name: Coval Agents Widgets API
  slug: postman-coval-widgets-api
- collection_type: open
  name: Coval Agents API
  slug: open-coval-agents-api
- collection_type: open
  name: Coval Agents API Keys API
  slug: open-coval-api-keys-api
- collection_type: open
  name: Coval Agents Audio API
  slug: open-coval-audio-api
- collection_type: open
  name: Coval Agents Conversations API
  slug: open-coval-conversations-api
- collection_type: open
  name: Coval Agents Dashboards API
  slug: open-coval-dashboards-api
- collection_type: open
  name: Coval Agents Metric Outputs API
  slug: open-coval-metric-outputs-api
- collection_type: open
  name: Coval Agents Metrics API
  slug: open-coval-metrics-api
- collection_type: open
  name: Coval Agents Monitor Events API
  slug: open-coval-monitor-events-api
- collection_type: open
  name: Coval Agents Monitors API
  slug: open-coval-monitors-api
- collection_type: open
  name: Coval Agents Mutations API
  slug: open-coval-mutations-api
- collection_type: open
  name: Coval Agents Organization Conversations Config API
  slug: open-coval-organization-conversations-config-api
- collection_type: open
  name: Coval Agents Personas API
  slug: open-coval-personas-api
- collection_type: open
  name: Coval Agents Reports API
  slug: open-coval-reports-api
- collection_type: open
  name: Coval Agents Run Templates API
  slug: open-coval-run-templates-api
- collection_type: open
  name: Coval Agents Runs API
  slug: open-coval-runs-api
- collection_type: open
  name: Coval Agents Scheduled Runs API
  slug: open-coval-scheduled-runs-api
- collection_type: open
  name: Coval Agents Simulations API
  slug: open-coval-simulations-api
- collection_type: open
  name: Coval Agents Tags API
  slug: open-coval-tags-api
- collection_type: open
  name: Coval Agents Test Cases API
  slug: open-coval-test-cases-api
- collection_type: open
  name: Coval Agents Test Sets API
  slug: open-coval-test-sets-api
- collection_type: open
  name: Coval Agents Traces API
  slug: open-coval-traces-api
- collection_type: open
  name: Coval Agents Webhooks API
  slug: open-coval-webhooks-api
- collection_type: open
  name: Coval Agents Widgets API
  slug: open-coval-widgets-api
common:
- group: commercial
  href: https://artifacts.apis.io/coval/plans/coval-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coval-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/coval/capabilities/coval-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/coval-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://coval.ai
- group: other
  href: https://artifacts.apis.io/coval/overlays/coval-agents-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coval-agents-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/coval/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.coval.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.coval.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.coval.ai/api-reference/v1/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.coval.ai/cli/overview
- group: company
  title: ''
  type: Blog
  url: https://www.coval.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.coval.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.coval.dev/login
- group: start
  title: ''
  type: Login
  url: https://app.coval.dev/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coval.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coval.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://forms.gle/frTn8eCHkcTfw67p8
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coval-ai
- group: operate
  title: ''
  type: StatusPage
  url: https://status.coval.dev
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.coval.ai/changelog
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.oneleet.com/coval
- group: auth
  title: ''
  type: Compliance
  url: https://trust.oneleet.com/coval
- group: auth
  href: https://artifacts.apis.io/coval/authentication/coval-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coval-authentication.yml
- group: auth
  href: https://artifacts.apis.io/coval/security/coval-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coval-domain-security.yml
- group: build
  href: https://artifacts.apis.io/coval/packages/coval-packages.yml
  title: ''
  type: Packages
  url: packages/coval-packages.yml
- group: build
  href: https://artifacts.apis.io/coval/packages/coval-packages.yml
  title: ''
  type: SDKs
  url: packages/coval-packages.yml
- group: build
  href: https://artifacts.apis.io/coval/cli/coval-cli.yml
  title: ''
  type: CLI
  url: cli/coval-cli.yml
- group: agent
  href: https://artifacts.apis.io/coval/mcp/coval-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coval-mcp.yml
- group: agent
  href: https://artifacts.apis.io/coval/llms/coval-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coval-llms.txt
- group: agent
  href: https://artifacts.apis.io/coval/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/coval/agentic-access/coval-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coval-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/coval/conventions/coval-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coval-conventions.yml
- group: design
  href: https://artifacts.apis.io/coval/errors/coval-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coval-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coval/lifecycle/coval-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coval-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coval/conformance/coval-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coval-conformance.yml
- group: design
  href: https://artifacts.apis.io/coval/data-model/coval-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coval-data-model.yml
- group: design
  href: https://artifacts.apis.io/coval/asyncapi/coval-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/coval-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/coval/terms/coval-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coval-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coval/privacy/coval-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coval-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coval/compliance/coval-compliance.yml
  title: ''
  type: Attestations
  url: compliance/coval-compliance.yml
- group: other
  href: https://artifacts.apis.io/coval/eligibility/coval-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coval-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coval/ai-preferences/coval-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coval-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/coval/data-license/coval-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coval-data-license.yml
created: '2026-07-17'
description: Coval is the deployment-readiness platform for voice and chat AI agents. Teams simulate thousands of realistic conversation scenarios before launch, monitor real production calls, and improve reliability with metrics and human review. Coval supports inbound/outbound voice, standard chat, chat over WebSocket, chat A2A (JSON-RPC), voice-to-voice models (OpenAI Realtime, Gemini Live), SMS, Pipecat, and LiveKit agents. Its v1 REST API, TypeScript and Python SDKs, Homebrew CLI, and hosted MCP server let developers connect agents, define personas and test sets, launch simulation runs, ingest production conversations and OpenTelemetry traces, define deterministic/statistical/ML/LLM-judge metrics, and route critical calls to human reviewers. Coval is backed by General Catalyst and is SOC 2 Type II, GDPR, and HIPAA compliant.
finops:
- has_sources: true
  method: derived
  name: Coval Finops
  primary_unit: subscription
  service_category: ''
  slug: coval-finops
  template: false
image: https://www.coval.ai/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.coval.dev over HTTP; 18 tools listed.
  name: Coval MCP Server
  slug: coval
modified: '2026-09-16'
name: Coval
nav: Providers
network: true
overview: 'Coval publishes 20 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Agents API, API Keys API, Audio API, and 22 more. Tagged areas include Company, AI Agents, Voice AI, Testing, and Evaluation.


  The Coval catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Coval''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 35 more developer resources.'
plans:
- name: Coval Plans Pricing
  plan_count: 3
  slug: coval-plans-pricing
- name: Coval Price Estimates
  plan_count: 0
  slug: coval-price-estimates
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Coval API Rules
  rule_count: 72
  severity_counts:
    error: 54
    hint: 0
    info: 3
    warn: 15
  slug: coval-rules
score:
  band: strong
  composite: 61.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 17.9
      score: 17.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.03
  coverage:
    artifact_dirs: 44
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 64.7
    developer_ergonomics: 74.4
    discoverability: 80.0
    operational_transparency: 40.5
  previous_composite: 61.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 25
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/coval/coval-2026-07-25T210531.png
security:
- kind: authentication
  name: Coval Authentication
  slug: coval-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Coval Domain Security
  slug: coval-domain-security
  summary_line: TLSv1.2 · DMARC
- kind: trust-center
  name: Coval Trust Center
  slug: coval-trust-center
  summary_line: SOC 2 Type II, GDPR, HIPAA
skill_count: 3
skills:
- name: Create a Coval metric and evaluate
  slug: coval-create-metric-and-evaluate
- name: Launch a Coval simulation run
  slug: coval-launch-simulation-run
- name: Monitor production conversations in Coval
  slug: coval-monitor-production
slug: coval
tags:
- Company
- AI Agents
- Voice AI
- Testing
- Evaluation
- Simulation
- Observability
- Conversational AI
- LLM
- Quality Assurance
website: https://coval.ai
---
