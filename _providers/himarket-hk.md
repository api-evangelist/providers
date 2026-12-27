---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for HiMarket platform, documented at the Agent MCP page.
  name: HiMarket API
  slug: himarket-api
- description: 'HiMarket API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: HiMarket API
  slug: himarket-hk-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/himarket-hk/rules/himarket-hk-rules.yml
  title: ''
  type: Spectral
  url: rules/himarket-hk-rules.yml
- group: design
  href: https://artifacts.apis.io/himarket-hk/json-ld/himarket-hk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/himarket-hk-context.jsonld
- group: design
  href: https://artifacts.apis.io/himarket-hk/vocabulary/himarket-hk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/himarket-hk-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/himarket-hk/data-model/himarket-hk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/himarket-hk-data-model.yml
- group: design
  href: https://artifacts.apis.io/himarket-hk/conformance/himarket-hk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/himarket-hk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/himarket-hk/llms/himarket-hk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/himarket-hk-llms.txt
- group: agent
  href: https://artifacts.apis.io/himarket-hk/well-known/himarket-hk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/himarket-hk-well-known.yml
- group: other
  href: https://artifacts.apis.io/himarket-hk/hosts/himarket-hk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/himarket-hk-hosts.yml
- group: other
  href: https://artifacts.apis.io/himarket-hk/vendors/himarket-hk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/himarket-hk-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.himarket.hk/terms
- group: operate
  title: ''
  type: Support
  url: https://www.himarket.hk/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.himarket.hk/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.himarket.hk/news
- group: docs
  title: ''
  type: Documentation
  url: https://www.himarket.hk/docs/agent-mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://www.himarket.hk/help/getting-started-on-himarket
- group: auth
  href: https://artifacts.apis.io/himarket-hk/security/himarket-hk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/himarket-hk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://himarket.hk/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://www.himarket.hk/api/graphql
  - status: 401
    url: https://www.himarket.hk/api/mcp
  - status: 200
    url: https://himarket.hk/
  reason: partner-login
  state: gated
created: '2026-11-11'
description: 'HiMarket is Hong Kong''s marketplace for trading card games such as Magic: The Gathering and Riftbound. It offers a platform where users can buy, sell, and trade single cards with instant buylist pricing, verified listings, and shared store credits across games. The service emphasizes no haggling, instant transactions, and secure handover of cards, providing a seamless experience for collectors and players in the region.'
image: https://www.himarket.hk/og-default.png
json_schemas:
- name: GetApiPublicV1HistoryResponse
  property_count: 3
  slug: himarket-hk-get-api-public-v1-history-response
- name: GetApiPublicV1MarketResponse
  property_count: 17
  slug: himarket-hk-get-api-public-v1-market-response
jsonld:
- class_count: 2
  name: Himarket Hk Context
  property_count: 20
  slug: himarket-hk-context
layout: provider
modified: '2026-11-11'
name: HiMarket
nav: Providers
network: true
overview: 'HiMarket is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Trading Cards, Marketplace, Riftbound, Hong Kong, and Fixed‑price Listings.


  The HiMarket catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HiMarket''s developer surface includes support, documentation, getting-started guide, and 14 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: HiMarket API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: himarket-hk-rules
score:
  band: emerging
  composite: 24.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 23.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.74
  coverage:
    artifact_dirs: 17
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 24.4
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 24.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/himarket-hk/himarket-hk-2026-12-08T214708.png
security:
- kind: domain-security
  name: HiMarket Domain Security
  slug: himarket-hk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: himarket-hk
tags:
- Trading Cards
- Marketplace
- Riftbound
- Hong Kong
- Fixed‑price Listings
website: https://himarket.hk/
---
