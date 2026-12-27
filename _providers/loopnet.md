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
- description: Access commercial real estate property listings including office, retail, industrial, multifamily, land, and hospitality properties for sale and lease across the US, Canada, and UK. Data includes prop
  name: LoopNet Listings API
  slug: loopnet-listings-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/loopnet/security/loopnet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loopnet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.loopnet.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.loopnet.com/solutions/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/loopnet
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/loopnet
- group: company
  title: ''
  type: Blog
  url: https://www.loopnet.com/learn/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.loopnet.com/solutions/ad-packages/silver-listing-plan
- group: operate
  title: ''
  type: StatusPage
  url: https://loopservice.statuspage.io/
- group: other
  title: ''
  type: X
  url: https://x.com/loopnet
- group: commercial
  href: https://artifacts.apis.io/loopnet/plans/loopnet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/loopnet-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/loopnet/rate-limits/loopnet-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/loopnet-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/loopnet/finops/loopnet-finops.yml
  title: ''
  type: FinOps
  url: finops/loopnet-finops.yml
created: '2026-06-13'
description: LoopNet is the leading commercial real estate marketplace, owned by CoStar Group, offering access to property listings, sale comparables, lease rates, market analytics, and CRE investment data. Brokers, owners, and investors use LoopNet to market and discover office, retail, industrial, multifamily, land, and hospitality properties across the US, Canada, and the UK. Integration is available via LoopLink for embedding property search on third-party websites, and data access for enterprise clients is arranged through CoStar Group agreements.
finops:
- has_sources: false
  method: generated
  name: LoopNet Finops
  primary_unit: ''
  service_category: ''
  slug: loopnet-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/loopnet.png
layout: provider
modified: '2026-06-13'
name: LoopNet
nav: Providers
network: true
overview: 'LoopNet is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Commercial Real Estate, Property Listings, CRE, Real Estate, and Market Analytics.


  LoopNet''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: LoopNet Plans Pricing
  plan_count: 5
  slug: loopnet-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: LoopNet Rate Limits
  slug: loopnet-rate-limits
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 14.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.61
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 12.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/loopnet/loopnet-2026-10-11T191323.png
security:
- kind: domain-security
  name: LoopNet Domain Security
  slug: loopnet-domain-security
  summary_line: TLSv1.3 · DMARC
slug: loopnet
tags:
- Commercial Real Estate
- Property Listings
- CRE
- Real Estate
- Market Analytics
- CoStar
- Lease Rates
- Sale Comparables
website: https://www.loopnet.com/
---
