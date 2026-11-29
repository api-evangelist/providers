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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: The Fleetmatics Reveal API - delivered through the Fleetmatics Integration Manager (FIM) / Reveal Integration Services - exposes REST endpoints for vehicles, drivers, real-time and historical GPS posi
  name: Fleetmatics Reveal API
  slug: fleetmatics-reveal-api
artifact_total: 2
common:
- group: other
  title: ''
  type: ParentCompany
  url: https://apis.io/providers/verizon/
- group: auth
  href: https://artifacts.apis.io/fleetmatics/security/fleetmatics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fleetmatics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.verizonconnect.com/solutions/gps-fleet-tracking-software/#fleetmatics
- group: start
  title: ''
  type: DeveloperPortal
  url: https://reveal-help.verizonconnect.com/hc/en-us/articles/10933751995539-Developer-portal-overview
- group: docs
  title: ''
  type: Documentation
  url: https://reveal-help.verizonconnect.com/hc/en-us/sections/5491620930451-API-integrations
- group: docs
  title: ''
  type: APIReference
  url: https://fim.us.fleetmatics.com/apis
- group: operate
  title: ''
  type: Support
  url: https://support.verizonconnect.com/
- group: agent
  href: https://artifacts.apis.io/fleetmatics/llms/fleetmatics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fleetmatics-llms.txt
created: '2026-07-17'
description: Fleetmatics was a fleet management, telematics, and GPS vehicle tracking SaaS company whose Reveal platform tracked commercial vehicles, drivers, and mobile assets for small and mid-sized fleets. Founded in Dublin and later headquartered in Massachusetts, Fleetmatics IPO'd on the NYSE in 2012 and was acquired by Verizon in 2016 for about USD 2.4 billion, becoming the core of Verizon Connect. Its Reveal platform exposes a documented REST API and webhook suite - the Fleetmatics Integration Manager (FIM) / Reveal Integration Services APIs - covering vehicles, drivers, GPS positions and history, trips and segments, driver status and safety, hours-of-service logbooks, geofences (places), groups, and non-powered asset tracking. The API gateway still runs on Fleetmatics-branded hosts (fim.api.us.fleetmatics.com); access is gated to Reveal customers and approved integration partners who request Integration Manager and Reveal REST credentials before calling the documented endpoints.
  The Fleetmatics brand now redirects to Verizon Connect.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fleetmatics.png
layout: provider
modified: '2026-07-19'
name: Fleetmatics
nav: Providers
network: true
overview: 'Fleetmatics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fleet Management, Telematics, GPS Tracking, Vehicle Tracking, and Fleet Tracking.


  Fleetmatics'' developer surface includes documentation, API reference, support, and 5 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 13.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.26
  coverage:
    artifact_dirs: 4
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 31.0
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fleetmatics/fleetmatics-2026-07-25T214737.png
security:
- kind: domain-security
  name: Fleetmatics Domain Security
  slug: fleetmatics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fleetmatics
tags:
- Fleet Management
- Telematics
- GPS Tracking
- Vehicle Tracking
- Fleet Tracking
- Logistics
- Verizon
- Fleetmatics
website: https://www.verizonconnect.com/solutions/gps-fleet-tracking-software/#fleetmatics
---
