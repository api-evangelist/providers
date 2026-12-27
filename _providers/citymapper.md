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
  href: https://artifacts.apis.io/citymapper/security/citymapper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/citymapper-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://citymapper.com
- group: other
  title: ''
  type: ConsumerApp
  url: https://citymapper.com
- group: other
  title: ''
  type: iOS
  url: https://apps.apple.com/app/citymapper/id469463298
- group: other
  title: ''
  type: Android
  url: https://play.google.com/store/apps/details?id=com.citymapper.app.release
- group: other
  title: ''
  type: CLUB
  url: https://citymapper.com/club
- group: other
  title: ''
  type: Advertising
  url: https://ads.citymapper.com
- group: other
  title: ''
  type: ParentCompany
  url: https://ridewithvia.com
- group: other
  title: ''
  type: AcquisitionAnnouncement
  url: https://ridewithvia.com/news/via-acquires-citymapper-to-expand-its-end-to-end-transittech-solution
- group: other
  title: ''
  type: APIDiscontinuationNotice
  url: https://citymapper.com/api
- group: build
  title: ''
  type: GitHub
  url: https://github.com/citymapper
- group: build
  title: ''
  type: NavigationSDKSamples
  url: https://github.com/citymapper/sdk-samples
- group: build
  title: ''
  type: NavigationSDKWeb
  url: https://github.com/citymapper/sdk-web
- group: other
  title: ''
  type: PyGTFS
  url: https://github.com/citymapper/pygtfs
- group: other
  title: ''
  type: CMMapLauncher
  url: https://github.com/citymapper/CMMapLauncher
- group: company
  title: ''
  type: Blog
  url: https://medium.com/@Citymapper
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Citymapper
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/citymapper
- group: company
  title: ''
  type: Careers
  url: https://citymapper.com/jobs
- group: operate
  title: ''
  type: PressContact
  url: https://citymapper.com/press
created: '2026-05-25'
description: Citymapper is a London-based urban transit and journey-planning company, founded in 2011, that operates a consumer mobile app for iOS and Android covering more than 80 cities worldwide. The app combines public transit (bus, rail, metro, tram, ferry), micromobility (bike share, scooter, e-bike), ride-hail, walking, and driving into multi-modal routes with real-time arrivals, disruption alerts, step-by-step navigation, fare comparisons, and journey-saving features such as Get Me Somewhere, Go, and Citymapper CLUB (its paid premium subscription). In March 2023 Citymapper was acquired by Via Transportation, the New York-based TransitTech company that supplies on-demand transit, paratransit, and network-planning software to cities and transit agencies; Via integrates Citymapper as the rider-facing layer of its end-to-end transit platform alongside Remix (network planning) and Via's own on-demand operations software. Citymapper additionally offers a B2B advertising platform (ads.citymapper.com)
  targeting urban commuters. Citymapper previously published a self-service Directions API, a Navigation SDK (iOS, Android, Web), and Travel Time / Routing endpoints, but discontinued all self-serve developer products on 23 June 2023; remaining transit-data and routing integrations are now delivered under enterprise contracts through Via Transportation rather than via a public developer portal. There is no current public OpenAPI specification, self-serve API key, or open-access developer documentation for Citymapper.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/citymapper.png
layout: provider
modified: '2026-05-25'
name: Citymapper
nav: Providers
network: true
overview: 'Citymapper is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Transit, Urban Mobility, Journey Planning, Routing, and Public Transportation.


  Citymapper''s developer surface includes GitHub presence, engineering blog, and 18 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.52
      facet: regulatory
      mean: 17.9
      score: 1.1
      weight: 0.15
    base: 5.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.38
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
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - north-america
    - united-kingdom-ireland
  previous_composite: 3.4
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/citymapper/citymapper-2026-06-20T174427.png
security:
- kind: domain-security
  name: Citymapper Domain Security
  slug: citymapper-domain-security
  summary_line: TLSv1.3 · DMARC
slug: citymapper
tags:
- Transit
- Urban Mobility
- Journey Planning
- Routing
- Public Transportation
- Multi-Modal
- Real-Time Arrivals
- Micromobility
- Navigation
- Mobility As A Service
- Mapping
- Consumer App
- Transit Tech
- Via Transportation
- Mobility
website: https://citymapper.com
---
