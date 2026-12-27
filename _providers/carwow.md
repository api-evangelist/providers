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
  href: https://artifacts.apis.io/carwow/security/carwow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carwow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.carwow.co.uk
- group: company
  title: ''
  type: Blog
  url: https://www.carwow.co.uk/editorial
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/carwow
- group: company
  title: ''
  type: About
  url: https://www.carwow.co.uk/about-us
- group: company
  title: ''
  type: Careers
  url: https://www.carwow.co.uk/jobs
- group: company
  title: ''
  type: Partners
  url: https://www.carwow.co.uk/partners/partner-with-carwow
- group: operate
  title: ''
  type: Support
  url: https://www.carwow.co.uk/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.carwow.co.uk/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.carwow.co.uk/terms-and-conditions
- group: commercial
  href: https://artifacts.apis.io/carwow/terms/carwow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/carwow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/carwow/privacy/carwow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carwow-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/carwow/eligibility/carwow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/carwow-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/carwow/ai-preferences/carwow-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/carwow-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/carwow/data-license/carwow-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/carwow-data-license.yml
created: '2026-07-17'
description: Carwow is a UK-based online automotive marketplace that helps consumers buy, sell, lease, and finance cars without haggling or hidden fees. Buyers browse new and used car deals, compare dealer quotes, arrange leasing (including salary sacrifice and fleet through Carwow Leasey), find electric-vehicle deals, and access vehicle financing and credit brokering. Sellers get free car valuations, part-exchange, and van sales. Carwow also publishes professional car reviews and ratings, runs a large YouTube channel, and offers comparison tools, EV charging maps, a car history checker, and insurance services. Founded in London and backed by Accel, Balderton Capital, and Bessemer Venture Partners, Carwow operates across the UK and Europe. It maintains a public GitHub organization of open-source engineering tooling but does not currently publish a public developer API.
image: http://assets.carwow.co.uk/logos/carwow-logo-thumb.jpg
layout: provider
modified: '2026-07-18'
name: Carwow
nav: Providers
network: true
overview: 'Carwow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Automotive, Marketplace, and Car Buying.


  Carwow''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.56
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 12.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carwow/carwow-2026-10-11T184138.png
security:
- kind: domain-security
  name: Carwow Domain Security
  slug: carwow-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: carwow
tags:
- Company
- Consumer
- Automotive
- Marketplace
- Car Buying
- Car Selling
- Leasing
- Electric Vehicles
- United Kingdom
website: http://www.carwow.co.uk
---
