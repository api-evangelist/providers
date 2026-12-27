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
  href: https://artifacts.apis.io/nofence/security/nofence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nofence-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nofence.com/
- group: operate
  title: ''
  type: Support
  url: https://www.nofence.com/knowledge-hub/help-and-support
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.nofence.com/knowledge-hub/help-and-support
- group: company
  title: ''
  type: Blog
  url: https://www.nofence.com/knowledge-hub
- group: other
  title: Nofence for iOS
  type: MobileApp
  url: https://apps.apple.com/us/app/nofence/id1374817857
- group: other
  title: Nofence for Android
  type: MobileApp
  url: https://play.google.com/store/apps/details?id=com.nofence.android
created: '2026-07-17'
description: 'Nofence is a Norwegian agritech company (founded 2011, headquartered in Batnfjordsøra, Norway) that produces the world''s first commercial virtual fencing system for livestock. Solar-powered GPS collars worn by cattle, sheep and goats keep animals inside virtual pastures that farmers draw on a map, with the collar teaching animals boundaries through audio cues before a mild electric pulse. The system is operated entirely from a mobile app (iOS and Android) and a web portal, communicating over GPS and the cellular network with no base stations or buried wire. Farmers get real-time animal location, boundary/escape push notifications, herd replay, grazing-history and multi-species management. Nofence is a consumer/farmer-facing product: as of this profile it publishes a mobile app and web portal but no public developer API, SDK, or API documentation surface. It is a portfolio company of Speedinvest, added to the API Evangelist network for tracking.'
image: https://www.nofence.com/favicon.ico
layout: provider
modified: '2026-07-20'
name: Nofence
nav: Providers
network: true
overview: 'Nofence is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AgTech, Livestock, Virtual Fencing, and GPS Tracking.


  Nofence''s developer surface includes support, engineering blog, and 5 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.29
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - norway
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 4.3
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
screenshot: https://apis.io/screenshots/nofence/nofence-2026-08-07T185429.png
security:
- kind: domain-security
  name: Nofence Domain Security
  slug: nofence-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: nofence
tags:
- Company
- AgTech
- Livestock
- Virtual Fencing
- GPS Tracking
- IoT
- Agriculture
- Precision Agriculture
- Animal Welfare
- Mobile App
website: https://www.nofence.com/
---
