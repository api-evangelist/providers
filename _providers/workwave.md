---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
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
    openapi_examples: partial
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
  score: 20.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: WorkWave Agentic Access
  operation_count: 41
  slug: workwave-agentic-access
  summary_line: 41 operations · 25 acting
api_count: 1
apis:
- baseURL: https://wwrm.workwave.com/api/v1
  baseurl_source: declared
  description: Manage the webhook callback URL for asynchronous notifications.
  name: WorkWave Callback API
  slug: workwave-callback-api
- baseURL: https://wwrm.workwave.com/api/v1
  baseurl_source: declared
  description: Manage companies.
  name: WorkWave Companies API
  slug: workwave-companies-api
- baseURL: https://wwrm.workwave.com/api/v1
  baseurl_source: declared
  description: Manage depots within a territory.
  name: WorkWave Depots API
  slug: workwave-depots-api
- baseURL: https://wwrm.workwave.com/api/v1
  baseurl_source: declared
  description: Manage the driver roster within a territory.
  name: WorkWave Drivers API
  slug: workwave-drivers-api
- baseURL: https://wwrm.workwave.com/api/v1
  baseurl_source: declared
  description: Retrieve GPS tracking and location data.
  name: WorkWave GPS API
  slug: workwave-gps-api
- baseURL: https://wwrm.workwave.com/api/v1
  baseurl_source: declared
  description: Manage orders within a territory.
  name: WorkWave Orders API
  slug: workwave-orders-api
- baseURL: https://wwrm.workwave.com/api/v1
  baseurl_source: declared
  description: Manage regions within a territory.
  name: WorkWave Regions API
  slug: workwave-regions-api
- baseURL: https://wwrm.workwave.com/api/v1
  baseurl_source: declared
  description: Retrieve optimized routes and Time of Arrival data.
  name: WorkWave Routes API
  slug: workwave-routes-api
- baseURL: https://wwrm.workwave.com/api/v1
  baseurl_source: declared
  description: List and edit territories and their planning range.
  name: WorkWave Territories API
  slug: workwave-territories-api
- baseURL: https://wwrm.workwave.com/api/v1
  baseurl_source: declared
  description: Validate contact emails and phone numbers.
  name: WorkWave Validation API
  slug: workwave-validation-api
- baseURL: https://wwrm.workwave.com/api/v1
  baseurl_source: declared
  description: Manage the vehicle fleet within a territory.
  name: WorkWave Vehicles API
  slug: workwave-vehicles-api
artifact_total: 30
collections:
- collection_type: open
  name: WorkWave Route Manager Callback API
  slug: open-workwave-callback-api
- collection_type: open
  name: WorkWave Route Manager Callback Companies API
  slug: open-workwave-companies-api
- collection_type: open
  name: WorkWave Route Manager Callback Depots API
  slug: open-workwave-depots-api
- collection_type: open
  name: WorkWave Route Manager Callback Drivers API
  slug: open-workwave-drivers-api
- collection_type: open
  name: WorkWave Route Manager Callback GPS API
  slug: open-workwave-gps-api
- collection_type: open
  name: WorkWave Route Manager Callback Orders API
  slug: open-workwave-orders-api
- collection_type: open
  name: WorkWave Route Manager Callback Regions API
  slug: open-workwave-regions-api
- collection_type: open
  name: WorkWave Route Manager Callback Routes API
  slug: open-workwave-routes-api
- collection_type: open
  name: WorkWave Route Manager Callback Territories API
  slug: open-workwave-territories-api
- collection_type: open
  name: WorkWave Route Manager Callback Validation API
  slug: open-workwave-validation-api
- collection_type: open
  name: WorkWave Route Manager Callback Vehicles API
  slug: open-workwave-vehicles-api
- collection_type: open
  name: WorkWave Route Manager API
  slug: open-workwave
common:
- group: other
  href: https://artifacts.apis.io/workwave/capabilities/workwave-capability-edges.yml
  title: WorkWave Business Capability Map
  type: CapabilityMap
  url: capabilities/workwave-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/workwave/agentic-access/workwave-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/workwave-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/workwave/security/workwave-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workwave-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/workwave/authentication/workwave-authentication.yml
  title: ''
  type: Authentication
  url: authentication/workwave-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.workwave.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/WorkWave
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/workwave
- group: company
  title: ''
  type: Website
  url: https://www.workwave.com
- group: docs
  title: ''
  type: Documentation
  url: https://wwrm.workwave.com/api/
- group: commercial
  href: https://artifacts.apis.io/workwave/plans/workwave-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/workwave-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/workwave/rate-limits/workwave-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/workwave-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/workwave/finops/workwave-finops.yml
  title: ''
  type: FinOps
  url: finops/workwave-finops.yml
created: '2026-06-21'
description: WorkWave builds field-service and last-mile delivery software for service professionals in pest control, lawn care, cleaning, security, and delivery. Its RouteManager product exposes the WorkWave Route Manager (WWRM) REST API for managing territories, depots, drivers, vehicles, orders, route optimization, time of arrival, and GPS tracking, with API-key authentication and webhook callbacks.
finops:
- has_sources: true
  method: generated
  name: WorkWave Finops
  primary_unit: ''
  service_category: Field Service and Logistics Software
  slug: workwave-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/workwave.png
layout: provider
modified: '2026-06-21'
name: WorkWave
nav: Providers
network: true
overview: 'WorkWave publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Callback API, Companies API, Depots API, and 8 more. Tagged areas include Field Service Management, Route Optimization, Last Mile Delivery, Fleet Management, and GPS Tracking.


  The WorkWave catalog on APIs.io includes 1 Spectral governance ruleset.


  WorkWave''s developer surface includes authentication, engineering blog, documentation, and 9 more developer resources.'
plans:
- name: WorkWave Plans Pricing
  plan_count: 2
  slug: workwave-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 2
  name: WorkWave Rate Limits
  slug: workwave-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: WorkWave API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: workwave-rules
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.9
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 51.1
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 27.9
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
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/workwave/workwave-2026-09-02T170950.png
security:
- kind: authentication
  name: WorkWave Authentication
  slug: workwave-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: WorkWave Domain Security
  slug: workwave-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: workwave
tags:
- Field Service Management
- Route Optimization
- Last Mile Delivery
- Fleet Management
- GPS Tracking
- Logistics
website: https://www.workwave.com
---
