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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  title: Facebook
  type: ParentCompany
  url: https://apis.io/providers/facebook/
- group: auth
  href: https://artifacts.apis.io/gowalla/security/gowalla-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gowalla-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gowalla.com
- group: other
  title: ''
  type: LandingPage
  url: https://gowalla.framer.website/
- group: other
  title: ''
  type: X
  url: https://twitter.com/gowalla
created: '2026-07-17'
description: Gowalla is a location-based social check-in application that lets people keep up with their friends in the real world by checking in at places, sharing their location, and collecting stamps and passport-style travel memories. Originally launched in 2007 as a pioneering location-based social game, Gowalla was acquired by Facebook in 2011 and wound down in 2012, then relaunched by founder Josh Williams in March 2023 as an iOS app before active development was paused in April 2023. The app remains available on the App Store and continues to operate on a limited basis, recruiting early testers through its Street Team program. Gowalla historically published a Check-In API with OAuth 2 support (2010), but no public developer API, SDK, or documentation is available today. This profile was surfaced as a portfolio company of GV (Google Ventures) and added to the API Evangelist network as a consumer-sector lead.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gowalla.png
layout: provider
modified: '2026-07-19'
name: Gowalla
nav: Providers
network: true
overview: Gowalla is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Location, Social, and Check-in.
random_paper: 23
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.72
  coverage:
    artifact_dirs: 2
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Gowalla Domain Security
  slug: gowalla-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: gowalla
tags:
- Company
- Consumer
- Location
- Social
- Check-in
- Mobile
- Geolocation
- Maps
website: https://gowalla.com
---
