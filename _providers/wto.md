---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    markdown_negotiation: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The WTO flagship API providing programmatic access to a large number of statistical indicators related to WTO issues. Data covers merchandise trade and trade in services statistics (annual, quarterly,
  name: WTO Timeseries API
  slug: timeseries
- description: Provides programmatic access to WTO quantitative restrictions data, including member notifications, product-level restrictions, and QR listings. Enables retrieval of trade measure data by member econo
  name: WTO Quantitative Restrictions API
  slug: quantitative-restrictions
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/wto/security/wto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wto.org/
- group: docs
  title: ''
  type: Documentation
  url: https://apiportal.wto.org/apis
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/wto
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/world-trade-organization/
- group: company
  title: ''
  type: Blog
  url: https://www.wto.org/english/news_e/news_e.htm
- group: commercial
  title: ''
  type: Pricing
  url: https://apiportal.wto.org/products
- group: operate
  title: ''
  type: StatusPage
  url: https://apiportal.wto.org/
- group: other
  title: ''
  type: X
  url: https://twitter.com/WTO
- group: commercial
  href: https://artifacts.apis.io/wto/plans/wto-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wto-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wto/rate-limits/wto-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wto-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wto/finops/wto-finops.yml
  title: ''
  type: FinOps
  url: finops/wto-finops.yml
created: '2026-06-13'
description: The World Trade Organization (WTO) provides a REST API for programmatic access to global trade statistics, tariff data, trade flows, quantitative restrictions, dispute settlement records, and trade policy notifications. The flagship Timeseries API covers merchandise trade and services statistics (annual, quarterly, monthly), market access indicators including bound, applied, and preferential tariffs, non-tariff measures, and other WTO-related indicators. API access requires a free API key obtained from the WTO API Developer Portal at apiportal.wto.org.
finops:
- has_sources: true
  method: generated
  name: WTO Finops
  primary_unit: Request
  service_category: Open Government Data / Trade Statistics
  slug: wto-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wto.png
layout: provider
modified: '2026-06-13'
name: WTO
nav: Providers
network: true
overview: 'WTO is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include World Trade, Trade Statistics, Tariffs, Trade Flows, and Trade Policy.


  WTO''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: WTO Plans Pricing
  plan_count: 1
  slug: wto-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 2
  name: WTO Rate Limits
  slug: wto-rate-limits
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 13.3
      score: 7.8
      weight: 0.15
    base: 20.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.22
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 19.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wto/wto-2026-06-20T201642.png
security:
- kind: domain-security
  name: WTO Domain Security
  slug: wto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wto
tags:
- World Trade
- Trade Statistics
- Tariffs
- Trade Flows
- Trade Policy
- International Trade
- Global Trade
- Merchandise Trade
- Services Trade
- Market Access
- Non-Tariff Measures
- Quantitative Restrictions
- Dispute Settlement
- Trade Notifications
- Open Data
website: https://www.wto.org/
---
