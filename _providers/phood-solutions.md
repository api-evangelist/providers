---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
- group: company
  title: ''
  type: Blog
  url: https://www.phoodsolutions.com/news
- group: auth
  href: https://artifacts.apis.io/phood-solutions/security/phood-solutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phood-solutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://phoodsolutions.com/
created: '2026-07-17'
description: Phood Solutions is a New York City-based food-waste technology company founded in 2015 by Luc Dang and Nick Kruczek. Its computer-vision platform, PhoodX, pairs a countertop scale and camera system with a waste-analytics dashboard to automatically identify, weigh, and categorize discarded food in commercial kitchens, grocery prepared-foods operations, and food-service venues. The platform reports product-level margins, recommends demand-based production volumes, and helps operators cut food waste by up to 50 percent, reduce kitchen labor, and lower food-inventory costs. Phood also offers Phood Lab, custom digital solutions built by its food technologists. The company is backed by Techstars. Phood publishes no public API or developer program at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/phood-solutions.png
layout: provider
modified: '2026-10-06'
name: Phood Solutions
nav: Providers
network: true
overview: 'Phood Solutions is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Waste, Computer Vision, Food Service, and Sustainability.


  Phood Solutions'' developer surface includes engineering blog and 2 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.89
  coverage:
    artifact_dirs: 5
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/phood-solutions/phood-solutions-2026-09-02T151150.png
security:
- kind: domain-security
  name: Phood Solutions Domain Security
  slug: phood-solutions-domain-security
  summary_line: TLSv1.3
slug: phood-solutions
tags:
- Company
- Food Waste
- Computer Vision
- Food Service
- Sustainability
- Analytics
- Restaurant Technology
website: https://phoodsolutions.com/
---
