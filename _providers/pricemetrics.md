---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    auth_clarity: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The PriceMetrics Pricing API provides programmatic access to price optimization recommendations, competitive price tracking, elasticity analysis, and revenue optimization insights. Clients submit tran
  name: PriceMetrics Pricing API
  slug: pricemetrics-pricing-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/pricemetrics/security/pricemetrics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pricemetrics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pricimetrics.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.pricimetrics.com/documentation
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/pricemetrics
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pricimetrics
- group: company
  title: ''
  type: Blog
  url: https://www.pricimetrics.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pricimetrics.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pricemetrics.com
- group: other
  title: ''
  type: X
  url: https://x.com/pricemetrics
- group: commercial
  href: https://artifacts.apis.io/pricemetrics/plans/pricemetrics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pricemetrics-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pricemetrics/rate-limits/pricemetrics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pricemetrics-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pricemetrics/finops/pricemetrics-finops.yml
  title: ''
  type: FinOps
  url: finops/pricemetrics-finops.yml
created: '2026-06-13'
description: PriceMetrics is a price optimization and analytics platform that provides REST APIs for tracking competitive pricing data, performing elasticity analysis, and delivering revenue optimization recommendations. The platform enables businesses to integrate real-time pricing intelligence directly into their applications and workflows, supporting dynamic pricing strategies, margin analysis, and data-driven revenue management across retail, distribution, and manufacturing verticals.
finops:
- has_sources: false
  method: generated
  name: PriceMetrics Finops
  primary_unit: ''
  service_category: ''
  slug: pricemetrics-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pricemetrics.png
layout: provider
modified: '2026-06-13'
name: PriceMetrics
nav: Providers
network: true
overview: 'PriceMetrics is listed with 1 API on the [APIs.io](https://apis.io/) network: Pricing API. Tagged areas include Pricing, Price Optimization, Competitive Intelligence, Revenue Management, and Analytics.


  PriceMetrics'' developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: PriceMetrics Plans Pricing
  plan_count: 4
  slug: pricemetrics-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 4
  name: PriceMetrics Rate Limits
  slug: pricemetrics-rate-limits
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 17.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.41
  coverage:
    artifact_dirs: 8
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 15.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pricemetrics/pricemetrics-2026-06-20T192059.png
security:
- kind: domain-security
  name: PriceMetrics Domain Security
  slug: pricemetrics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pricemetrics
tags:
- Pricing
- Price Optimization
- Competitive Intelligence
- Revenue Management
- Analytics
- Elasticity Analysis
- Retail
- Commerce
website: https://www.pricimetrics.com
---
