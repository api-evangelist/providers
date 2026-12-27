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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for LONA platform providing backtesting, optimization, and strategy management endpoints as documented in the developer docs.
  name: LONA API
  slug: lona-api
- baseURL: https://gateway.lona.agency
  baseurl_source: declared
  description: 'LONA API as documented publicly: 11 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: LONA API
  slug: lona-agency-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/lona-agency/rules/lona-agency-rules.yml
  title: ''
  type: Spectral
  url: rules/lona-agency-rules.yml
- group: design
  href: https://artifacts.apis.io/lona-agency/json-ld/lona-agency-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lona-agency-context.jsonld
- group: design
  href: https://artifacts.apis.io/lona-agency/vocabulary/lona-agency-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lona-agency-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lona-agency/data-model/lona-agency-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lona-agency-data-model.yml
- group: auth
  href: https://artifacts.apis.io/lona-agency/security/lona-agency-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/lona-agency-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lona-agency/authentication/lona-agency-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lona-agency-authentication.yml
- group: design
  href: https://artifacts.apis.io/lona-agency/conformance/lona-agency-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lona-agency-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lona-agency/llms/lona-agency-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lona-agency-llms.txt
- group: auth
  href: https://artifacts.apis.io/lona-agency/well-known/lona-agency-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lona-agency-security.txt
- group: auth
  href: https://artifacts.apis.io/lona-agency/well-known/lona-agency-lona-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lona-agency-lona-security.txt
- group: agent
  href: https://artifacts.apis.io/lona-agency/well-known/lona-agency-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lona-agency-well-known.yml
- group: other
  href: https://artifacts.apis.io/lona-agency/hosts/lona-agency-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lona-agency-hosts.yml
- group: other
  href: https://artifacts.apis.io/lona-agency/vendors/lona-agency-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lona-agency-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lona.agency/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lona.agency/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://www.lona.agency/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://dev.lona.agency/
- group: auth
  href: https://artifacts.apis.io/lona-agency/security/lona-agency-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lona-agency-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lona-agency/security/lona-agency-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lona-agency-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lona.agency/
coverage:
  checked: '2026-11-17'
  detail: Documentation site renders content via JavaScript, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://www.lona.agency/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: LONA provides an AI‑powered backtesting and strategy‑optimization platform for traders. It lets users describe a trading idea, then runs every parameter combination, visualizes response surfaces, and highlights robust results versus lucky spikes. The service offers tiered pricing, from free access to premium features, and aims to democratize sophisticated quantitative analysis without requiring code.
image: https://www.lona.agency/images/trading-assistant-create-strategy.png
json_schemas:
- name: PostApiV1AgentGenerateRequest
  property_count: 3
  slug: lona-agency-post-api-v1-agent-generate-request
- name: PostApiV1AgentInterviewRequest
  property_count: 3
  slug: lona-agency-post-api-v1-agent-interview-request
- name: PostApiV1AgentInterviewStreamRequest
  property_count: 3
  slug: lona-agency-post-api-v1-agent-interview-stream-request
- name: PostApiV1AgentStrategyCreateAsyncRequest
  property_count: 4
  slug: lona-agency-post-api-v1-agent-strategy-create-async-request
- name: PostApiV1AgentStrategyCreateRequest
  property_count: 4
  slug: lona-agency-post-api-v1-agent-strategy-create-request
- name: PostApiV1AgentsRegisterResponse
  property_count: 1
  slug: lona-agency-post-api-v1-agents-register-response
jsonld:
- class_count: 12
  name: Lona Agency Context
  property_count: 12
  slug: lona-agency-context
layout: provider
modified: '2026-11-17'
name: LONA
nav: Providers
network: true
overview: 'LONA is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Trading, Artificial Intelligence, Backtesting, and No-Code.


  The LONA catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LONA''s developer surface includes authentication, getting-started guide, documentation, and 17 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: LONA API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: lona-agency-rules
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 20.6
      score: 28.4
      weight: 0.15
    base: 27.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.75
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 28.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lona-agency/lona-agency-2026-12-08T225240.png
security:
- kind: authentication
  name: LONA Authentication
  slug: lona-agency-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: LONA Domain Security
  slug: lona-agency-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LONA Vulnerability Disclosure
  slug: lona-agency-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: lona-agency
tags:
- Finance
- Trading
- Artificial Intelligence
- Backtesting
- No-Code
website: https://lona.agency/
---
