---
access_model:
  confidence: low
  gated: private
  gated_source:
  - tag:No Public API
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.rover.com/blog/feed/
- group: auth
  href: https://artifacts.apis.io/rover/security/rover-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rover-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rover.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rover-com
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.rover.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.rover.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/roverdotcom
- group: commercial
  href: https://artifacts.apis.io/rover/plans/rover-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rover-plans-pricing.yml
created: '2026-07-03'
description: 'Rover is the world''s largest online marketplace for pet care, connecting pet parents with sitters and dog walkers for boarding, house sitting, drop-in visits, doggy daycare, and dog walking. Founded in 2011 and headquartered in Seattle, Rover was a publicly traded company (Nasdaq: ROVR) until Blackstone completed its acquisition of Rover Group for approximately $2.3 billion on February 27, 2024, taking the company private and delisting its stock. As of this catalog entry, Rover does NOT publish a public, documented developer API or a developer portal. Its platform is a closed consumer/provider marketplace; the only outward-facing integration program is a marketing affiliate program offered through third-party affiliate networks (Impact, CJ, Rakuten, Skimlinks, ShareASale, etc.), not a data/booking API. Programmatic access to Rover data today is only available via unofficial third-party web scrapers (e.g. Apify), which are outside Rover''s supported surface. This entry is an
  honest stub documenting the absence of a public API; it should be revisited if Rover launches a partner or developer API.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rover.png
layout: provider
modified: '2026-10-06'
name: Rover
nav: Providers
network: true
overview: 'Rover is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Pet Care, Dog Walking, Pet Sitting, Marketplace, and Consumer.


  Rover''s developer surface includes engineering blog and 7 more developer resources.'
plans:
- name: Rover Plans Pricing
  plan_count: 5
  slug: rover-plans-pricing
random_paper: 38
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 8.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.24
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rover/rover-2026-09-02T154140.png
security:
- kind: domain-security
  name: Rover Domain Security
  slug: rover-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rover
tags:
- Pet Care
- Dog Walking
- Pet Sitting
- Marketplace
- Consumer
website: https://www.rover.com
---
