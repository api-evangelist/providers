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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 13.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: US based digital asset exchange
  name: Poloniex
  slug: poloniex
- baseURL: https://api.poloniex.com
  baseurl_source: declared
  description: Poloniex API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-23); not the provider's own document.
  name: Poloniex API
  slug: poloniex-api
artifact_total: 13
asyncapis:
- description: AsyncAPI 2.6 description of the Poloniex public, private (spot) and futures (v3) WebSocket interfaces. All channels and message field names are derived from Poloniex's official Java and Python SDKs pu
  name: Poloniex WebSocket API
  slug: poloniex-asyncapi
common:
- group: design
  href: https://artifacts.apis.io/poloniex/rules/poloniex-rules.yml
  title: ''
  type: Spectral
  url: rules/poloniex-rules.yml
- group: design
  href: https://artifacts.apis.io/poloniex/rules/poloniex-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/poloniex-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/poloniex/json-ld/poloniex-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/poloniex-context.jsonld
- group: design
  href: https://artifacts.apis.io/poloniex/vocabulary/poloniex-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/poloniex-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/poloniex/data-model/poloniex-data-model.yml
  title: ''
  type: DataModel
  url: data-model/poloniex-data-model.yml
- group: operate
  href: https://artifacts.apis.io/poloniex/changelog/poloniex-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/poloniex-changelog.yml
- group: design
  href: https://artifacts.apis.io/poloniex/conformance/poloniex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/poloniex-conformance.yml
- group: other
  href: https://artifacts.apis.io/poloniex/hosts/poloniex-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/poloniex-hosts.yml
- group: build
  href: https://artifacts.apis.io/poloniex/integrations/poloniex-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/poloniex-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/poloniex/vendors/poloniex-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/poloniex-vendors.yml
- group: build
  href: https://artifacts.apis.io/poloniex/packages/poloniex-packages.yml
  title: ''
  type: SDKs
  url: packages/poloniex-packages.yml
- group: build
  href: https://artifacts.apis.io/poloniex/packages/poloniex-packages.yml
  title: ''
  type: Packages
  url: packages/poloniex-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://api-docs.poloniex.com/changelog/spot
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.poloniex.com/
- group: company
  title: ''
  type: Blog
  url: https://api-docs.poloniex.com/blog/
- group: auth
  href: https://artifacts.apis.io/poloniex/security/poloniex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/poloniex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://docs.poloniex.com
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
coverage:
  checked: '2026-12-23'
  detail: Docs site returns a JavaScript shell preventing machine-readable extraction.
  evidence:
  - status: 200
    url: https://docs.poloniex.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-28'
description: US based digital asset exchange
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/poloniex.png
json_schemas:
- name: GetV3AccountBalanceResponse
  property_count: 26
  slug: poloniex-get-v3-account-balance-response
- name: GetV3MarketOrderbookResponse
  property_count: 4
  slug: poloniex-get-v3-market-orderbook-response
- name: GetV3TradePositionOpensResponse
  property_count: 30
  slug: poloniex-get-v3-trade-position-opens-response
- name: PostV3PositionSwitchisolatedRequest
  property_count: 2
  slug: poloniex-post-v3-position-switchisolated-request
- name: PostV3PositionSwitchisolatedResponse
  property_count: 2
  slug: poloniex-post-v3-position-switchisolated-response
- name: PostV3TradeOrderRequest
  property_count: 11
  slug: poloniex-post-v3-trade-order-request
jsonld:
- class_count: 7
  name: Poloniex Context
  property_count: 45
  slug: poloniex-context
layout: provider
modified: '2026-10-06'
name: Poloniex
nav: Providers
network: true
overview: 'Poloniex is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Poloniex, and 1 more. Tagged areas include Cryptocurrency, Public APIs, and Real-Time.


  The Poloniex catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Poloniex''s developer surface includes changelog, documentation, engineering blog, and 15 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Poloniex — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 6
  slug: poloniex-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Poloniex API Rules
  rule_count: 41
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 1
  slug: poloniex-rules
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 15.1
      score: 9.1
      weight: 0.15
    base: 19.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.51
  coverage:
    artifact_dirs: 22
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.1
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 36.5
    developer_ergonomics: 9.3
    discoverability: 39.3
    operational_transparency: 14.3
  previous_composite: 15.4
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/poloniex/poloniex-2026-06-20T191855.png
security:
- kind: domain-security
  name: Poloniex Domain Security
  slug: poloniex-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: poloniex
tags:
- Cryptocurrency
- Public APIs
- Real-Time
website: https://docs.poloniex.com
---
