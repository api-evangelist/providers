---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 39.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 1
  name: StremAI Agentic Access
  operation_count: 40
  slug: stremai-com-agentic-access
  summary_line: 40 operations · 16 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.stremai.com
  baseurl_source: declared
  description: The admin API from StremAI — 18 operation(s) for admin.
  name: StremAI Admin API
  slug: stremai-com-admin-api
- baseURL: https://api.stremai.com
  baseurl_source: declared
  description: The auth API from StremAI — 4 operation(s) for auth.
  name: StremAI Auth API
  slug: stremai-com-auth-api
- baseURL: https://api.stremai.com
  baseurl_source: declared
  description: The dashboard API from StremAI — 5 operation(s) for dashboard.
  name: StremAI Dashboard API
  slug: stremai-com-dashboard-api
- baseURL: https://api.stremai.com
  baseurl_source: declared
  description: The Health API from StremAI — 2 operation(s) for health.
  name: StremAI Health API
  slug: stremai-com-health-api
- baseURL: https://api.stremai.com
  baseurl_source: declared
  description: The Models API from StremAI — 2 operation(s) for models.
  name: StremAI Models API
  slug: stremai-com-models-api
- baseURL: https://api.stremai.com
  baseurl_source: declared
  description: The Strem AI API from StremAI — 1 operation(s) for strem ai.
  name: StremAI Strem AI API
  slug: stremai-com-strem-ai-api
- baseURL: https://api.stremai.com
  baseurl_source: declared
  description: The tenants API from StremAI — 2 operation(s) for tenants.
  name: StremAI Tenants API
  slug: stremai-com-tenants-api
- baseURL: https://api.stremai.com
  baseurl_source: declared
  description: The waitlist API from StremAI — 1 operation(s) for waitlist.
  name: StremAI Waitlist API
  slug: stremai-com-waitlist-api
- baseURL: https://api.stremai.com
  baseurl_source: declared
  description: The Chat Completions API from StremAI — 1 operation(s) for chat completions.
  name: StremAI Chat Completions API
  slug: stremai-com-chat-completions-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/stremai-com/capabilities/stremai-com-capability-edges.yml
  title: StremAI Business Capability Map
  type: CapabilityMap
  url: capabilities/stremai-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/stremai-com/agentic-access/stremai-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stremai-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/stremai-com/rules/stremai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/stremai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/stremai-com/json-ld/stremai-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stremai-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/stremai-com/vocabulary/stremai-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stremai-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/stremai-com/data-model/stremai-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stremai-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/stremai-com/authentication/stremai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stremai-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/stremai-com/errors/stremai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stremai-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stremai-com/conformance/stremai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stremai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stremai-com/llms/stremai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stremai-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/stremai-com/well-known/stremai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stremai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/stremai-com/hosts/stremai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stremai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/stremai-com/vendors/stremai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stremai-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/stremai-com/packages/stremai-com-packages.yml
  title: ''
  type: SDKs
  url: packages/stremai-com-packages.yml
- group: build
  href: https://artifacts.apis.io/stremai-com/packages/stremai-com-packages.yml
  title: ''
  type: Packages
  url: packages/stremai-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stremai.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://stremai.com/status
- group: auth
  title: ''
  type: Security
  url: https://stremai.com/security
- group: start
  title: ''
  type: Sandbox
  url: https://stremai.com/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stremai.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://stremai.com/pricing
- group: start
  title: ''
  type: Login
  url: https://stremai.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://stremai.com/docs/local-models
- group: docs
  title: ''
  type: APIReference
  url: https://stremai.com/docs
- group: auth
  href: https://artifacts.apis.io/stremai-com/security/stremai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stremai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stremai.com/
created: '2026-11-25'
description: StremAI provides a shared memory layer for AI coding agents, enabling multiple agents such as Claude Code, Codex, and Cursor to store and retrieve project context collaboratively. The platform offers advanced search fusion, confidence decay, and multi‑agent team features, positioning it as a central brain for AI‑augmented development workflows.
image: https://stremai.com/icon.png
json_schemas:
- name: AgentTraceDetailResponse
  property_count: 15
  slug: stremai-com-agent-trace-detail-response
- name: AgentTraceResponse
  property_count: 13
  slug: stremai-com-agent-trace-response
- name: ChatCompletionRequest
  property_count: 16
  slug: stremai-com-chat-completion-request
- name: MicroModelResponse
  property_count: 21
  slug: stremai-com-micro-model-response
- name: ModelVersionResponse
  property_count: 14
  slug: stremai-com-model-version-response
- name: TrainingJobResponse
  property_count: 21
  slug: stremai-com-training-job-response
jsonld:
- class_count: 43
  name: Stremai Com Context
  property_count: 172
  slug: stremai-com-context
layout: provider
modified: '2026-11-25'
name: StremAI
nav: Providers
network: true
overview: 'StremAI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Admin API, Auth API, Dashboard API, and 6 more. Tagged areas include Company, Artificial Intelligence, Memory, Collaboration, and Developer Tools.


  The StremAI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  StremAI''s developer surface includes authentication, sandbox, pricing, getting-started guide, API reference, and 21 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: StremAI API Rules
  rule_count: 40
  severity_counts:
    error: 33
    hint: 0
    info: 2
    warn: 5
  slug: stremai-com-rules
score:
  band: developing
  composite: 44.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.65
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 59.8
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 44.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: StremAI Authentication
  slug: stremai-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: StremAI Domain Security
  slug: stremai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stremai-com
tags:
- Company
- Artificial Intelligence
- Memory
- Collaboration
- Developer Tools
website: https://stremai.com/
---
