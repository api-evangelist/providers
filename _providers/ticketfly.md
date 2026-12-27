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
  href: https://artifacts.apis.io/ticketfly/security/ticketfly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ticketfly-domain-security.yml
- group: other
  title: Eventbrite
  type: ParentCompany
  url: https://apis.io/providers/eventbrite/
- group: company
  title: ''
  type: Website
  url: https://www.ticketfly.com/
created: '2026-07-17'
description: 'Ticketfly was a San Francisco-based event-ticketing platform for independent music venues, promoters, and festivals, founded in 2008. It was acquired by Eventbrite in 2017 and, following a June 2018 data breach, was shut down in November 2018 with its music-oriented features folded into Eventbrite Music. The company is defunct: as of 2026 every Ticketfly host (www.ticketfly.com, developer.ticketfly.com) returns HTTP 301 redirects to eventbrite.com. No independent Ticketfly API, developer portal, documentation, or specification survives. This profile is retained as a historical/acquired-company record; there is no live API surface to enrich.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ticketfly.png
layout: provider
modified: '2026-07-21'
name: Ticketfly
nav: Providers
network: true
overview: Ticketfly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Event, Ticketing, and Music.
random_paper: 15
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 3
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
    discoverability: 0.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  lifecycle: defunct
  previous_composite: 0.0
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
screenshot: https://apis.io/screenshots/ticketfly/ticketfly-2026-09-02T163704.png
security:
- kind: domain-security
  name: Ticketfly Domain Security
  slug: ticketfly-domain-security
  summary_line: DMARC
slug: ticketfly
tags:
- Company
- Consumer
- Event
- Ticketing
- Music
- Defunct
- Acquired
website: https://www.ticketfly.com/
---
