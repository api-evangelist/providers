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
- description: REST API endpoints for MTContext, documented at the Endpoint Reference page.
  name: MTContext API
  slug: mtcontext-api
- baseURL: https://api.mtcontext.com
  baseurl_source: declared
  description: 'MTContext API as documented publicly: 53 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: MTContext API
  slug: mtcontext-com-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/mtcontext-com/capabilities/mtcontext-com-capability-edges.yml
  title: MTContext Business Capability Map
  type: CapabilityMap
  url: capabilities/mtcontext-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/mtcontext-com/plans/mtcontext-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mtcontext-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mtcontext-com/rules/mtcontext-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mtcontext-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mtcontext-com/json-ld/mtcontext-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mtcontext-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/mtcontext-com/vocabulary/mtcontext-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mtcontext-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mtcontext-com/data-model/mtcontext-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mtcontext-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/mtcontext-com/changelog/mtcontext-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mtcontext-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/mtcontext-com/authentication/mtcontext-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mtcontext-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/mtcontext-com/conformance/mtcontext-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mtcontext-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/mtcontext-com/hosts/mtcontext-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mtcontext-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mtcontext.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.mtcontext.com/hc/knowledge-base/en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mtcontext.com/privacy
- group: start
  title: ''
  type: Login
  url: https://mtcontext.com/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.mtcontext.com/docs/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mtcontext.com/docs/setup
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mtcontext.com/
- group: auth
  href: https://artifacts.apis.io/mtcontext-com/security/mtcontext-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mtcontext-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mtcontext.com/
coverage:
  checked: '2026-11-19'
  detail: Documentation provides endpoint listings but no OpenAPI or other machine-readable contract.
  evidence:
  - status: 200
    url: https://docs.mtcontext.com/docs/api/endpoints
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: MTContext provides a bridge connecting MetaTrader 4 and 5 trading platforms to AI models via the Model Context Protocol (MCP). Users can install an Expert Advisor in their MetaTrader terminal, obtain a license key, and allow AI clients such as Claude or Cursor to read market data, place orders, and manage positions through natural language commands. The service includes a hosted MCP endpoint, a dashboard for managing terminals and billing, and a suite of market analytics tools. MTContext emphasizes no local server requirements and focuses on secure, licensed access for automated trading.
image: https://mtcontext.com/og-image.png
json_schemas:
- name: GetApiV1AccountInfoResponse
  property_count: 1
  slug: mtcontext-com-get-api-v1-account-info-response
- name: GetApiV1TerminalsResponse
  property_count: 1
  slug: mtcontext-com-get-api-v1-terminals-response
- name: PostApiTokenRequest
  property_count: 1
  slug: mtcontext-com-post-api-token-request
- name: PostApiV1OrdersRequest
  property_count: 3
  slug: mtcontext-com-post-api-v1-orders-request
jsonld:
- class_count: 4
  name: Mtcontext Com Context
  property_count: 5
  slug: mtcontext-com-context
layout: provider
modified: '2026-11-18'
name: MTContext
nav: Providers
network: true
overview: 'MTContext is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trading, Artificial Intelligence, Meta Trader, and MCP.


  The MTContext catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MTContext''s developer surface includes changelog, authentication, support, getting-started guide, documentation, and 14 more developer resources.'
plans:
- name: MTContext Plans Pricing
  plan_count: 2
  slug: mtcontext-com-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: MTContext API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: mtcontext-com-rules
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.13
      facet: regulatory
      mean: 20.6
      score: 21.5
      weight: 0.15
    base: 32.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.7
  coverage:
    artifact_dirs: 19
    catalog_earned: 59.8
    catalog_earned_first_party: 8.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 37.2
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.7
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
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: MTContext Authentication
  slug: mtcontext-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: MTContext Domain Security
  slug: mtcontext-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mtcontext-com
tags:
- Company
- Trading
- Artificial Intelligence
- Meta Trader
- MCP
- Automation
website: https://mtcontext.com/
---
