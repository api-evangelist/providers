---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 28.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides authenticated REST endpoints for current fiat rates, gold, crypto, history, and source context.
  name: Market Data API
  slug: market-data-api
- baseURL: https://hub.arzbin.com
  baseurl_source: declared
  description: 'Arzbin API as documented publicly: 6 operations. Contract generated from the documentation by API Evangelist (2026-11-01); not the provider''s own document.'
  name: Arzbin API
  slug: arzbin-com-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/arzbin-com/capabilities/arzbin-com-capability-edges.yml
  title: Arzbin Business Capability Map
  type: CapabilityMap
  url: capabilities/arzbin-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/arzbin-com/rules/arzbin-com-rules.yml
  title: ''
  type: Spectral
  url: rules/arzbin-com-rules.yml
- group: design
  href: https://artifacts.apis.io/arzbin-com/json-ld/arzbin-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/arzbin-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/arzbin-com/vocabulary/arzbin-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/arzbin-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/arzbin-com/data-model/arzbin-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/arzbin-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/arzbin-com/conformance/arzbin-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arzbin-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/arzbin-com/llms/arzbin-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arzbin-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/arzbin-com/mcp/arzbin-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/arzbin-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/arzbin-com/well-known/arzbin-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arzbin-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/arzbin-com/hosts/arzbin-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arzbin-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/arzbin-com/vendors/arzbin-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arzbin-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.arzbin.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.arzbin.com/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.arzbin.com/developers
- group: company
  title: ''
  type: Blog
  url: https://www.arzbin.com/blog
- group: auth
  href: https://artifacts.apis.io/arzbin-com/security/arzbin-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arzbin-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.arzbin.com/
- group: commercial
  href: https://artifacts.apis.io/arzbin-com/terms/arzbin-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arzbin-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arzbin-com/privacy/arzbin-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arzbin-com-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/arzbin-com/data-license/arzbin-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arzbin-com-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: API documentation is public HTML but no OpenAPI/GraphQL/AsyncAPI spec is published.
  evidence:
  - status: 200
    url: https://www.arzbin.com/developers/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: Arzbin provides live Iran market rates for currencies, gold, and cryptocurrencies, along with market briefs, analysis, Toman converters, and a comprehensive dashboard that tracks daily market movements and price trends across multiple asset classes.
image: https://www.arzbin.com/og-image.png
json_schemas:
- name: GetApiV1MarketCryptoResponse
  property_count: 3
  slug: arzbin-com-get-api-v1-market-crypto-response
- name: GetApiV1MarketGoldResponse
  property_count: 3
  slug: arzbin-com-get-api-v1-market-gold-response
- name: GetApiV1MarketHistoryResponse
  property_count: 3
  slug: arzbin-com-get-api-v1-market-history-response
- name: GetApiV1MarketRatesCodeResponse
  property_count: 3
  slug: arzbin-com-get-api-v1-market-rates-code-response
- name: GetApiV1MarketRatesResponse
  property_count: 3
  slug: arzbin-com-get-api-v1-market-rates-response
- name: GetApiV1MarketSourcesResponse
  property_count: 3
  slug: arzbin-com-get-api-v1-market-sources-response
jsonld:
- class_count: 6
  name: Arzbin Com Context
  property_count: 3
  slug: arzbin-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at hub.arzbin.com.
  name: Arzbin MCP Server
  slug: arzbin-com-mcp-yml
modified: '2026-11-01'
name: Arzbin
nav: Providers
network: true
overview: 'Arzbin is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Currency, Market Data, Iran, and Cryptocurrency.


  The Arzbin catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Arzbin''s developer surface includes engineering blog and 19 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Arzbin API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: arzbin-com-rules
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 20.6
      score: 24.0
      weight: 0.15
    base: 24.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.19
  coverage:
    artifact_dirs: 32
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 26.7
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - iran
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arzbin-com/arzbin-com-2026-12-08T192910.png
security:
- kind: authentication
  name: Arzbin Authentication
  slug: arzbin-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Arzbin Domain Security
  slug: arzbin-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: arzbin-com
tags:
- Finance
- Currency
- Market Data
- Iran
- Cryptocurrency
- Gold
website: https://www.arzbin.com/
---
