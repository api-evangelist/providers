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
- group: company
  title: ''
  type: Blog
  url: https://dcs.travel/blog
- group: auth
  href: https://artifacts.apis.io/dcs-travel/security/dcs-travel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dcs-travel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dcs.travel/
created: '2026-07-17'
description: 'DCS-Touristik GmbH, trading as DCS Travel (dcs.travel), is a German river- and sea-cruise operator based in Nagel, Germany. The company organizes river cruises on major European waterways — primarily the Danube and the Rhine — as well as sea cruises along the Croatian coast, operating its own vessels including the DCS Amethyst 1 and DCS Amethyst 2. Its business is direct consumer travel booking: multi-day cruise packages (roughly 3 to 12 days), organized transfers and shore excursions, themed sailings, travel-insurance partnerships, and early-booking discounts. This is a consumer-facing tourism brand with no public developer program, API, SDK, or developer documentation. It was originally added to the API Evangelist network as a venture-portfolio stub; that classification appears to be a false match (the "early-bird" cruise discount wording rather than the Earlybird venture firm), and no API surface was found during enrichment.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dcs-travel.png
layout: provider
modified: '2026-10-06'
name: DCS-Touristik (DCS Travel)
nav: Providers
network: true
overview: 'DCS-Touristik (DCS Travel) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Tourism, Cruises, and River Cruises.


  DCS-Touristik (DCS Travel)''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 13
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
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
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
screenshot: https://apis.io/screenshots/dcs-travel/dcs-travel-2026-07-25T211501.png
security:
- kind: domain-security
  name: DCS-Touristik (DCS Travel) Domain Security
  slug: dcs-travel-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: dcs-travel
tags:
- Company
- Travel
- Tourism
- Cruises
- River Cruises
- Hospitality
- Germany
- Booking
website: https://dcs.travel/
---
