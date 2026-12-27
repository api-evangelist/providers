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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Access index constituent data, weights, analytics, total returns, and historical data for Bloomberg's family of fixed income, equity, and multi-asset indices via BLPAPI and Data License.
  name: Bloomberg Index Data API
  slug: index-data-api
- description: 'Access Bloomberg Commodity Index data including futures-based commodity index returns, constituent weights, and rebalancing data. BCOM is a broadly diversified index tracking commodity futures across '
  name: Bloomberg Commodity Index (BCOM)
  slug: commodity-index-api
- description: Access cryptocurrency index data from the Bloomberg Galaxy Crypto Index family, tracking the performance of the largest and most liquid cryptocurrencies.
  name: Bloomberg Galaxy Crypto Index
  slug: galaxy-crypto-index
artifact_total: 18
common:
- group: auth
  title: ''
  type: Security
  url: https://www.bloomberg.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/bloomberg-indices/well-known/bloomberg-indices-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-indices-security.txt
- group: auth
  href: https://artifacts.apis.io/bloomberg-indices/well-known/bloomberg-indices-bloomberg-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-indices-bloomberg-security.txt
- group: agent
  href: https://artifacts.apis.io/bloomberg-indices/well-known/bloomberg-indices-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloomberg-indices-well-known.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-indices/hosts/bloomberg-indices-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bloomberg-indices-hosts.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-indices/vendors/bloomberg-indices-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bloomberg-indices-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-indices/security/bloomberg-indices-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bloomberg-indices-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-indices/plans/bloomberg-indices-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bloomberg-indices-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bloomberg-indices/rate-limits/bloomberg-indices-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bloomberg-indices-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-indices/finops/bloomberg-indices-finops.yml
  title: ''
  type: FinOps
  url: finops/bloomberg-indices-finops.yml
- group: company
  title: ''
  type: Website
  url: https://bloomberg.com
- group: other
  title: Bloomberg
  type: ParentCompany
  url: https://apis.io/providers/bloomberg/
- group: auth
  href: https://artifacts.apis.io/bloomberg-indices/security/bloomberg-indices-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomberg-indices-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://www.bloomberg.com/professional/
- group: docs
  title: ''
  type: Documentation
  url: https://www.bloomberg.com/professional/solution/indices/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bloomberg.com/notices/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bloomberg.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://www.bloomberg.com/professional/support/
- group: commercial
  href: https://artifacts.apis.io/bloomberg-indices/terms/bloomberg-indices-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloomberg-indices-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-indices/eligibility/bloomberg-indices-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloomberg-indices-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bloomberg-indices/ai-preferences/bloomberg-indices-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bloomberg-indices-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-indices/data-license/bloomberg-indices-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloomberg-indices-data-license.yml
created: '2024-01-01'
description: Bloomberg Indices are a comprehensive family of fixed income, equity, commodity, and multi-asset benchmark indices used by institutional investors worldwide. The Bloomberg Global Aggregate Bond Index, US Aggregate Bond Index, and related indices serve as key benchmarks for fixed income markets. Bloomberg provides index data, analytics, and constituent information through its Terminal and data delivery platforms.
features:
- description: Global Aggregate, US Aggregate, Euro Aggregate, and other fixed income benchmarks.
  name: Fixed Income Indices
- description: Bloomberg equity indices across regions, sectors, and themes.
  name: Equity Indices
- description: Bloomberg Commodity Index (BCOM) and sub-indices for energy, metals, and agriculture.
  name: Commodity Indices
- description: Blended fixed income and equity indices for balanced portfolio benchmarking.
  name: Multi-Asset Indices
- description: Bloomberg Galaxy Crypto Index and cryptocurrency benchmark series.
  name: Crypto Indices
- description: Sustainability-screened index variants for ESG-oriented portfolios.
  name: ESG Indices
finops:
- has_sources: false
  method: generated
  name: Bloomberg Indices Finops
  primary_unit: request
  service_category: API
  slug: bloomberg-indices-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bloomberg-indices.png
layout: provider
modified: '2026-09-16'
name: Bloomberg Indices
nav: Providers
network: true
overview: 'Bloomberg Indices is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Indices, Fixed Income, Equity, Commodities, and Benchmarks.


  Bloomberg Indices'' developer surface includes developer portal, documentation, support, and 19 more developer resources.'
plans:
- name: Bloomberg Indices Plans Pricing
  plan_count: 3
  slug: bloomberg-indices-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 5
  name: Bloomberg Indices Rate Limits
  slug: bloomberg-indices-rate-limits
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 20.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.8
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 16.7
  previous_composite: 22.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bloomberg-indices/bloomberg-indices-2026-07-25T203402.png
security:
- kind: domain-security
  name: Bloomberg Indices Domain Security
  slug: bloomberg-indices-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Bloomberg Indices Vulnerability Disclosure
  slug: bloomberg-indices-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bloomberg-indices
tags:
- Indices
- Fixed Income
- Equity
- Commodities
- Benchmarks
- Global Aggregate
- Bloomberg
use_cases:
- description: Replicate Bloomberg indices in ETFs and index funds.
  name: Passive Fund Management
- description: Compare active portfolio performance against Bloomberg benchmarks.
  name: Benchmark Attribution
- description: Use Bloomberg indices as underlying benchmarks for notes and structured products.
  name: Structured Product Design
- description: Measure portfolio risk relative to Bloomberg index benchmarks.
  name: Risk Measurement
website: https://bloomberg.com
---
