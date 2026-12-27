---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ISS Location API (Open Notify) Agentic Access
  operation_count: 4
  slug: iss-api-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- description: Returns a JSON object containing the total count of humans currently in space and an array of crew member objects, each with the person's name and the spacecraft they are aboard. Covers all crewed spa
  name: People in Space Right Now
  slug: astronauts-in-space
- baseURL: http://api.open-notify.org
  baseurl_source: declared
  conformant_ops: 2
  description: Endpoints for retrieving information about humans currently in space
  name: ISS Location API (Open Notify) Astronauts API
  slug: iss-api-astronauts-api
- baseURL: http://api.open-notify.org
  baseurl_source: declared
  conformant_ops: 0
  description: Endpoints for retrieving the current position of the International Space Station
  name: ISS Location API (Open Notify) ISS Location API
  slug: iss-api-iss-location-api
artifact_total: 16
collections:
- collection_type: open
  name: ISS Location API (Open Notify) Astronauts API
  slug: open-iss-api-astronauts-api
- collection_type: open
  name: API (Open Notify) Astronauts ISS Location API
  slug: open-iss-api-iss-location-api
common:
- group: commercial
  href: https://artifacts.apis.io/iss-api/plans/iss-api-plans.yml
  title: ''
  type: Plans
  url: plans/iss-api-plans.yml
- group: operate
  href: https://artifacts.apis.io/iss-api/rate-limits/iss-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/iss-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/iss-api/finops/iss-api-finops.yml
  title: ''
  type: FinOps
  url: finops/iss-api-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/open-notify/Open-Notify-API/issues
- group: agent
  href: https://artifacts.apis.io/iss-api/agentic-access/iss-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/iss-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/iss-api/security/iss-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iss-api-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://open-notify.org/
- group: docs
  title: ''
  type: Documentation
  url: http://open-notify.org/Open-Notify-API/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/open-notify/Open-Notify-API
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/open-notify
- group: docs
  title: ''
  type: ReadTheDocs
  url: https://open-notify-api.readthedocs.io/en/latest/
- group: commercial
  title: ''
  type: License
  url: https://github.com/open-notify/Open-Notify-API/blob/master/LICENSE
created: '2026-06-13'
description: Open Notify is a free, open-source project by Nathan Bergey that exposes real-time NASA and ISS data as simple REST endpoints. The service provides the current latitude and longitude of the International Space Station (updated every five seconds as the ISS travels at roughly 28,000 km/h), a count and roster of all humans currently in space across all spacecraft, and historical ISS pass-time predictions for any point on Earth. All endpoints are unauthenticated, return JSON, and are free to use without registration. The ISS pass-time prediction endpoint has been retired; the location and astronaut endpoints remain live and operational.
examples:
- key_count: 3
  name: Astronauts Response
  slug: astronauts-response
- key_count: 3
  name: Iss Location Response
  slug: iss-location-response
finops:
- has_sources: true
  method: generated
  name: ISS Location API (Open Notify) Finops
  primary_unit: request
  service_category: Public Open Data / Space Technology
  slug: iss-api-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/iss-api.png
json_schemas:
- name: Astronauts Response
  property_count: 3
  slug: astronauts-response
- name: ISS Location Response
  property_count: 3
  slug: iss-location-response
jsonld:
- class_count: 0
  name: context Context
  property_count: 9
  slug: context
layout: provider
modified: '2026-06-13'
name: ISS Location API (Open Notify)
nav: Providers
network: true
overview: 'ISS Location API (Open Notify) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Astronauts API, ISS Location API, and 1 more. Tagged areas include Space, ISS, International Space Station, NASA, and Location.


  The ISS Location API (Open Notify) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ISS Location API (Open Notify)''s developer surface includes documentation and 11 more developer resources.'
plans:
- name: ISS Location API (Open Notify) Plans
  plan_count: 1
  slug: iss-api-plans
random_paper: 14
rate_limits:
- limit_count: 2
  name: ISS Location API (Open Notify) Rate Limits
  slug: iss-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: ISS Location API (Open Notify) — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: iss-api-jsonschema-spectral-rules
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 26.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.2
  coverage:
    artifact_dirs: 16
    catalog_earned: 52.3
    catalog_earned_first_party: 0.0
    catalog_gap: 62.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 9.8
    contract_quality: 53.7
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 25.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/iss-api/iss-api-2026-06-20T183624.png
security:
- kind: domain-security
  name: ISS Location API (Open Notify) Domain Security
  slug: iss-api-domain-security
  summary_line: DMARC
slug: iss-api
tags:
- Space
- ISS
- International Space Station
- NASA
- Location
- Geolocation
- Astronauts
- Real-Time
- Open Source
- Public APIs
- Free
website: http://open-notify.org/
---
