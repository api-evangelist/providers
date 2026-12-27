---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: World Price Index Agentic Access
  operation_count: 23
  slug: worldpriceindex-org-agentic-access
  summary_line: 23 operations
api_count: 1
apis:
- baseURL: https://api.worldpriceindex.org
  baseurl_source: declared
  description: Adobe Creative Cloud plans and their prices by country. Paid plans only.
  name: World Price Index Adobe API
  slug: worldpriceindex-org-adobe-api
- baseURL: https://api.worldpriceindex.org
  baseurl_source: declared
  description: 'Official Apple Store prices by country: the product list, current prices and price history. Paid plans only.'
  name: World Price Index Apple products API
  slug: worldpriceindex-org-apple-products-api
- baseURL: https://api.worldpriceindex.org
  baseurl_source: declared
  description: Monthly commodity prices from the World Bank, EIA petroleum and natural gas products, and the series available for each.
  name: World Price Index Commodities API
  slug: worldpriceindex-org-commodities-api
- baseURL: https://api.worldpriceindex.org
  baseurl_source: declared
  description: Observations for one commodity series.
  name: World Price Index Commodity series API
  slug: worldpriceindex-org-commodity-series-api
- baseURL: https://api.worldpriceindex.org
  baseurl_source: declared
  description: Supported countries with their ISO codes, currency and region, and a snapshot of each country's latest indicators.
  name: World Price Index Countries API
  slug: worldpriceindex-org-countries-api
- baseURL: https://api.worldpriceindex.org
  baseurl_source: declared
  description: 'Exchange rates between two currencies: daily rates from the European Central Bank and other central banks via Frankfurter.'
  name: World Price Index FX API
  slug: worldpriceindex-org-fx-api
- baseURL: https://api.worldpriceindex.org
  baseurl_source: declared
  description: iCloud+ storage plans and their prices by country. Paid plans only.
  name: World Price Index I Cloud+ API
  slug: worldpriceindex-org-icloud-api
- baseURL: https://api.worldpriceindex.org
  baseurl_source: declared
  description: Macro indicators from the World Bank, OECD, IMF, BIS, ILOSTAT, ONS and others, with source details and freshness.
  name: World Price Index Indicators API
  slug: worldpriceindex-org-indicators-api
- baseURL: https://api.worldpriceindex.org
  baseurl_source: declared
  description: Netflix plans and their prices by country. Paid plans only.
  name: World Price Index Netflix API
  slug: worldpriceindex-org-netflix-api
- baseURL: https://api.worldpriceindex.org
  baseurl_source: declared
  description: Revolut plans and their prices by country. Paid plans only from 25 January 2027.
  name: World Price Index Revolut API
  slug: worldpriceindex-org-revolut-api
- baseURL: https://api.worldpriceindex.org
  baseurl_source: declared
  description: Country-level observations for one indicator.
  name: World Price Index Series API
  slug: worldpriceindex-org-series-api
- baseURL: https://api.worldpriceindex.org
  baseurl_source: declared
  description: Spotify Premium plans and their prices by country. Paid plans only from 25 January 2027.
  name: World Price Index Spotify API
  slug: worldpriceindex-org-spotify-api
artifact_total: 30
common:
- group: agent
  href: https://artifacts.apis.io/worldpriceindex-org/agentic-access/worldpriceindex-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/worldpriceindex-org-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/worldpriceindex-org/rate-limits/worldpriceindex-org-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/worldpriceindex-org-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/worldpriceindex-org/plans/worldpriceindex-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/worldpriceindex-org-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/worldpriceindex-org/rules/worldpriceindex-org-rules.yml
  title: ''
  type: Spectral
  url: rules/worldpriceindex-org-rules.yml
- group: design
  href: https://artifacts.apis.io/worldpriceindex-org/json-ld/worldpriceindex-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/worldpriceindex-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/worldpriceindex-org/vocabulary/worldpriceindex-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/worldpriceindex-org-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/worldpriceindex-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/worldpriceindex-org/data-model/worldpriceindex-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/worldpriceindex-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/worldpriceindex-org/components/worldpriceindex-org-components.yml
  title: ''
  type: Components
  url: components/worldpriceindex-org-components.yml
- group: design
  href: https://artifacts.apis.io/worldpriceindex-org/conventions/worldpriceindex-org-conventions.yml
  title: ''
  type: Conventions
  url: conventions/worldpriceindex-org-conventions.yml
- group: operate
  href: https://artifacts.apis.io/worldpriceindex-org/lifecycle/worldpriceindex-org-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/worldpriceindex-org-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/worldpriceindex-org/lifecycle/worldpriceindex-org-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/worldpriceindex-org-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/worldpriceindex-org/errors/worldpriceindex-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/worldpriceindex-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/worldpriceindex-org/conformance/worldpriceindex-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/worldpriceindex-org-conformance.yml
- group: other
  href: https://artifacts.apis.io/worldpriceindex-org/overlays/worldpriceindex-org-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/worldpriceindex-org-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/worldpriceindex-org/hosts/worldpriceindex-org-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/worldpriceindex-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/worldpriceindex-org/vendors/worldpriceindex-org-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/worldpriceindex-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/worldpriceindex-org/authentication/worldpriceindex-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/worldpriceindex-org-authentication.yml
- group: auth
  href: https://artifacts.apis.io/worldpriceindex-org/security/worldpriceindex-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/worldpriceindex-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://worldpriceindex.org
- group: docs
  title: ''
  type: Documentation
  url: https://worldpriceindex.org/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://worldpriceindex.org/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://worldpriceindex.org/pricing
- group: start
  title: ''
  type: Login
  url: https://worldpriceindex.org/dashboard/login
- group: operate
  title: ''
  type: Support
  url: https://worldpriceindex.org/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://worldpriceindex.org/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://worldpriceindex.org/terms
created: '2026-12-24'
description: World Price Index publishes official prices, exchange rates and economic data for countries and territories, delivered both on worldpriceindex.org and as a REST API that returns JSON. The data set covers exchange rates, inflation, GDP, central bank interest rates, cost of living, average and minimum wages, unemployment, food, grocery, electricity and fuel prices, commodity prices, house prices and US EIA petroleum and natural gas series, with UK ONS indicators and Apple Store and subscription prices (Netflix, Spotify, Adobe, iCloud+, Revolut) priced country by country. Each figure names its source (World Bank, OECD, IMF, BIS, US EIA, ONS, Frankfurter and the retailers' own pricing pages) and the date it was last checked.
image: https://worldpriceindex.org/og
json_schemas:
- name: AdobePrice
  property_count: 24
  slug: worldpriceindex-org-adobe-price
- name: CommoditySeries
  property_count: 17
  slug: worldpriceindex-org-commodity-series
- name: ICloudPlusPrice
  property_count: 25
  slug: worldpriceindex-org-icloud-plus-price
- name: NetflixPrice
  property_count: 24
  slug: worldpriceindex-org-netflix-price
- name: RevolutPrice
  property_count: 24
  slug: worldpriceindex-org-revolut-price
- name: SpotifyPrice
  property_count: 24
  slug: worldpriceindex-org-spotify-price
jsonld:
- class_count: 27
  name: Worldpriceindex Org Context
  property_count: 92
  slug: worldpriceindex-org-context
layout: provider
modified: '2026-12-24'
name: World Price Index
nav: Providers
network: true
overview: 'World Price Index publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Adobe API, Apple products API, Commodities API, and 9 more. Tagged areas include Economic Data, Exchange Rates, Inflation, Prices, and Commodities.


  The World Price Index catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  World Price Index''s developer surface includes authentication, documentation, API reference, pricing, support, and 22 more developer resources.'
plans:
- name: World Price Index Plans Pricing
  plan_count: 4
  slug: worldpriceindex-org-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 15
  name: World Price Index Rate Limits
  slug: worldpriceindex-org-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: World Price Index API Rules
  rule_count: 54
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 5
  slug: worldpriceindex-org-rules
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 13.2
      score: 16.7
      weight: 0.15
    base: 52.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.87
  coverage:
    artifact_dirs: 27
    catalog_earned: 83.2
    catalog_earned_first_party: 24.0
    catalog_gap: 31.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 77.0
    developer_ergonomics: 34.3
    discoverability: 66.1
    operational_transparency: 35.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: World Price Index Authentication
  slug: worldpriceindex-org-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: World Price Index Domain Security
  slug: worldpriceindex-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: fetch-commodity-price-history
  slug: worldpriceindex-org-commodity-price-history
  url: https://artifacts.apis.io/worldpriceindex-org/skills/worldpriceindex-org-commodity-price-history.md
- name: pull-a-country-economic-snapshot
  slug: worldpriceindex-org-country-economic-snapshot
  url: https://artifacts.apis.io/worldpriceindex-org/skills/worldpriceindex-org-country-economic-snapshot.md
- name: convert-between-currencies-with-a-live-fx-rate
  slug: worldpriceindex-org-get-fx-rate
  url: https://artifacts.apis.io/worldpriceindex-org/skills/worldpriceindex-org-get-fx-rate.md
- name: fetch-a-macro-indicator-time-series-for-one-country
  slug: worldpriceindex-org-indicator-time-series
  url: https://artifacts.apis.io/worldpriceindex-org/skills/worldpriceindex-org-indicator-time-series.md
- name: compare-subscription-prices-by-country
  slug: worldpriceindex-org-subscription-prices-by-country
  url: https://artifacts.apis.io/worldpriceindex-org/skills/worldpriceindex-org-subscription-prices-by-country.md
slug: worldpriceindex-org
tags:
- Economic Data
- Exchange Rates
- Inflation
- Prices
- Commodities
- Energy
- Interest Rates
- GDP
- Country Data
website: https://worldpriceindex.org
---
