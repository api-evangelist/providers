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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/astranis/security/astranis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/astranis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.astranis.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.astranis.com/newsroom
- group: company
  title: ''
  type: Blog
  url: https://www.astranis.com/blog
- group: company
  title: ''
  type: Careers
  url: https://www.astranis.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.astranis.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/astranis
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Astranis
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/astranis_space/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@astranisspace
- group: other
  title: ''
  type: Programs
  url: ''
- group: other
  title: ''
  type: Customers
  url: ''
- group: other
  title: ''
  type: Funding
  url: ''
- group: auth
  title: ''
  type: Authentication
  url: ''
- group: auth
  title: ''
  type: Compliance
  url: ''
- group: other
  title: ''
  type: Facilities
  url: ''
created: '2026-05-23'
description: Astranis designs, manufactures, and operates small, dedicated geostationary communications satellites known as MicroGEO. Each spacecraft uses radiation-hardened digital payload technology to deliver dedicated broadband capacity to specific countries, telecom operators, enterprise users, and the U.S. government. Astranis is a satellite operator and manufacturer rather than an API provider; it does not publish a public developer API.
features:
- description: Small, radiation-hardened geostationary communications satellite weighing a few hundred kilograms, delivering dedicated broadband capacity.
  name: MicroGEO Satellite
- description: Digital signal processor payload reprogrammable on orbit to adapt frequencies, beam shapes, and waveforms.
  name: Software-Defined Radio Payload
- description: Each satellite serves a single country, telecom operator, or enterprise customer rather than sharing capacity across regions.
  name: Dedicated Capacity
- description: Production cadence designed for faster delivery than traditional multi-ton GEO spacecraft.
  name: Rapid Deployment
- description: Protected tactical communications capability under U.S. Space Force contracts.
  name: Jam-Resistant Communications
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/astranis.png
layout: provider
modified: '2026-05-23'
name: Astranis
nav: Providers
network: true
overview: 'Astranis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Aerospace, Satellite Communications, Geostationary Orbit, MicroGEO, and Broadband.


  Astranis'' developer surface includes engineering blog, YouTube channel, authentication, and 7 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 8.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.36
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 8.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/astranis/astranis-2026-06-20T172509.png
security:
- kind: domain-security
  name: Astranis Domain Security
  slug: astranis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: astranis
tags:
- Aerospace
- Satellite Communications
- Geostationary Orbit
- MicroGEO
- Broadband
- Defense
- SATCOM
- Satellite
use_cases:
- description: Dedicated broadband connectivity for nations and regional telecom operators such as Chunghwa Telecom (Taiwan), Thaicom, Anuvu, and Orbits.
  name: National Broadband
- description: Protected, jam-resistant satellite communications for the U.S. Space Force and allied governments.
  name: Government and Defense SATCOM
- description: Mobility connectivity through partners such as Anuvu.
  name: In-Flight and Maritime Connectivity
- description: Dedicated capacity for enterprise and remote-site connectivity.
  name: Enterprise Connectivity
website: https://www.astranis.com/
---
