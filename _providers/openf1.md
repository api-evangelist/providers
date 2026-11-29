---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: OpenF1 Agentic Access
  operation_count: 13
  slug: openf1-agentic-access
  summary_line: 13 operations
api_count: 1
apis:
- baseURL: https://api.openf1.org/v1
  baseurl_source: declared
  description: The Drivers API from OpenF1 — 1 operation(s) for drivers.
  name: OpenF1 Drivers API
  slug: openf1-drivers-api
- baseURL: https://api.openf1.org/v1
  baseurl_source: declared
  description: The Laps API from OpenF1 — 1 operation(s) for laps.
  name: OpenF1 Laps API
  slug: openf1-laps-api
- baseURL: https://api.openf1.org/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Meetings API from OpenF1 — 1 operation(s) for meetings.
  name: OpenF1 Meetings API
  slug: openf1-meetings-api
- baseURL: https://api.openf1.org/v1
  baseurl_source: declared
  description: The Pit API from OpenF1 — 1 operation(s) for pit.
  name: OpenF1 Pit API
  slug: openf1-pit-api
- baseURL: https://api.openf1.org/v1
  baseurl_source: declared
  description: The Position API from OpenF1 — 2 operation(s) for position.
  name: OpenF1 Position API
  slug: openf1-position-api
- baseURL: https://api.openf1.org/v1
  baseurl_source: declared
  description: The RaceControl API from OpenF1 — 1 operation(s) for racecontrol.
  name: OpenF1 RaceControl API
  slug: openf1-racecontrol-api
- baseURL: https://api.openf1.org/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Sessions API from OpenF1 — 1 operation(s) for sessions.
  name: OpenF1 Sessions API
  slug: openf1-sessions-api
- baseURL: https://api.openf1.org/v1
  baseurl_source: declared
  description: The Stints API from OpenF1 — 1 operation(s) for stints.
  name: OpenF1 Stints API
  slug: openf1-stints-api
- baseURL: https://api.openf1.org/v1
  baseurl_source: declared
  description: The TeamRadio API from OpenF1 — 1 operation(s) for teamradio.
  name: OpenF1 TeamRadio API
  slug: openf1-teamradio-api
- baseURL: https://api.openf1.org/v1
  baseurl_source: declared
  description: The Telemetry API from OpenF1 — 2 operation(s) for telemetry.
  name: OpenF1 Telemetry API
  slug: openf1-telemetry-api
- baseURL: https://api.openf1.org/v1
  baseurl_source: declared
  description: The Weather API from OpenF1 — 1 operation(s) for weather.
  name: OpenF1 Weather API
  slug: openf1-weather-api
artifact_total: 34
collections:
- collection_type: open
  name: OpenF1 Drivers API
  slug: open-openf1-drivers-api
- collection_type: open
  name: OpenF1 Drivers Laps API
  slug: open-openf1-laps-api
- collection_type: open
  name: OpenF1 Drivers Meetings API
  slug: open-openf1-meetings-api
- collection_type: open
  name: OpenF1 Drivers Pit API
  slug: open-openf1-pit-api
- collection_type: open
  name: OpenF1 Drivers Position API
  slug: open-openf1-position-api
- collection_type: open
  name: OpenF1 Drivers RaceControl API
  slug: open-openf1-racecontrol-api
- collection_type: open
  name: OpenF1 Drivers Sessions API
  slug: open-openf1-sessions-api
- collection_type: open
  name: OpenF1 Drivers Stints API
  slug: open-openf1-stints-api
- collection_type: open
  name: OpenF1 Drivers TeamRadio API
  slug: open-openf1-teamradio-api
- collection_type: open
  name: OpenF1 Drivers Telemetry API
  slug: open-openf1-telemetry-api
- collection_type: open
  name: OpenF1 Drivers Weather API
  slug: open-openf1-weather-api
- collection_type: open
  name: OpenF1 API
  slug: open-openf1
common:
- group: commercial
  href: https://artifacts.apis.io/openf1/plans/openf1-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openf1-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/openf1/rate-limits/openf1-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openf1-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openf1/finops/openf1-finops.yml
  title: ''
  type: FinOps
  url: finops/openf1-finops.yml
- group: company
  title: ''
  type: Website
  url: https://openf1.org
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/br-g/openf1/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/br-g/openf1/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/br-g/openf1/blob/main/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/openf1/agentic-access/openf1-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openf1-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/openf1/security/openf1-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openf1-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://openf1.org/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/br-g/openf1
created: '2025-02-06'
description: OpenF1 is a free and open-source API providing real-time and historical Formula 1 data including car telemetry, lap timings, race control messages, weather, pit stops, team radio, and championship standings.
finops:
- has_sources: false
  method: generated
  name: OpenF1 Finops
  primary_unit: request
  service_category: API
  slug: openf1-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openf1.png
json_schemas:
- name: OpenF1 Car Telemetry
  property_count: 10
  slug: openf1-cardata
- name: OpenF1 Driver
  property_count: 12
  slug: openf1-driver
- name: OpenF1 Lap
  property_count: 13
  slug: openf1-lap
- name: OpenF1 Session
  property_count: 15
  slug: openf1-session
jsonld:
- class_count: 0
  name: Openf1 Context
  property_count: 5
  slug: openf1-context
layout: provider
modified: '2026-09-16'
name: OpenF1
nav: Providers
network: true
overview: 'OpenF1 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Drivers API, Laps API, Meetings API, and 8 more. Tagged areas include Formula 1, Motorsports, Telemetry, Real-Time, and Sports.


  The OpenF1 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpenF1''s developer surface includes documentation and 10 more developer resources.'
plans:
- name: OpenF1 Plans Pricing
  plan_count: 3
  slug: openf1-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 5
  name: OpenF1 Rate Limits
  slug: openf1-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: OpenF1 — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: openf1-jsonschema-spectral-rules
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 15.1
      score: 4.9
      weight: 0.15
    base: 28.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.19
  coverage:
    artifact_dirs: 13
    catalog_earned: 60.3
    catalog_earned_first_party: 0.0
    catalog_gap: 54.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 57.4
    developer_ergonomics: 9.5
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 27.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/openf1/openf1-2026-06-20T190958.png
security:
- kind: domain-security
  name: OpenF1 Domain Security
  slug: openf1-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: openf1
tags:
- Formula 1
- Motorsports
- Telemetry
- Real-Time
- Sports
website: https://openf1.org
---
