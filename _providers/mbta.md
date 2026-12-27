---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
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
    openapi_examples: false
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
  score: 22.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: MBTA Agentic Access
  operation_count: 22
  slug: mbta-agentic-access
  summary_line: 22 operations
api_count: 1
apis:
- baseURL: https://api-v3.mbta.com
  baseurl_source: declared
  conformant_ops: 0
  description: Service disruption communications
  name: MBTA Alerts API
  slug: mbta-alerts-api
- baseURL: https://api-v3.mbta.com
  baseurl_source: declared
  conformant_ops: 0
  description: Stop amenities such as elevators and bike racks
  name: MBTA Facilities API
  slug: mbta-facilities-api
- baseURL: https://api-v3.mbta.com
  baseurl_source: declared
  conformant_ops: 0
  description: Transit lines grouped by mode
  name: MBTA Lines API
  slug: mbta-lines-api
- baseURL: https://api-v3.mbta.com
  baseurl_source: declared
  description: Real-time arrival and departure forecasts
  name: MBTA Predictions API
  slug: mbta-predictions-api
- baseURL: https://api-v3.mbta.com
  baseurl_source: declared
  conformant_ops: 0
  description: Possible travel patterns within a route
  name: MBTA RoutePatterns API
  slug: mbta-routepatterns-api
- baseURL: https://api-v3.mbta.com
  baseurl_source: declared
  conformant_ops: 0
  description: Route information per line
  name: MBTA Routes API
  slug: mbta-routes-api
- baseURL: https://api-v3.mbta.com
  baseurl_source: declared
  description: Scheduled stop times
  name: MBTA Schedules API
  slug: mbta-schedules-api
- baseURL: https://api-v3.mbta.com
  baseurl_source: declared
  description: Operational dates and frequencies
  name: MBTA Services API
  slug: mbta-services-api
- baseURL: https://api-v3.mbta.com
  baseurl_source: declared
  description: Trip route polylines for mapping
  name: MBTA Shapes API
  slug: mbta-shapes-api
- baseURL: https://api-v3.mbta.com
  baseurl_source: declared
  description: Boarding and disembarking locations
  name: MBTA Stops API
  slug: mbta-stops-api
- baseURL: https://api-v3.mbta.com
  baseurl_source: declared
  description: Vehicle journey definitions
  name: MBTA Trips API
  slug: mbta-trips-api
- baseURL: https://api-v3.mbta.com
  baseurl_source: declared
  conformant_ops: 0
  description: Vehicle movement and position data
  name: MBTA Vehicles API
  slug: mbta-vehicles-api
artifact_total: 32
collections:
- collection_type: open
  name: MBTA V3 Alerts API
  slug: open-mbta-alerts-api
- collection_type: open
  name: MBTA V3 Alerts Facilities API
  slug: open-mbta-facilities-api
- collection_type: open
  name: MBTA V3 Alerts Lines API
  slug: open-mbta-lines-api
- collection_type: open
  name: MBTA V3 API
  slug: open-mbta-mbta-v3-api
- collection_type: open
  name: MBTA V3 Alerts Predictions API
  slug: open-mbta-predictions-api
- collection_type: open
  name: MBTA V3 Alerts RoutePatterns API
  slug: open-mbta-routepatterns-api
- collection_type: open
  name: MBTA V3 Alerts Routes API
  slug: open-mbta-routes-api
- collection_type: open
  name: MBTA V3 Alerts Schedules API
  slug: open-mbta-schedules-api
- collection_type: open
  name: MBTA V3 Alerts Services API
  slug: open-mbta-services-api
- collection_type: open
  name: MBTA V3 Alerts Shapes API
  slug: open-mbta-shapes-api
- collection_type: open
  name: MBTA V3 Alerts Stops API
  slug: open-mbta-stops-api
- collection_type: open
  name: MBTA V3 Alerts Trips API
  slug: open-mbta-trips-api
- collection_type: open
  name: MBTA V3 Alerts Vehicles API
  slug: open-mbta-vehicles-api
common:
- group: commercial
  href: https://artifacts.apis.io/mbta/plans/mbta-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mbta-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mbta/rate-limits/mbta-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mbta-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mbta/finops/mbta-finops.yml
  title: ''
  type: FinOps
  url: finops/mbta-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.mbta.com/
- group: agent
  href: https://artifacts.apis.io/mbta/agentic-access/mbta-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mbta-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mbta/security/mbta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mbta-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mbta/authentication/mbta-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mbta-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mbta
- group: start
  title: ''
  type: Portal
  url: https://www.mbta.com/developers
- group: start
  title: ''
  type: Signup
  url: https://api-v3.mbta.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mbta
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mass.gov/files/documents/2017/10/27/massdot-developers-license-agreement.pdf
- group: company
  title: ''
  type: Blog
  url: https://www.mbta.com/news/rss.xml
created: '2025-02-24'
description: The Massachusetts Bay Transportation Authority (MBTA) V3 API provides fast, easy access to MBTA schedules, alerts, and real-time information using the JSON:API format. Free API keys are available via the developer portal.
finops:
- has_sources: false
  method: generated
  name: MBTA Finops
  primary_unit: request
  service_category: API
  slug: mbta-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mbta.png
layout: provider
modified: '2026-05-19'
name: MBTA
nav: Providers
network: true
overview: 'MBTA publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Alerts API, Facilities API, Lines API, and 9 more. Tagged areas include Boston, Massachusetts, Public Transportation, Real-Time, and Transit.


  The MBTA catalog on APIs.io includes 1 Spectral governance ruleset.


  MBTA''s developer surface includes authentication, developer portal, signup flow, engineering blog, and 9 more developer resources.'
plans:
- name: MBTA Plans Pricing
  plan_count: 3
  slug: mbta-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: MBTA Rate Limits
  slug: mbta-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: MBTA API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: mbta-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 37.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.03
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 49.1
    developer_ergonomics: 51.2
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 37.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/mbta/mbta-2026-06-20T185053.png
security:
- kind: authentication
  name: MBTA Authentication
  slug: mbta-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: MBTA Domain Security
  slug: mbta-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: mbta
tags:
- Boston
- Massachusetts
- Public Transportation
- Real-Time
- Transit
website: https://www.mbta.com/
---
