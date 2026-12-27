---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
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
    delegated_identity: documented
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: VATSIM Agentic Access
  operation_count: 34
  slug: vatsim-agentic-access
  summary_line: 34 operations · 2 acting
api_count: 8
apis:
- baseURL: https://api.vatsim.net/v2/events
  baseurl_source: declared
  description: Delivers information about upcoming events on the VATSIM network, including dates, times, organizers, airports, routes, and banner images. Publicly accessible without authentication and provides listi
  name: VATSIM Events API
  slug: vatsim-events-api
- baseURL: https://metar.vatsim.net
  baseurl_source: declared
  description: Grants access to real-time METAR weather information for airports around the world. Accepts single or comma-delimited ICAO airport codes, supports a special "all" value for bulk retrieval, and returns
  name: VATSIM METAR API
  slug: vatsim-metar-api
- description: OAuth 2.0 single sign-on authentication service for VATSIM members. Enables third-party applications and VATSIM organizations to authenticate users and access authorized profile data including full na
  name: VATSIM Connect API
  slug: vatsim-connect-api
- description: Provides real-time connection information for individual VATSIM users, delivering live session data for a given VATSIM member. Publicly accessible without authentication.
  name: VATSIM Slurper API
  slug: vatsim-slurper-api
- baseURL: https://api.vatsim.net/v2
  baseurl_source: declared
  description: The Airport info API from VATSIM — 2 operation(s) for airport info.
  name: VATSIM Airport info API
  slug: vatsim-airport-info-api
- baseURL: https://api.vatsim.net/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The atc API from VATSIM — 2 operation(s) for atc.
  name: VATSIM Atc API
  slug: vatsim-atc-api
- baseURL: https://api.vatsim.net/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Audio API from VATSIM — 2 operation(s) for audio.
  name: VATSIM Audio API
  slug: vatsim-audio-api
- baseURL: https://api.vatsim.net/v2
  baseurl_source: declared
  description: The community API from VATSIM — 1 operation(s) for community.
  name: VATSIM Community API
  slug: vatsim-community-api
- baseURL: https://api.vatsim.net/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Data feed API from VATSIM — 1 operation(s) for data feed.
  name: VATSIM Data feed API
  slug: vatsim-data-feed-api
- baseURL: https://api.vatsim.net/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Event info API from VATSIM — 6 operation(s) for event info.
  name: VATSIM Event info API
  slug: vatsim-event-info-api
- baseURL: https://api.vatsim.net/v2
  baseurl_source: declared
  description: The Events API from VATSIM — 2 operation(s) for events.
  name: VATSIM Events API
  slug: vatsim-events-api
- baseURL: https://api.vatsim.net/v2
  baseurl_source: declared
  conformant_ops: 4
  description: The members API from VATSIM — 7 operation(s) for members.
  name: VATSIM Members API
  slug: vatsim-members-api
- baseURL: https://api.vatsim.net/v2
  baseurl_source: declared
  description: The METAR API from VATSIM — 1 operation(s) for metar.
  name: VATSIM METAR API
  slug: vatsim-metar-api
- baseURL: https://api.vatsim.net/v2
  baseurl_source: declared
  description: The orgs API from VATSIM — 2 operation(s) for orgs.
  name: VATSIM Orgs API
  slug: vatsim-orgs-api
- baseURL: https://api.vatsim.net/v2
  baseurl_source: declared
  conformant_ops: 3
  description: The Servers API from VATSIM — 3 operation(s) for servers.
  name: VATSIM Servers API
  slug: vatsim-servers-api
- baseURL: https://api.vatsim.net/v2
  baseurl_source: declared
  description: The User API from VATSIM — 1 operation(s) for user.
  name: VATSIM User API
  slug: vatsim-user-api
- baseURL: https://api.vatsim.net/v2
  baseurl_source: declared
  description: The Users API from VATSIM — 1 operation(s) for users.
  name: VATSIM Users API
  slug: vatsim-users-api
- baseURL: https://api.vatsim.net/v2/events
  baseurl_source: declared
  description: The OAuth2 API from VATSIM — 2 operation(s) for oauth2.
  name: VATSIM O Auth2 API
  slug: vatsim-oauth2-api
artifact_total: 40
collections:
- collection_type: open
  name: VATSIM AIP Airport info API
  slug: open-vatsim-airport-info-api
- collection_type: open
  name: VATSIM AIP Airport info atc API
  slug: open-vatsim-atc-api
- collection_type: open
  name: VATSIM AIP Airport info Audio API
  slug: open-vatsim-audio-api
- collection_type: open
  name: VATSIM AIP Airport info community API
  slug: open-vatsim-community-api
- collection_type: open
  name: VATSIM AIP Airport info Data feed API
  slug: open-vatsim-data-feed-api
- collection_type: open
  name: VATSIM AIP Airport info Event info API
  slug: open-vatsim-event-info-api
- collection_type: open
  name: VATSIM AIP Airport info Events API
  slug: open-vatsim-events-api
- collection_type: open
  name: VATSIM AIP Airport info members API
  slug: open-vatsim-members-api
- collection_type: open
  name: VATSIM AIP Airport info METAR API
  slug: open-vatsim-metar-api
- collection_type: open
  name: VATSIM AIP Airport info OAuth2 API
  slug: open-vatsim-oauth2-api
- collection_type: open
  name: VATSIM AIP Airport info orgs API
  slug: open-vatsim-orgs-api
- collection_type: open
  name: VATSIM AIP Airport info Servers API
  slug: open-vatsim-servers-api
- collection_type: open
  name: VATSIM AIP Airport info User API
  slug: open-vatsim-user-api
- collection_type: open
  name: VATSIM AIP Airport info Users API
  slug: open-vatsim-users-api
common:
- group: commercial
  href: https://artifacts.apis.io/vatsim/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/vatsim/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vatsim/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Website
  url: https://vatsim.dev
- group: agent
  href: https://artifacts.apis.io/vatsim/agentic-access/vatsim-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vatsim-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vatsim/security/vatsim-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vatsim-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vatsim/authentication/vatsim-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vatsim-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vatsim/scopes/vatsim-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/vatsim-scopes.yml
description: VATSIM (Virtual Air Traffic Simulation Network) is a global online flight simulation network providing real-time data about pilots, controllers, flight plans, and ATC positions. The VATSIM REST APIs allow developers to access live network data, member statistics, aviation weather, upcoming events, and authentication services for the simulation community.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://vatsim.net/favicon.ico
layout: provider
modified: '2026-09-16'
name: VATSIM
nav: Providers
network: true
overview: 'VATSIM publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Events API, METAR API, Airport info API, and 15 more. Tagged areas include Aviation, Flight Simulation, Air Traffic Control, Real-Time Data, and Community.


  The VATSIM catalog on APIs.io includes 1 Spectral governance ruleset.


  VATSIM''s developer surface includes authentication and 7 more developer resources.'
plans:
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 20
rate_limits:
- limit_count: 1
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: VATSIM API Rules
  rule_count: 58
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 7
  slug: vatsim-rules
scopes:
- name: VATSIM Scopes
  scope_count: 4
  slug: vatsim-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.23
  coverage:
    artifact_dirs: 16
    catalog_earned: 48.5
    catalog_earned_first_party: 0.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 53.5
    developer_ergonomics: 20.9
    discoverability: 71.4
    operational_transparency: 4.8
  previous_composite: 27.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vatsim/vatsim-2026-06-20T200846.png
security:
- kind: authentication
  name: VATSIM Authentication
  slug: vatsim-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: VATSIM Domain Security
  slug: vatsim-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: vatsim
tags:
- Aviation
- Flight Simulation
- Air Traffic Control
- Real-Time Data
- Community
website: https://vatsim.dev
---
