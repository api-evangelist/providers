---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.1
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 58
  human_in_the_loop: 2
  name: Latitude Agentic Access
  operation_count: 139
  slug: latitude-so-agentic-access
  summary_line: 139 operations · 58 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Account API from Latitude — 2 operation(s) for account.
  name: Latitude Account API
  slug: latitude-so-account-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Agent Score API from Latitude — 3 operation(s) for agent score.
  name: Latitude Agent Score API
  slug: latitude-so-agent-score-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Analytics API from Latitude — 1 operation(s) for analytics.
  name: Latitude Analytics API
  slug: latitude-so-analytics-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Annotations API from Latitude — 2 operation(s) for annotations.
  name: Latitude Annotations API
  slug: latitude-so-annotations-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The API Keys API from Latitude — 2 operation(s) for api keys.
  name: Latitude API Keys API
  slug: latitude-so-api-keys-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Datasets API from Latitude — 10 operation(s) for datasets.
  name: Latitude Datasets API
  slug: latitude-so-datasets-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Experiments API from Latitude — 2 operation(s) for experiments.
  name: Latitude Experiments API
  slug: latitude-so-experiments-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  conformant_ops: 1
  description: The Health API from Latitude — 1 operation(s) for health.
  name: Latitude Health API
  slug: latitude-so-health-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Imports API from Latitude — 4 operation(s) for imports.
  name: Latitude Imports API
  slug: latitude-so-imports-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Incidents API from Latitude — 2 operation(s) for incidents.
  name: Latitude Incidents API
  slug: latitude-so-incidents-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Members API from Latitude — 2 operation(s) for members.
  name: Latitude Members API
  slug: latitude-so-members-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Memory API from Latitude — 8 operation(s) for memory.
  name: Latitude Memory API
  slug: latitude-so-memory-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Monitors API from Latitude — 6 operation(s) for monitors.
  name: Latitude Monitors API
  slug: latitude-so-monitors-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The OAuth Keys API from Latitude — 2 operation(s) for oauth keys.
  name: Latitude OAuth Keys API
  slug: latitude-so-oauth-keys-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Projects API from Latitude — 3 operation(s) for projects.
  name: Latitude Projects API
  slug: latitude-so-projects-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Saved Searches API from Latitude — 3 operation(s) for saved searches.
  name: Latitude Saved Searches API
  slug: latitude-so-saved-searches-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Scores API from Latitude — 1 operation(s) for scores.
  name: Latitude Scores API
  slug: latitude-so-scores-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Sessions API from Latitude — 9 operation(s) for sessions.
  name: Latitude Sessions API
  slug: latitude-so-sessions-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Signals API from Latitude — 15 operation(s) for signals.
  name: Latitude Signals API
  slug: latitude-so-signals-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Spans API from Latitude — 1 operation(s) for spans.
  name: Latitude Spans API
  slug: latitude-so-spans-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Tools API from Latitude — 8 operation(s) for tools.
  name: Latitude Tools API
  slug: latitude-so-tools-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Traces API from Latitude — 10 operation(s) for traces.
  name: Latitude Traces API
  slug: latitude-so-traces-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Usage API from Latitude — 1 operation(s) for usage.
  name: Latitude Usage API
  slug: latitude-so-usage-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Users API from Latitude — 8 operation(s) for users.
  name: Latitude Users API
  slug: latitude-so-users-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  conformant_ops: 1
  description: The Well-known API from Latitude — 1 operation(s) for well-known.
  name: Latitude Well Known API
  slug: latitude-so-well-known-api
artifact_total: 103
asyncapis:
- description: ''
  name: Latitude So Webhooks
  slug: latitude-so-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/latitude-so/agentic-access/latitude-so-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/latitude-so-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/latitude-so/plans/latitude-so-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/latitude-so-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/latitude-so/rules/latitude-so-rules.yml
  title: ''
  type: Spectral
  url: rules/latitude-so-rules.yml
- group: design
  href: https://artifacts.apis.io/latitude-so/json-ld/latitude-so-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/latitude-so-context.jsonld
- group: design
  href: https://artifacts.apis.io/latitude-so/vocabulary/latitude-so-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/latitude-so-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/latitude-so/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/latitude-so/asyncapi/latitude-so-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/latitude-so-webhooks.yml
- group: design
  href: https://artifacts.apis.io/latitude-so/data-model/latitude-so-data-model.yml
  title: ''
  type: DataModel
  url: data-model/latitude-so-data-model.yml
- group: start
  href: https://artifacts.apis.io/latitude-so/sandbox/latitude-so-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/latitude-so-sandbox.yml
- group: design
  href: https://artifacts.apis.io/latitude-so/errors/latitude-so-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/latitude-so-problem-types.yml
- group: design
  href: https://artifacts.apis.io/latitude-so/conformance/latitude-so-conformance.yml
  title: ''
  type: Conformance
  url: conformance/latitude-so-conformance.yml
- group: agent
  href: https://artifacts.apis.io/latitude-so/llms/latitude-so-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/latitude-so-llms.txt
- group: other
  href: https://artifacts.apis.io/latitude-so/a2a/latitude-so-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/latitude-so-a2a.yml
- group: agent
  href: https://artifacts.apis.io/latitude-so/well-known/latitude-so-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/latitude-so-well-known.yml
- group: other
  href: https://artifacts.apis.io/latitude-so/hosts/latitude-so-hosts.yml
  title: ''
  type: Hosts
  url: hosts/latitude-so-hosts.yml
- group: other
  href: https://artifacts.apis.io/latitude-so/vendors/latitude-so-vendors.yml
  title: ''
  type: Vendors
  url: vendors/latitude-so-vendors.yml
- group: build
  href: https://artifacts.apis.io/latitude-so/packages/latitude-so-packages.yml
  title: ''
  type: SDKs
  url: packages/latitude-so-packages.yml
- group: build
  href: https://artifacts.apis.io/latitude-so/packages/latitude-so-packages.yml
  title: ''
  type: Packages
  url: packages/latitude-so-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://latitude.so/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://latitude.so/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://latitude.so/pricing
- group: start
  title: ''
  type: Login
  url: https://console.latitude.so/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://latitude.so/changelog
- group: company
  title: ''
  type: Blog
  url: https://latitude.so/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.latitude.so/getting-started/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://docs.latitude.so/
- group: docs
  title: ''
  type: APIReference
  url: https://api.latitude.so/docs
- group: auth
  href: https://artifacts.apis.io/latitude-so/authentication/latitude-so-authentication.yml
  title: ''
  type: Authentication
  url: authentication/latitude-so-authentication.yml
- group: auth
  href: https://artifacts.apis.io/latitude-so/security/latitude-so-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/latitude-so-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://latitude.so/
- group: commercial
  href: https://artifacts.apis.io/latitude-so/terms/latitude-so-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/latitude-so-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/latitude-so/privacy/latitude-so-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/latitude-so-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/latitude-so/eligibility/latitude-so-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/latitude-so-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/latitude-so/ai-preferences/latitude-so-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/latitude-so-ai-preferences.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://docs.latitude.so/mcp
  - status: 200
    url: https://latitude.so/
  reason: no-developer-program
  state: none
created: '2026-10-18'
description: Latitude provides an AI agent observability and monitoring platform that helps developers track, debug, and improve the performance of AI-powered agents. The service offers real‑time telemetry, tracing, cost analysis, and tool‑call insights across multiple environments. It includes a developer portal, comprehensive documentation, pricing plans, and community resources such as Slack and GitHub integrations, enabling teams to build self‑healing, observable AI agents.
finops:
- has_sources: true
  method: derived
  name: Latitude Finops
  primary_unit: ''
  service_category: ''
  slug: latitude-so-finops
  template: true
image: https://latitude.so/images/og-image.png
json_schemas:
- name: AccountResponse
  property_count: 3
  slug: latitude-so-account-response
- name: ActiveMember
  property_count: 9
  slug: latitude-so-active-member
- name: AgentScoreCauses
  property_count: 2
  slug: latitude-so-agent-score-causes
- name: AgentScoreHistory
  property_count: 1
  slug: latitude-so-agent-score-history
- name: AnalyticsQuery
  property_count: 0
  slug: latitude-so-analytics-query
- name: Annotation
  property_count: 23
  slug: latitude-so-annotation
- name: ApiKeyList
  property_count: 1
  slug: latitude-so-api-key-list
- name: ApiKey
  property_count: 11
  slug: latitude-so-api-key
- name: BootstrapAccountBody
  property_count: 3
  slug: latitude-so-bootstrap-account-body
- name: BootstrapAccountResponse
  property_count: 6
  slug: latitude-so-bootstrap-account-response
- name: CreateAnnotationBody
  property_count: 7
  slug: latitude-so-create-annotation-body
- name: CreateApiKeyBody
  property_count: 3
  slug: latitude-so-create-api-key-body
- name: CreateExperimentBody
  property_count: 3
  slug: latitude-so-create-experiment-body
- name: CreateImportBody
  property_count: 7
  slug: latitude-so-create-import-body
- name: CreateMonitorBody
  property_count: 0
  slug: latitude-so-create-monitor-body
- name: CreateProjectBody
  property_count: 1
  slug: latitude-so-create-project-body
- name: CreateSavedSearchBody
  property_count: 3
  slug: latitude-so-create-saved-search-body
- name: CreateSignalBody
  property_count: 5
  slug: latitude-so-create-signal-body
- name: CurrentAgentScore
  property_count: 3
  slug: latitude-so-current-agent-score
- name: DatasetColumn
  property_count: 4
  slug: latitude-so-dataset-column
- name: Dataset
  property_count: 10
  slug: latitude-so-dataset
- name: ExperimentComparison
  property_count: 2
  slug: latitude-so-experiment-comparison
- name: Experiment
  property_count: 9
  slug: latitude-so-experiment
- name: ExportDatasetRowsBody
  property_count: 2
  slug: latitude-so-export-dataset-rows-body
- name: ExportDatasetRowsReadyResponse
  property_count: 5
  slug: latitude-so-export-dataset-rows-ready-response
- name: HealthResponse
  property_count: 2
  slug: latitude-so-health-response
- name: ImportDetail
  property_count: 14
  slug: latitude-so-import-detail
- name: Import
  property_count: 13
  slug: latitude-so-import
- name: Incident
  property_count: 10
  slug: latitude-so-incident
- name: InsertDatasetRowsBody
  property_count: 1
  slug: latitude-so-insert-dataset-rows-body
- name: InviteMemberBody
  property_count: 2
  slug: latitude-so-invite-member-body
- name: InvitedMember
  property_count: 11
  slug: latitude-so-invited-member
- name: ListImportsResponse
  property_count: 1
  slug: latitude-so-list-imports-response
- name: ListIncidentsResponse
  property_count: 1
  slug: latitude-so-list-incidents-response
- name: ListMonitorsForTargetBody
  property_count: 2
  slug: latitude-so-list-monitors-for-target-body
- name: MemberList
  property_count: 1
  slug: latitude-so-member-list
- name: MemoryRecordChangeDiff
  property_count: 4
  slug: latitude-so-memory-record-change-diff
- name: MemoryRecordDetail
  property_count: 3
  slug: latitude-so-memory-record-detail
- name: MemoryRecordUsers
  property_count: 1
  slug: latitude-so-memory-record-users
- name: MemoryStoreDiff
  property_count: 5
  slug: latitude-so-memory-store-diff
- name: MemoryStoreSnapshot
  property_count: 1
  slug: latitude-so-memory-store-snapshot
- name: Monitor
  property_count: 13
  slug: latitude-so-monitor
- name: OAuthKeyList
  property_count: 1
  slug: latitude-so-oauth-key-list
- name: OAuthKey
  property_count: 10
  slug: latitude-so-oauth-key
- name: PaginatedExperiments
  property_count: 3
  slug: latitude-so-paginated-experiments
- name: PaginatedMemoryStores
  property_count: 3
  slug: latitude-so-paginated-memory-stores
- name: PaginatedMonitorIncidents
  property_count: 3
  slug: latitude-so-paginated-monitor-incidents
- name: PaginatedMonitors
  property_count: 3
  slug: latitude-so-paginated-monitors
- name: PaginatedProjects
  property_count: 3
  slug: latitude-so-paginated-projects
- name: PaginatedSavedSearches
  property_count: 3
  slug: latitude-so-paginated-saved-searches
- name: Project
  property_count: 10
  slug: latitude-so-project
- name: ProjectUsageResponse
  property_count: 6
  slug: latitude-so-project-usage-response
- name: RetryImportBody
  property_count: 1
  slug: latitude-so-retry-import-body
- name: SavedSearch
  property_count: 10
  slug: latitude-so-saved-search
- name: SessionDetail
  property_count: 35
  slug: latitude-so-session-detail
- name: SignalDetail
  property_count: 24
  slug: latitude-so-signal-detail
- name: SpanDetail
  property_count: 58
  slug: latitude-so-span-detail
- name: TraceDetail
  property_count: 31
  slug: latitude-so-trace-detail
- name: UpdateAnnotationBody
  property_count: 3
  slug: latitude-so-update-annotation-body
- name: UpdateApiKeyBody
  property_count: 1
  slug: latitude-so-update-api-key-body
- name: UpdateDatasetRowBody
  property_count: 5
  slug: latitude-so-update-dataset-row-body
- name: UpdateExperimentBody
  property_count: 3
  slug: latitude-so-update-experiment-body
- name: UpdateMemberRoleBody
  property_count: 1
  slug: latitude-so-update-member-role-body
- name: UpdateMonitorBody
  property_count: 3
  slug: latitude-so-update-monitor-body
- name: UpdateProjectBody
  property_count: 3
  slug: latitude-so-update-project-body
- name: UpdateSavedSearchBody
  property_count: 3
  slug: latitude-so-update-saved-search-body
jsonld:
- class_count: 120
  name: Latitude So Context
  property_count: 266
  slug: latitude-so-context
layout: provider
modified: '2026-10-18'
name: Latitude
nav: Providers
network: true
overview: 'Latitude publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Account API, Agent Score API, Analytics API, and 22 more. Tagged areas include Company, Artificial Intelligence, Observability, Monitoring, and Platform.


  The Latitude catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Latitude''s developer surface includes sandbox, pricing, changelog, engineering blog, getting-started guide, documentation, API reference, and 27 more developer resources.'
plans:
- name: Latitude Plans Pricing
  plan_count: 2
  slug: latitude-so-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Latitude API Rules
  rule_count: 63
  severity_counts:
    error: 40
    hint: 0
    info: 4
    warn: 19
  slug: latitude-so-rules
score:
  band: strong
  composite: 59.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 15.1
      score: 17.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.05
  coverage:
    artifact_dirs: 38
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 76.0
    developer_ergonomics: 58.9
    discoverability: 83.9
    operational_transparency: 21.4
  previous_composite: 59.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 25
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/latitude-so/latitude-so-2026-11-03T134705.png
security:
- kind: authentication
  name: Latitude Authentication
  slug: latitude-so-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Latitude Domain Security
  slug: latitude-so-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: latitude-so-account-setup
  slug: latitude-so-account-setup
- name: latitude-so-create-monitor
  slug: latitude-so-create-monitor
- name: latitude-so-import-workflow
  slug: latitude-so-import-workflow
- name: latitude-so-retrieve-session-details
  slug: latitude-so-retrieve-session-details
slug: latitude-so
tags:
- Company
- Artificial Intelligence
- Observability
- Monitoring
- Platform
- Agents
website: https://latitude.so/
---
