---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://drivemate.asia'', ''status'': 301, ''note'': ''declared website redirects to https://drivematethailand.com/ — a different registrable domain (drivemate.asia -> drivematethailand.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  url: https://drivematethailand.com/blog/
- group: company
  title: ''
  type: Website
  url: https://drivemate.asia
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/drivemate
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/drivemate
- group: other
  title: ''
  type: GooglePlay
  url: https://play.google.com/store/apps/details?id=com.thaivp.drivemate.dm_app_mobile_v2
- group: auth
  href: https://artifacts.apis.io/drivemate/security/drivemate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/drivemate-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/drivemate/llms/drivemate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/drivemate-llms.txt
created: '2026-07-17'
description: Drivemate is a peer-to-peer car-sharing and car-rental marketplace based in Bangkok, Thailand, founded in 2016. The platform lets vehicle owners list their cars and lets travelers and residents rent directly from those owners through the Drivemate mobile app and website, handling booking, verification, insurance and payments end to end. Drivemate operates one of the largest car-rental selections in Thailand with more than 3,000 vehicles across 35 provinces and a community of over 100,000 users, and has raised Series A funding from investors including 500 Global (500 Startups), NetSol, Isuzu UNT and Colopl Next. This API Evangelist profile tracks the company's public digital and developer surface; Drivemate is a consumer mobility marketplace and does not currently publish a public developer API program, so this record captures identity, distribution and domain-security signals rather than API specifications.
image: https://play-lh.googleusercontent.com/JKrlBbbhBQI08Zlp1xTlOeL_mGCesnCVn6JXtVpdjye7oESFWDIW7uot5CmceiMEoAIAtiU951X_COaxwpuA
layout: provider
modified: '2026-10-06'
name: Drivemate
nav: Providers
network: true
overview: 'Drivemate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Car Sharing, Car Rental, Mobility, and Peer-to-Peer.


  Drivemate''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.07
  coverage:
    artifact_dirs: 6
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
    - thailand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 4.1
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
screenshot: https://apis.io/screenshots/drivemate/drivemate-2026-08-07T164530.png
security:
- kind: domain-security
  name: Drivemate Domain Security
  slug: drivemate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: drivemate
tags:
- Company
- Car Sharing
- Car Rental
- Mobility
- Peer-to-Peer
- Marketplace
- Transportation
- Automotive
- Thailand
website: https://drivemate.asia
---
