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
  href: https://artifacts.apis.io/tekever/security/tekever-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tekever-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tekever.com
- group: other
  title: ''
  type: Platforms
  url: https://www.tekever.com/platforms/
- group: other
  title: ''
  type: Missions
  url: https://www.tekever.com/missions/
- group: other
  title: ''
  type: AR3
  url: https://www.tekever.com/platforms/ar3/
- group: other
  title: ''
  type: AR5
  url: https://www.tekever.com/platforms/ar5/
- group: other
  title: ''
  type: ARX
  url: https://www.tekever.com/platforms/arx/
- group: other
  title: ''
  type: ATLAS
  url: https://www.tekever.com/atlas/
- group: company
  title: ''
  type: About
  url: https://www.tekever.com/about/
- group: company
  title: ''
  type: News
  url: https://www.tekever.com/news/
- group: company
  title: ''
  type: Careers
  url: https://careers.tekever.com/
- group: operate
  title: ''
  type: Contact
  url: https://www.tekever.com/contact/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tekever/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/tekever
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@TEKEVER
- group: company
  title: ''
  type: Blog
  url: https://www.tekever.com/news/feed/
created: '2026-05-24'
description: Tekever is a multinational defence technology company headquartered in Lisbon, Portugal, with operations in the United Kingdom (Bath and a planned large-scale drone production facility in Swindon), France (Toulouse and Cahors), and the United States (Fayetteville, North Carolina). Founded in 2001, the company specialises in AI-driven autonomy for civil and defence missions, with its core business centred on long-endurance Unmanned Aerial Systems (UAS) used for Intelligence, Surveillance, and Reconnaissance (ISR), maritime surveillance, and electronic warfare. Its flagship platforms include the AR3, a configurable medium-range tactical UAS (designated StormShroud in service with the UK Royal Air Force), the AR5, a SATCOM-enabled long-endurance maritime and land ISR aircraft, and the ARX, a next-generation system positioned as the company's game changer. These platforms are paired with ATLAS, Tekever's real-time intelligence-as-a-service platform that fuses sensor and satellite
  data into actionable mission intelligence. Tekever drones are operated by the UK Ministry of Defence, the British Army, the Armed Forces of Ukraine (with the UK having committed approximately £270 million in Tekever UAVs for Ukraine since the start of the Russian invasion), the European Maritime Safety Agency under a €30 million contract, the French Ministry of Armed Forces (CNES/DGA), Portugal, and NATO. The company also develops satellite technology and Synthetic Aperture Radar (SAR) capabilities to extend its intelligence services beyond the airborne domain. Tekever's revenue model is built on government and defence contracts, platform sales, and managed ISR-as-a-service offerings; it does not publish a public developer API, SDK, or open-source release, and engagement with the company is conducted through direct sales, government procurement, and partnership channels.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tekever.png
layout: provider
modified: '2026-05-24'
name: Tekever
nav: Providers
network: true
overview: 'Tekever is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Defense, Defense Technology, Unmanned Aerial Systems, Drones, and ISR.


  Tekever''s developer surface includes product news, YouTube channel, engineering blog, and 13 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.53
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
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - portugal
    - ukraine
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
    - france-iberia
    - united-kingdom-ireland
  previous_composite: 3.5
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
screenshot: https://apis.io/screenshots/tekever/tekever-2026-06-20T195043.png
security:
- kind: domain-security
  name: Tekever Domain Security
  slug: tekever-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tekever
tags:
- Defense
- Defense Technology
- Unmanned Aerial Systems
- Drones
- ISR
- Intelligence Surveillance Reconnaissance
- Maritime Surveillance
- Satellite
- Synthetic Aperture Radar
- Electronic Warfare
- AI Autonomy
- AR3
- AR5
- ARX
- Atlas
- Portugal
- United Kingdom
- Ukraine
website: https://www.tekever.com
---
