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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Zumper API provides access to rental listings, property data, rental price insights, and tenant application management. Partners and property management software providers can use the API to syndi
  name: Zumper API
  slug: zumper-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://zumper.com
- group: auth
  href: https://artifacts.apis.io/zumper/security/zumper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zumper-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.zumper.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.zumper.com/blog/feed/
- group: operate
  title: ''
  type: Support
  url: https://help.zumper.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zumper.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zumper.com/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zumper
- group: other
  title: ''
  type: X
  url: https://x.com/Zumper
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/zumper/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/zumper/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/zumper/refs/heads/main/finops/finops.yml
- group: other
  href: https://artifacts.apis.io/zumper/privacy/zumper-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zumper-privacy-policy.yml
created: '2026-06-13'
description: Zumper is a rental listing marketplace that connects renters with landlords and property managers across the United States and Canada. The platform provides access to apartment listings, property data, rental price insights, and tenant application management. Zumper offers a REST API and syndication feeds enabling property management software providers and partners to publish listings, retrieve rental market data, and integrate tenant screening and leasing workflows. The platform processes over 76 million site visits annually and syndicates listings across PadMapper, ChatGPT, Microsoft Bing, and Realtor.com.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zumper.png
layout: provider
modified: '2026-09-16'
name: Zumper
nav: Providers
network: true
overview: 'Zumper is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Rental Listings, Property Management, Apartments, and Tenant Screening.


  Zumper''s developer surface includes engineering blog, support, and 11 more developer resources.'
plans:
- name: Plans
  plan_count: 8
  slug: plans
random_paper: 35
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 15.1
      score: 8.1
      weight: 0.15
    base: 16.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.21
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 15.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zumper/zumper-2026-06-20T201958.png
security:
- kind: domain-security
  name: Zumper Domain Security
  slug: zumper-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zumper
tags:
- Real Estate
- Rental Listings
- Property Management
- Apartments
- Tenant Screening
- Rental Market Data
- Housing
website: https://zumper.com
---
