---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://processing.mainnet.rubin.trade
  baseurl_source: declared
  description: 'Rubin API as documented publicly: 31 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: Rubin API
  slug: rubin-trade-api
artifact_total: 12
common:
- group: operate
  href: https://artifacts.apis.io/rubin-trade/rate-limits/rubin-trade-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rubin-trade-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/rubin-trade/rules/rubin-trade-rules.yml
  title: ''
  type: Spectral
  url: rules/rubin-trade-rules.yml
- group: design
  href: https://artifacts.apis.io/rubin-trade/json-ld/rubin-trade-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rubin-trade-context.jsonld
- group: design
  href: https://artifacts.apis.io/rubin-trade/vocabulary/rubin-trade-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rubin-trade-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rubin-trade/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rubin-trade/data-model/rubin-trade-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rubin-trade-data-model.yml
- group: auth
  href: https://artifacts.apis.io/rubin-trade/authentication/rubin-trade-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rubin-trade-authentication.yml
- group: design
  href: https://artifacts.apis.io/rubin-trade/conformance/rubin-trade-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rubin-trade-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rubin-trade/llms/rubin-trade-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rubin-trade-llms.txt
- group: other
  href: https://artifacts.apis.io/rubin-trade/hosts/rubin-trade-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rubin-trade-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://rubin.trade/press
- group: auth
  href: https://artifacts.apis.io/rubin-trade/security/rubin-trade-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rubin-trade-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rubin.trade/
- group: docs
  title: ''
  type: Documentation
  url: https://rubin.trade/learn
- group: docs
  title: ''
  type: APIReference
  url: https://rubin.trade/trading-keys
- group: operate
  title: ''
  type: Support
  url: https://rubin.trade/learn
- group: commercial
  title: ''
  type: Pricing
  url: https://rubin.trade/
created: '2026-11-24'
description: Rubin is a self-custody decentralized exchange (DEX) offering crypto perpetual futures and spot markets. Users trade directly from their wallets with on-chain settlement, leveraging a transparent order book, low fees, and advanced order types. The platform provides programmatic API access for algorithmic trading, market making, and AI agents, alongside staking, referral rewards, and a vault for yield.
image: https://cdn.rubin.trade/image/og-image-v4.png
json_schemas:
- name: GetV4CardsOperationsSummaryResponse
  property_count: 7
  slug: rubin-trade-get-v4-cards-operations-summary-response
- name: GetV4SbpCustomerResponse
  property_count: 11
  slug: rubin-trade-get-v4-sbp-customer-response
- name: GetV4SbpLimitsResponse
  property_count: 12
  slug: rubin-trade-get-v4-sbp-limits-response
- name: GetV4SbpOrdersOrderidResponse
  property_count: 10
  slug: rubin-trade-get-v4-sbp-orders-orderid-response
- name: PostV4CardsCardidRevealResponse
  property_count: 8
  slug: rubin-trade-post-v4-cards-cardid-reveal-response
- name: PostV4CardsOrdersRequest
  property_count: 6
  slug: rubin-trade-post-v4-cards-orders-request
jsonld:
- class_count: 46
  name: Rubin Trade Context
  property_count: 89
  slug: rubin-trade-context
layout: provider
modified: '2026-11-24'
name: Rubin
nav: Providers
network: true
overview: 'Rubin is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Decentralized Exchange, Crypto Futures, Spot Trading, Trading API, and Market Making.


  The Rubin catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Rubin''s developer surface includes authentication, documentation, API reference, support, pricing, and 12 more developer resources.'
random_paper: 37
rate_limits:
- limit_count: 1
  name: Rubin Rate Limits
  slug: rubin-trade-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Rubin API Rules
  rule_count: 44
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 3
  slug: rubin-trade-rules
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 20.6
      score: 11.8
      weight: 0.15
    base: 29.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.27
  coverage:
    artifact_dirs: 19
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 38.8
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 11.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Rubin Authentication
  slug: rubin-trade-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Rubin Domain Security
  slug: rubin-trade-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: rubin-trade
tags:
- Decentralized Exchange
- Crypto Futures
- Spot Trading
- Trading API
- Market Making
website: https://rubin.trade/
---
