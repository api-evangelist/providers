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
- group: other
  href: https://artifacts.apis.io/woodside-energy/hosts/woodside-energy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/woodside-energy-hosts.yml
- group: other
  href: https://artifacts.apis.io/woodside-energy/vendors/woodside-energy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/woodside-energy-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.woodside.com/docs/default-source/media-releases/2026/new-report-finds-economic-boost-from-browse.pdf
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Woodside
- group: auth
  href: https://artifacts.apis.io/woodside-energy/security/woodside-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/woodside-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.woodside.com/
- group: operate
  title: ''
  type: Support
  url: https://www.woodside.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.woodside.com/media-centre/news-stories
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.woodside.com/privacy
- group: other
  title: ''
  type: Disclaimer
  url: https://www.woodside.com/disclaimer
- group: other
  title: ''
  type: Leadership
  url: https://www.woodside.com/who-we-are/leadership
- group: company
  title: ''
  type: AboutUs
  url: https://www.woodside.com/who-we-are/our-story
- group: company
  title: ''
  type: Investors
  url: https://www.woodside.com/investors
- group: company
  title: ''
  type: Careers
  url: https://www.woodside.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/woodside-energy/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/WoodsideEnergyLtd
- group: other
  title: ''
  type: X
  url: https://x.com/WoodsideEnergy
- group: other
  href: https://artifacts.apis.io/woodside-energy/privacy/woodside-energy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/woodside-energy-privacy-policy.yml
created: '2026-10-22'
description: Woodside Energy is a global energy company founded in Australia in 1954 and headquartered in Perth, Western Australia. It established Australia's liquefied natural gas (LNG) industry and operates an LNG-led portfolio of oil and gas assets and interests in Australia, the Americas, the Caribbean, Senegal and Timor-Leste, expanded by its 2022 merger with BHP's petroleum business, alongside new energy projects in hydrogen, ammonia and lower-carbon services. Its public web presence (woodside.com) covers operations, investors, media, suppliers and careers; no public developer API, developer portal or API documentation was found. portal.woodside.com is a credentialed reporting portal (WoodsideUS Reports), not a developer surface.
layout: provider
modified: '2026-10-22'
name: Woodside Energy
nav: Providers
network: true
overview: 'Woodside Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Oil and Gas, Liquefied Natural Gas, and Natural Gas.


  Woodside Energy''s developer surface includes documentation, support, engineering blog, YouTube channel, and 14 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 11.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.99
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 46.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/woodside-energy/woodside-energy-2026-11-03T150230.png
security:
- kind: domain-security
  name: Woodside Energy Domain Security
  slug: woodside-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: woodside-energy
tags:
- Company
- Energy
- Oil and Gas
- Liquefied Natural Gas
- Natural Gas
- Hydrogen
- Australia
website: https://www.woodside.com/
---
