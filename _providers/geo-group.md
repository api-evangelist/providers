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
api_count: 1
apis:
- description: 'BI Incorporated, acquired by GEO Group in 2011, is the technology subsidiary that builds and operates the electronic monitoring stack used across community supervision and ICE''s Intensive Supervision '
  name: BI Incorporated
  slug: bi-incorporated
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/geo-group/security/geo-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geo-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.geogroup.com
- group: other
  title: ''
  type: Customers
  url: https://www.geogroup.com/Services
- group: company
  title: ''
  type: Careers
  url: https://www.geogroup.com/Careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/the-geo-group-inc-
- group: company
  title: ''
  type: Newsroom
  url: https://www.geogroup.com/Newsroom
- group: company
  title: ''
  type: Blog
  url: https://www.geogroup.com/geo-news/
created: '2026-05-23'
description: 'The GEO Group, Inc. (NYSE: GEO) is a publicly traded private corrections and community supervision company headquartered in Boca Raton, Florida. Founded in 1984 as Wackenhut Corrections Corporation and rebranded in 2004, it is the largest private prison operator in the United States and a primary contractor to U.S. Immigration and Customs Enforcement (ICE), the U.S. Marshals Service, the Federal Bureau of Prisons, and numerous state departments of corrections. As of 2024 the company owned or managed approximately 80,000 beds across roughly 99 facilities and reported $2.424 billion in revenue. Its wholly owned subsidiary BI Incorporated operates the federal Intensive Supervision Appearance Program (ISAP) and builds the ankle monitors, GPS trackers, voice-verification systems and SmartLINK smartphone app used to monitor people in immigration proceedings and community supervision. GEO Group publishes no public developer API and has no GitHub presence; the only "platform" surfaces
  it exposes are customer-facing operational systems (BI TotalAccess for officers, BI SmartLINK for supervised individuals) used inside its own contracts. This repository documents the corporate footprint, the technology subsidiary, and the public-record controversies surrounding the firm under the second Trump administration''s 2025+ ICE detention expansion, for purposes of the API Evangelist network''s coverage of API absence in sensitive sectors.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/geo-group.png
layout: provider
modified: '2026-07-25'
name: The GEO Group
nav: Providers
network: true
overview: 'The GEO Group is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Corrections, Private Prisons, Immigration Detention, Electronic Monitoring, and Surveillance.


  The GEO Group''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 9.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.84
  coverage:
    artifact_dirs: 4
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 58.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 7.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/geo-group/geo-group-2026-06-20T181746.png
security:
- kind: domain-security
  name: The GEO Group Domain Security
  slug: geo-group-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: geo-group
tags:
- Corrections
- Private Prisons
- Immigration Detention
- Electronic Monitoring
- Surveillance
- Public Company
website: https://www.geogroup.com
---
