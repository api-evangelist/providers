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
  type: Website
  url: https://www.juxta.com/
- group: company
  title: ''
  type: Blog
  url: https://www.juxta.com/blog
- group: start
  title: ''
  type: Login
  url: https://portal.juxta.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.juxta.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.juxta.com/terms
- group: agent
  href: https://artifacts.apis.io/juxta/llms/juxta-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/juxta-llms.txt
- group: auth
  href: https://artifacts.apis.io/juxta/security/juxta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/juxta-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/juxta/terms/juxta-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/juxta-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/juxta/privacy/juxta-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/juxta-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/juxta/eligibility/juxta-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/juxta-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/juxta/data-license/juxta-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/juxta-data-license.yml
created: '2026-07-17'
description: Juxta is a San Francisco positioning-technology company building a hardware-free Universal Positioning System (UPS) that delivers real-time indoor and outdoor tracking for people, assets, and robots with sub-meter accuracy indoors and roughly 3-meter accuracy outdoors. Rather than relying on satellites, beacons, or cameras, Juxta uses the inertial (IMU) sensors already present in mobile devices, robots, and machinery combined with machine-learning "synthetic fingerprinting" to map and track subjects in GPS-denied environments such as warehouses, hospitals, underground facilities, and battlefields. Its drag-and-drop deployment ingests a floorplan, satellite image, or CAD file and goes live in hours, priced by mapped area and assets tracked. Juxta serves defense, logistics and robotics, and healthcare, and is backed by Y Combinator and other early-stage investors. Access today is through a partner portal and booked demo; no public developer API is documented.
image: https://www.juxta.com/favicon.png
layout: provider
modified: '2026-07-19'
name: Juxta
nav: Providers
network: true
overview: 'Juxta is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Positioning, Location, Geospatial, and Indoor Positioning.


  Juxta''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 14.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.57
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/juxta/juxta-2026-07-25T223347.png
security:
- kind: domain-security
  name: Juxta Domain Security
  slug: juxta-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: juxta
tags:
- Company
- Positioning
- Location
- Geospatial
- Indoor Positioning
- Asset Tracking
- Navigation
- Robotics
- Defense
- Logistics
- Healthcare
website: https://www.juxta.com/
---
