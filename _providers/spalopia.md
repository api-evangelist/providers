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
- group: agent
  href: https://artifacts.apis.io/spalopia/llms/spalopia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spalopia-llms.txt
- group: other
  href: https://artifacts.apis.io/spalopia/hosts/spalopia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spalopia-hosts.yml
- group: other
  href: https://artifacts.apis.io/spalopia/vendors/spalopia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spalopia-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.spalopia.com/gestionar-bono/login/
- group: company
  title: ''
  type: Blog
  url: https://blog.spalopia.com/
- group: auth
  href: https://artifacts.apis.io/spalopia/security/spalopia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spalopia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spalopia.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://spalopia.com/
  reason: no-developer-program
  state: none
created: '2026-10-28'
description: Spalopia is a wellness platform that offers a curated selection of spa experiences across Spain, Portugal, Andorra, and Italy. Users can browse and book treatments such as hydrotherapy, massages, facial and body therapies, beauty rituals, and special spa circuits for couples, families, or solo relaxation. The service provides a marketplace of over 400 unique spas, allowing customers to purchase vouchers, day passes, and personalized wellness packages, with options to manage bookings and receive promotional offers.
image: https://marketplace-assets.s3.eu-west-3.amazonaws.com/2023/12/Captura-de-pantalla-2023-12-01-a-las-10.19.30.png
layout: provider
modified: '2026-10-28'
name: Spalopia
nav: Providers
network: true
overview: 'Spalopia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wellness, Spa, Booking, and Spain.


  Spalopia''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 8.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.19
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - portugal
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.2
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/spalopia/spalopia-2026-11-03T143608.png
security:
- kind: domain-security
  name: Spalopia Domain Security
  slug: spalopia-domain-security
  summary_line: TLSv1.3 · DMARC
slug: spalopia
tags:
- Company
- Wellness
- Spa
- Booking
- Spain
- Portugal
website: https://spalopia.com/
---
