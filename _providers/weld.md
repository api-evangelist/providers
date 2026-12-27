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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 1
  name: Weld Agentic Access
  operation_count: 65
  slug: weld-agentic-access
  summary_line: 65 operations · 32 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://connect.weld.app
  baseurl_source: declared
  description: The Connection Bridge API from Weld — 1 operation(s) for connection bridge.
  name: Weld Connection Bridge API
  phrasing_intents:
  - id: ConnectionBridgeOpenApiController_listConnectionBridges
    intent: List active connection bridges
    question: Which short-lived connection bridges are active on my account?
  - id: ConnectionBridgeOpenApiController_createConnectionBridge
    intent: Create a connection bridge
    question: How do I start a connection authentication flow with a redirect URI?
  phrasing_ops: 2
  slug: weld-connection-bridge-api
- baseURL: https://connect.weld.app
  baseurl_source: declared
  description: The Connections API from Weld — 3 operation(s) for connections.
  name: Weld Connections API
  phrasing_intents:
  - id: ConnectionsOpenApiController_getEltSettings
    intent: Get ELT settings for a connection
    question: What settings does a connection need to create an ELT sync?
  - id: ConnectionsOpenApiController_listConnections
    intent: List connections
    question: Which connections exist in my Weld account?
  - id: ConnectionsOpenApiController_deleteConnection
    intent: Delete a connection
    question: How do I delete a connection I no longer use?
  phrasing_ops: 3
  slug: weld-connections-api
- baseURL: https://connect.weld.app
  baseurl_source: declared
  description: The Custom Reports API from Weld — 1 operation(s) for custom reports.
  name: Weld Custom Reports API
  phrasing_intents:
  - id: CustomReportsOpenApiController_createCustomReports
    intent: Create custom reports for syncs
    question: How do I create a custom report for Google Ads or Shopify?
  phrasing_ops: 1
  slug: weld-custom-reports-api
- baseURL: https://connect.weld.app
  baseurl_source: declared
  description: The ELT Stream Runs API from Weld — 2 operation(s) for elt stream runs.
  name: Weld ELT Stream Runs API
  phrasing_intents:
  - id: EltStreamRunsOpenApiController_getEltStreamRun
    intent: Get an ELT stream run
    question: How do I see the details of one ELT stream run?
  - id: EltStreamRunsOpenApiController_getEltStreamRuns
    intent: List ELT stream runs
    question: Which ELT runs have run on a stream in the last three months?
  phrasing_ops: 2
  slug: weld-elt-stream-runs-api
- baseURL: https://connect.weld.app
  baseurl_source: declared
  description: The ELT Streams API from Weld — 5 operation(s) for elt streams.
  name: Weld ELT Streams API
  phrasing_intents:
  - id: EltStreamsOpenApiController_getEltStreams
    intent: List ELT streams
    question: Which ELT streams exist in my Weld account?
  - id: EltStreamsOpenApiController_getEltStream
    intent: Get an ELT stream
    question: What are the details of a specific ELT stream?
  - id: EltStreamsOpenApiController_deleteEltStream
    intent: Delete an ELT stream
    question: How do I delete an ELT stream I no longer need?
  - id: EltStreamsOpenApiController_requestRun
    intent: Run an ELT stream now
    question: Can I trigger an ELT stream to run immediately?
  - id: EltStreamsOpenApiController_requestFullRefresh
    intent: Mark the next run as a full refresh
    question: How do I force an ELT stream to sync everything from scratch?
  - id: EltStreamsOpenApiController_cancelFullRefresh
    intent: Cancel a pending full refresh
    question: Can I stop a full refresh that's been requested but not yet run?
  phrasing_ops: 6
  slug: weld-elt-streams-api
- baseURL: https://connect.weld.app
  baseurl_source: declared
  description: The ELT Syncs API from Weld — 8 operation(s) for elt syncs.
  name: Weld ELT Syncs API
  phrasing_intents:
  - id: EltSyncsOpenApiController_enableEltSync
    intent: Enable an ELT sync
    question: How do I start an ELT sync running on its schedule?
  - id: EltSyncsOpenApiController_disableEltSync
    intent: Disable an ELT sync
    question: How do I stop an ELT sync from running on its schedule?
  - id: EltSyncsOpenApiController_getEltSyncs
    intent: List ELT syncs
    question: Which ELT syncs exist in my Weld account?
  - id: EltSyncsOpenApiController_createEltSync
    intent: Create an ELT sync
    question: How do I set up a new ELT sync to copy data from a source connection?
  - id: EltSyncsOpenApiController_updateEltSync
    intent: Update an ELT sync
    question: How do I change the schedule of an existing ELT sync?
  - id: EltSyncsOpenApiController_getEltSync
    intent: Get an ELT sync
    question: What settings does a particular ELT sync have?
  - id: EltSyncsOpenApiController_deleteEltSync
    intent: Delete an ELT sync
    question: How do I delete an ELT sync and its source streams?
  - id: EltSyncsOpenApiController_attachOrchestration
    intent: Attach an ELT sync to an orchestration
    question: How do I make an ELT sync run as part of an orchestration workflow?
  phrasing_ops: 12
  slug: weld-elt-syncs-api
- baseURL: https://connect.weld.app
  baseurl_source: declared
  description: The Integrations API from Weld — 1 operation(s) for integrations.
  name: Weld Integrations API
  phrasing_intents:
  - id: IntegrationsOpenApiController_getIntegrations
    intent: List integrations available to the account
    question: Which integrations can I use on my Weld plan?
  phrasing_ops: 1
  slug: weld-integrations-api
- baseURL: https://connect.weld.app
  baseurl_source: declared
  description: The Orchestration Runs API from Weld — 2 operation(s) for orchestration runs.
  name: Weld Orchestration Runs API
  phrasing_intents:
  - id: OrchestrationRunsOpenApiController_getOrchestrationRuns
    intent: List orchestration runs
    question: Which orchestration runs have been run, most recent first?
  - id: OrchestrationRunsOpenApiController_getOrchestrationRun
    intent: Get an orchestration run
    question: What is the status of a specific orchestration run?
  phrasing_ops: 2
  slug: weld-orchestration-runs-api
- baseURL: https://connect.weld.app
  baseurl_source: declared
  description: The Orchestrations API from Weld — 3 operation(s) for orchestrations.
  name: Weld Orchestrations API
  phrasing_intents:
  - id: OrchestrationsOpenApiController_getOrchestrations
    intent: List sync orchestrations
    question: Which sync orchestrations are configured in Weld?
  - id: OrchestrationsOpenApiController_getOrchestration
    intent: Get a sync orchestration
    question: What does one orchestration do and how is it configured?
  - id: OrchestrationsOpenApiController_requestRun
    intent: Run a sync orchestration now
    question: Can I trigger a sync orchestration to run immediately?
  phrasing_ops: 3
  slug: weld-orchestrations-api
- baseURL: https://connect.weld.app
  baseurl_source: declared
  description: The Reverse ETL Failed Records API from Weld — 4 operation(s) for reverse etl failed records.
  name: Weld Reverse ETL Failed Records API
  phrasing_intents:
  - id: ReverseEtlFailedRecordsOpenApiController_getReverseEtlSyncFailedRecordErrors
    intent: List failed records in a reverse ETL sync
    question: Which records failed in a reverse ETL sync and why?
  - id: ReverseEtlFailedRecordsOpenApiController_getReverseEtlSyncFailedRecordCount
    intent: Count failed records in a reverse ETL sync
    question: How many records failed in a reverse ETL sync?
  - id: ReverseEtlFailedRecordsOpenApiController_retryReverseEtlSyncFailedRecords
    intent: Retry specific failed records in a reverse ETL sync
    question: Can I retry just a few failed records in a reverse ETL sync?
  - id: ReverseEtlFailedRecordsOpenApiController_retryAllReverseEtlSyncFailedRecords
    intent: Retry every failed record in a sync
    question: How do I retry every failed record in a Reverse ETL sync at once?
  phrasing_ops: 4
  slug: weld-reverse-etl-failed-records-api
- baseURL: https://connect.weld.app
  baseurl_source: declared
  description: The Reverse ETL Sync Runs API from Weld — 2 operation(s) for reverse etl sync runs.
  name: Weld Reverse ETL Sync Runs API
  phrasing_intents:
  - id: ReverseEtlSyncRunsOpenApiController_getReverseEtlSyncRun
    intent: Get a Reverse ETL sync run
    question: How do I see the details of one Reverse ETL sync run?
  - id: ReverseEtlSyncRunsOpenApiController_getReverseEtlSyncRuns
    intent: List runs of a Reverse ETL sync
    question: What runs have happened for a Reverse ETL sync?
  phrasing_ops: 2
  slug: weld-reverse-etl-sync-runs-api
- baseURL: https://connect.weld.app
  baseurl_source: declared
  description: The Reverse ETL Syncs API from Weld — 9 operation(s) for reverse etl syncs.
  name: Weld Reverse ETL Syncs API
  phrasing_intents:
  - id: ReverseEtlSyncsOpenApiController_getReverseEtlSyncs
    intent: List Reverse ETL syncs
    question: Which Reverse ETL syncs are writing from my source transforms to destinations?
  - id: ReverseEtlSyncsOpenApiController_createReverseEtlSync
    intent: Create a Reverse ETL sync
    question: How do I push data from a source transform to a destination connection?
  - id: ReverseEtlSyncsOpenApiController_getReverseEtlDestinationSchema
    intent: See destination properties for a sync
    question: What fields can I map from my source to a destination object type?
  - id: ReverseEtlSyncsOpenApiController_getReverseEtlAvailableOperations
    intent: List sync write operations for a connection
    question: Which write operations (upsert, merge, insert) does my destination support?
  - id: ReverseEtlSyncsOpenApiController_getReverseEtlObjectTypes
    intent: List object types a destination supports
    question: Which objects (Contact, Company) can I sync to a destination connection?
  - id: ReverseEtlSyncsOpenApiController_getReverseEtlSettingsSchema
    intent: Get a connection's sync settings schema
    question: What settings does a Reverse ETL sync need for a destination connection?
  - id: ReverseEtlSyncsOpenApiController_getReverseEtlSync
    intent: Get a Reverse ETL sync
    question: What source, destination and schedule does a specific Reverse ETL sync use?
  - id: ReverseEtlSyncsOpenApiController_updateReverseEtlSync
    intent: Update a Reverse ETL sync
    question: How do I change the schedule of a Reverse ETL sync?
  phrasing_ops: 12
  slug: weld-reverse-etl-syncs-api
- baseURL: https://connect.weld.app
  baseurl_source: declared
  description: The Transforms API from Weld — 11 operation(s) for transforms.
  name: Weld Transforms API
  phrasing_intents:
  - id: TransformOpenApiController_listTransforms
    intent: List SQL transforms
    question: Which SQL transforms have I built in Weld?
  - id: TransformOpenApiController_createTransform
    intent: Create a SQL transform
    question: How do I create a new SQL transform from a template?
  - id: TransformOpenApiController_getAvailableReferences
    intent: List SQL template references
    question: What raw views and published transforms can I reference in a SQL template?
  - id: TransformOpenApiController_getTransform
    intent: Get a SQL transform
    question: What SQL template and settings does a specific transform use?
  - id: TransformOpenApiController_updateTransform
    intent: Update a SQL transform
    question: Can I change the SQL template of an existing transform?
  - id: TransformOpenApiController_deleteTransform
    intent: Delete a SQL transform
    question: How do I delete a SQL transform I no longer need?
  - id: TransformOpenApiController_getTransformSchema
    intent: Get a transform's columns
    question: Which columns does a transform produce for Reverse ETL mappings?
  - id: TransformOpenApiController_attachOrchestration
    intent: Attach a transform to an orchestration
    question: How do I make a transform run as part of an orchestration workflow?
  phrasing_ops: 15
  slug: weld-transforms-api
artifact_total: 38
collections:
- collection_type: open
  name: Weld REST Connection Bridge API
  slug: open-weld-connection-bridge-api
- collection_type: open
  name: Weld REST Connection Bridge Connections API
  slug: open-weld-connections-api
- collection_type: open
  name: Weld REST Connection Bridge Custom Reports API
  slug: open-weld-custom-reports-api
- collection_type: open
  name: Weld REST Connection Bridge ELT Stream Runs API
  slug: open-weld-elt-stream-runs-api
- collection_type: open
  name: Weld REST Connection Bridge ELT Streams API
  slug: open-weld-elt-streams-api
- collection_type: open
  name: Weld REST Connection Bridge ELT Syncs API
  slug: open-weld-elt-syncs-api
- collection_type: open
  name: Weld REST Connection Bridge Integrations API
  slug: open-weld-integrations-api
- collection_type: open
  name: Weld REST Connection Bridge Orchestration Runs API
  slug: open-weld-orchestration-runs-api
- collection_type: open
  name: Weld REST Connection Bridge Orchestrations API
  slug: open-weld-orchestrations-api
- collection_type: open
  name: Weld REST Connection Bridge Reverse ETL Failed Records API
  slug: open-weld-reverse-etl-failed-records-api
- collection_type: open
  name: Weld REST Connection Bridge Reverse ETL Sync Runs API
  slug: open-weld-reverse-etl-sync-runs-api
- collection_type: open
  name: Weld REST Connection Bridge Reverse ETL Syncs API
  slug: open-weld-reverse-etl-syncs-api
- collection_type: open
  name: Weld REST Connection Bridge Transforms API
  slug: open-weld-transforms-api
common:
- group: commercial
  href: https://artifacts.apis.io/weld/plans/weld-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/weld-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/weld/capabilities/weld-capability-edges.yml
  title: Weld Business Capability Map
  type: CapabilityMap
  url: capabilities/weld-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/weld/security/weld-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/weld-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/weld/security/weld-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weld-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/weld/agentic-access/weld-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/weld-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/weld/authentication/weld-authentication.yml
  title: ''
  type: Authentication
  url: authentication/weld-authentication.yml
- group: agent
  href: https://artifacts.apis.io/weld/mcp/weld-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/weld-mcp.yml
- group: design
  href: https://artifacts.apis.io/weld/conventions/weld-conventions.yml
  title: ''
  type: Conventions
  url: conventions/weld-conventions.yml
- group: design
  href: https://artifacts.apis.io/weld/errors/weld-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/weld-problem-types.yml
- group: design
  href: https://artifacts.apis.io/weld/lifecycle/weld-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/weld-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/weld/conformance/weld-conformance.yml
  title: ''
  type: Conformance
  url: conformance/weld-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://weld.app/security
- group: design
  href: https://artifacts.apis.io/weld/data-model/weld-data-model.yml
  title: ''
  type: DataModel
  url: data-model/weld-data-model.yml
- group: agent
  href: https://artifacts.apis.io/weld/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/weld/overlays/weld-connect-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/weld-connect-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/weld/llms/weld-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/weld-llms.txt
- group: agent
  href: https://artifacts.apis.io/weld/well-known/weld-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/weld-well-known.yml
- group: operate
  title: ''
  type: SLA
  url: https://weld.app/service-level-agreement
- group: start
  title: ''
  type: DeveloperPortal
  url: https://weld.app/docs
- group: docs
  title: ''
  type: Documentation
  url: https://weld.app/docs
- group: docs
  title: ''
  type: APIReference
  url: https://weld.app/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://weld.app/docs/weld-connect/getting-started
- group: company
  title: ''
  type: Blog
  url: https://weld.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://weld.app/pricing
- group: operate
  title: ''
  type: Support
  url: https://weld.app/support
- group: start
  title: ''
  type: SignUp
  url: https://workspace.weld.app/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://weld.app/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://weld.app/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.weld.app/
- group: company
  title: ''
  type: Website
  url: https://weld.app
- group: commercial
  href: https://artifacts.apis.io/weld/terms/weld-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/weld-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/weld/privacy/weld-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/weld-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/weld/compliance/weld-compliance.yml
  title: ''
  type: Attestations
  url: compliance/weld-compliance.yml
- group: other
  href: https://artifacts.apis.io/weld/eligibility/weld-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/weld-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/weld/ai-preferences/weld-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/weld-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/weld/data-license/weld-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/weld-data-license.yml
created: '2026-07-17'
description: Weld is a programmable data-infrastructure platform for moving and transforming data. It runs near real-time ELT/ETL pipelines from 300+ prebuilt connectors, log-based Change Data Capture (CDC), SQL-based data transformations with lineage and version history, and Reverse ETL to activate modeled data back into operational tools. The Weld Connect REST API and a hosted Model Context Protocol (MCP) server let developers and AI agents create connections, run and monitor ELT syncs, build and publish transforms, and orchestrate pipelines programmatically. Weld is a Copenhagen-based company backed by a16z and other leading investors.
finops:
- has_sources: true
  method: derived
  name: Weld Finops
  primary_unit: subscription
  service_category: ''
  slug: weld-finops
  template: false
image: https://weld.app/opengraph-image.png
layout: provider
mcp_servers:
- description: 'Official hosted Weld MCP server. Lets AI assistants (Claude Desktop, claude.ai, Claude Code, Cursor, GitHub Copilot, Windsurf, and other MCP clients) interact directly with a Weld workspace — listing '
  name: Weld MCP Server
  slug: weld
modified: '2026-07-21'
name: Weld
nav: Providers
network: true
overview: 'Weld publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Connection Bridge API, Connections API, Custom Reports API, and 10 more. Tagged areas include Company, Data, ETL, ELT, and Reverse ETL.


  The Weld catalog on APIs.io includes 1 Spectral governance ruleset.


  Weld''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, support, and 29 more developer resources.'
plans:
- name: Weld Plans Pricing
  plan_count: 4
  slug: weld-plans-pricing
- name: Weld Price Estimates
  plan_count: 0
  slug: weld-price-estimates
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Weld API Rules
  rule_count: 54
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 9
  slug: weld-rules
score:
  band: strong
  composite: 56.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.45
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 57.5
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - denmark
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 56.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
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
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/weld/weld-2026-08-17T082909.png
security:
- kind: authentication
  name: Weld Authentication
  slug: weld-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Weld Domain Security
  slug: weld-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Weld Trust Center
  slug: weld-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 3
skills:
- name: Activate a Weld Reverse ETL sync
  slug: weld-activate-reverse-etl-sync
  url: https://artifacts.apis.io/weld/skills/weld-activate-reverse-etl-sync.md
- name: Build and publish a Weld SQL transform
  slug: weld-build-and-publish-transform
  url: https://artifacts.apis.io/weld/skills/weld-build-and-publish-transform.md
- name: Run and monitor a Weld ELT sync
  slug: weld-run-and-monitor-elt-sync
  url: https://artifacts.apis.io/weld/skills/weld-run-and-monitor-elt-sync.md
slug: weld
tags:
- Company
- Data
- ETL
- ELT
- Reverse ETL
- Data Pipeline
- Data Integration
- Change Data Capture
- Transformation
- Analytics
- MCP
- AI Agents
website: https://weld.app
---
