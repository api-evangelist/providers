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
  band: human-only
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Opterrix Data API provides real-time and historical weather and hazard data through high-performance endpoints designed for the insurance industry. It supports storm event history with location-ba
  name: Opterrix Data API
  slug: data-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/opterrix/plans/opterrix-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opterrix-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/opterrix/rate-limits/opterrix-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opterrix-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/opterrix/finops/opterrix-finops.yml
  title: ''
  type: FinOps
  url: finops/opterrix-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.opterrix.com/en/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.opterrix.com/en/news/rss.xml
- group: auth
  href: https://artifacts.apis.io/opterrix/security/opterrix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opterrix-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/opterrix
- group: company
  title: ''
  type: Website
  url: https://www.opterrix.com/
- group: other
  title: ''
  type: Data API
  url: https://www.opterrix.com/data-api
- group: operate
  title: ''
  type: Contact
  url: https://www.opterrix.com/contact
- group: company
  title: ''
  type: About
  url: https://www.opterrix.com/about
created: '2025-02-17'
description: Opterrix delivers real-time and historical weather and natural hazard intelligence to inform and automate key decision-making throughout the insurance value chain. Their high-performance APIs provide property-level data on perils such as wind, hail, precipitation, wildfire, and convective storms, supporting underwriting, claims, portfolio risk management, and moratorium verification workflows.
finops:
- has_sources: false
  method: generated
  name: Opterrix Finops
  primary_unit: request
  service_category: API
  slug: opterrix-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/opterrix.png
layout: provider
modified: '2026-10-06'
name: Opterrix
nav: Providers
network: true
overview: 'Opterrix is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Hazard Data, Insurance, Insurtech, Risk Intelligence, and Underwriting.


  Opterrix''s developer surface includes engineering blog and 10 more developer resources.'
plans:
- name: Opterrix Plans Pricing
  plan_count: 3
  slug: opterrix-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 5
  name: Opterrix Rate Limits
  slug: opterrix-rate-limits
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.19
      facet: regulatory
      mean: 16.6
      score: 2.0
      weight: 0.15
    base: 10.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.04
  coverage:
    artifact_dirs: 9
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 8.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/opterrix/opterrix-2026-06-20T191110.png
security:
- kind: domain-security
  name: Opterrix Domain Security
  slug: opterrix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: opterrix
tags:
- Hazard Data
- Insurance
- Insurtech
- Risk Intelligence
- Underwriting
- Weather Data
website: https://www.opterrix.com/
---
