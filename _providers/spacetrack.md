---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Space-Track Agentic Access
  operation_count: 22
  slug: spacetrack-agentic-access
  summary_line: 22 operations · 1 acting
api_count: 1
apis:
- baseURL: https://www.space-track.org
  baseurl_source: spec
  description: Launch sites, boxscore, announcements, and other reference data
  name: Space-Track Ancillary API
  slug: spacetrack-ancillary-api
- baseURL: https://www.space-track.org
  baseurl_source: spec
  description: Session-based authentication via cookie
  name: Space-Track Authentication API
  slug: spacetrack-authentication-api
- baseURL: https://www.space-track.org
  baseurl_source: spec
  description: Spaceflight safety conjunction data messages (CDM)
  name: Space-Track Conjunction Data API
  slug: spacetrack-conjunction-data-api
- baseURL: https://www.space-track.org
  baseurl_source: spec
  description: Satellite reentry and decay predictions
  name: Space-Track Decay Predictions API
  slug: spacetrack-decay-predictions-api
- baseURL: https://www.space-track.org
  baseurl_source: spec
  description: Current and historical SGP4 keplerian element sets (TLE/OMM)
  name: Space-Track General Perturbations API
  slug: spacetrack-general-perturbations-api
- baseURL: https://www.space-track.org
  baseurl_source: spec
  description: Catalog metadata for all tracked Earth-orbiting objects
  name: Space-Track Satellite Catalog API
  slug: spacetrack-satellite-catalog-api
- baseURL: https://www.space-track.org
  baseurl_source: spec
  description: Reentry tracking and impact prediction messages (TIP)
  name: Space-Track Tracking and Impact Prediction API
  slug: spacetrack-tracking-and-impact-prediction-api
artifact_total: 28
collections:
- collection_type: open
  name: Space-Track Ancillary API
  slug: open-spacetrack-ancillary-api
- collection_type: open
  name: Space-Track Ancillary Authentication API
  slug: open-spacetrack-authentication-api
- collection_type: open
  name: Space-Track Ancillary Conjunction Data API
  slug: open-spacetrack-conjunction-data-api
- collection_type: open
  name: Space-Track Ancillary Decay Predictions API
  slug: open-spacetrack-decay-predictions-api
- collection_type: open
  name: Space-Track Ancillary General Perturbations API
  slug: open-spacetrack-general-perturbations-api
- collection_type: open
  name: Space-Track Ancillary Satellite Catalog API
  slug: open-spacetrack-satellite-catalog-api
- collection_type: open
  name: Space-Track Ancillary Tracking and Impact Prediction API
  slug: open-spacetrack-tracking-and-impact-prediction-api
common:
- group: company
  title: ''
  type: Website
  url: https://space-track.org
- group: agent
  href: https://artifacts.apis.io/spacetrack/agentic-access/spacetrack-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spacetrack-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spacetrack/security/spacetrack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spacetrack-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/spacetrack/authentication/spacetrack-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spacetrack-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.space-track.org
- group: docs
  title: ''
  type: Documentation
  url: https://www.space-track.org/documentation
- group: start
  title: ''
  type: Login
  url: https://www.space-track.org/auth/login
- group: other
  title: ''
  type: Registration
  url: https://www.space-track.org/auth/createAccount
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.space-track.org/documentation#user-agreement
- group: operate
  title: ''
  type: Contact
  url: https://www.space-track.org/contactus/
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/spacetrack/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/spacetrack/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/spacetrack/refs/heads/main/finops/finops.yml
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/spacetrack/refs/heads/main/openapi/openapi.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/spacetrack/refs/heads/main/json-ld/context.jsonld
created: '2026-06-13'
description: US military space surveillance REST API providing Two-Line Element (TLE) sets, conjunction data messages, orbital element sets, satellite catalog data, and decay predictions for tracked satellites and debris operated by the 18th Space Control Squadron.
examples:
- key_count: 4
  name: Cdm Query
  slug: cdm-query
- key_count: 3
  name: Gp Iss
  slug: gp-iss
- key_count: 4
  name: Login
  slug: login
- key_count: 3
  name: Satcat Query
  slug: satcat-query
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://www.space-track.org/favicon.ico
json_schemas:
- name: GP Record
  property_count: 33
  slug: gp-record
- name: SATCAT Record
  property_count: 24
  slug: satcat-record
jsonld:
- class_count: 0
  name: context Context
  property_count: 43
  slug: context
layout: provider
modified: '2026-09-16'
name: Space-Track
nav: Providers
network: true
overview: 'Space-Track publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Ancillary API, Authentication API, Conjunction Data API, and 4 more. Tagged areas include Space, Satellite, TLE, Orbital Data, and Space Surveillance.


  The Space-Track catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Space-Track''s developer surface includes authentication, developer portal, documentation, and 12 more developer resources.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 17
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Space-Track — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: spacetrack-jsonschema-spectral-rules
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.36
  coverage:
    artifact_dirs: 16
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 9.8
    contract_quality: 69.9
    developer_ergonomics: 30.2
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 34.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/spacetrack/spacetrack-2026-06-20T194237.png
security:
- kind: authentication
  name: Space-Track Authentication
  slug: spacetrack-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Space-Track Domain Security
  slug: spacetrack-domain-security
  summary_line: TLSv1.3
slug: spacetrack
tags:
- Space
- Satellite
- TLE
- Orbital Data
- Space Surveillance
- Debris Tracking
- Conjunction Data
- US Military
website: https://space-track.org
---
