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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/hassle/security/hassle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hassle-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.helpling.com/blog/
- group: company
  title: ''
  type: Website
  url: http://www.helpling.com
created: '2026-07-17'
description: Hassle.com was a London-based on-demand home-cleaning marketplace, founded in 2012 by Alex Depledge and Jules Coleman, connecting households with vetted local cleaners for one-off and recurring bookings. Backed by Accel Partners, it was acquired by Rocket Internet-backed Helpling in July 2015 for a reported EUR 32 million to form one of the world's largest home-cleaning marketplaces. The Hassle.com brand was subsequently folded into Helpling, whose UK operations have since ceased; the domain now redirects to Helpling. The company operates a consumer-facing web/mobile booking product and exposes no public developer API, SDK, or documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hassle.png
layout: provider
modified: '2026-10-06'
name: Hassle
nav: Providers
network: true
overview: 'Hassle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Cleaning, Home Services, and Marketplace.


  Hassle''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.35
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hassle/hassle-2026-07-25T220748.png
security:
- kind: domain-security
  name: Hassle Domain Security
  slug: hassle-domain-security
  summary_line: TLSv1.2 · DMARC
slug: hassle
tags:
- Company
- Consumer
- Cleaning
- Home Services
- Marketplace
- On-Demand
- United Kingdom
- Acquired
website: http://www.helpling.com
---
