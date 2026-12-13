---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.4
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Wine-Searcher Agentic Access
  operation_count: 2
  slug: wine-searcher-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://www.wine-searcher.com/ws_api.php
  baseurl_source: declared
  description: Merchant price listings
  name: Wine-Searcher Market Price API
  slug: wine-searcher-market-price-api
- baseURL: https://www.wine-searcher.com/ws_api.php
  baseurl_source: declared
  description: Wine price check and data lookup
  name: Wine-Searcher Wine Check API
  slug: wine-searcher-wine-check-api
artifact_total: 17
collections:
- collection_type: open
  name: Wine-Searcher market-price API
  slug: open-wine-searcher-market-price-api
- collection_type: open
  name: Wine-Searcher market-price wine-check API
  slug: open-wine-searcher-wine-check-api
- collection_type: open
  name: Wine-Searcher API
  slug: open-wine-searcher
common:
- group: commercial
  href: https://artifacts.apis.io/wine-searcher/plans/wine-searcher-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wine-searcher-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wine-searcher/rate-limits/wine-searcher-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wine-searcher-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wine-searcher/finops/wine-searcher-finops.yml
  title: ''
  type: FinOps
  url: finops/wine-searcher-finops.yml
- group: agent
  href: https://artifacts.apis.io/wine-searcher/agentic-access/wine-searcher-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wine-searcher-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wine-searcher/security/wine-searcher-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wine-searcher-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wine-searcher-com
- group: company
  title: ''
  type: Website
  url: https://www.wine-searcher.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.wine-searcher.com/trade/ws-api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.wine-searcher.com/trade/developer
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wine-searcher.com/trade/api
- group: operate
  title: ''
  type: FAQ
  url: https://www.wine-searcher.com/trade/faq
- group: other
  title: ''
  type: DataFeed
  url: https://www.wine-searcher.com/trade/datafeed
- group: other
  title: ''
  type: Linking
  url: https://www.wine-searcher.com/trade/ws-link
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/wine-searcher/refs/heads/main/json-ld/wine-searcher-context.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/wine-searcher/refs/heads/main/vocabulary/wine-searcher-vocabulary.yml
created: '2025-02-24'
description: Wine-Searcher is the world's leading wine search engine and marketplace, providing access to prices, availability, and data on over 15 million wines from retailers worldwide. The Wine-Searcher API allows developers to integrate wine pricing data, merchant listings, critic scores, vintage availability, and wine details directly into websites and applications. Typical API consumers include wine apps, websites, blogs, market research companies, wine investment platforms, and insurance services.
examples:
- key_count: 6
  name: Wine-Searcher Market Price Example
  slug: wine-searcher-market-price-example
- key_count: 6
  name: Wine-Searcher Wine Check Example
  slug: wine-searcher-wine-check-example
finops:
- has_sources: false
  method: generated
  name: Wine-Searcher Finops
  primary_unit: request
  service_category: API
  slug: wine-searcher-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wine-searcher.png
json_schemas:
- name: MerchantListing
  property_count: 14
  slug: wine-searcher-merchant-listing
- name: Wine
  property_count: 13
  slug: wine-searcher-wine
jsonld:
- class_count: 15
  name: Wine Searcher Context
  property_count: 16
  slug: wine-searcher-context
layout: provider
modified: '2026-05-19'
name: Wine-Searcher
nav: Providers
network: true
overview: 'Wine-Searcher publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Market Price API and Wine Check API. Tagged areas include Data, Marketplace, Wine, Prices, and Merchants.


  The Wine-Searcher catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Wine-Searcher''s developer surface includes documentation, pricing, FAQ, and 12 more developer resources.'
plans:
- name: Wine-Searcher Plans Pricing
  plan_count: 3
  slug: wine-searcher-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 5
  name: Wine-Searcher Rate Limits
  slug: wine-searcher-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Wine-Searcher — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: wine-searcher-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Wine-Searcher API Rules
  rule_count: 9
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 2
  slug: wine-searcher-rules
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.25
      facet: regulatory
      mean: 19.5
      score: 4.5
      weight: 0.15
    base: 31.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.13
  coverage:
    artifact_dirs: 15
    catalog_earned: 63.0
    catalog_earned_first_party: 0.0
    catalog_gap: 52.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 14.9
    contract_governance: 27.3
    contract_quality: 55.5
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 29.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 4.5
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/wine-searcher/wine-searcher-2026-06-20T201514.png
security:
- kind: domain-security
  name: Wine-Searcher Domain Security
  slug: wine-searcher-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wine-searcher
tags:
- Data
- Marketplace
- Wine
- Prices
- Merchants
- Vintages
- Critics
website: https://www.wine-searcher.com
---
