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
  score: 23.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Sense Agentic Access
  operation_count: 15
  slug: sense-agentic-access
  summary_line: 15 operations · 2 acting
api_count: 1
apis:
- description: The Sense Realtime API delivers live electricity usage data via a WebSocket connection, streaming second-by-second power consumption readings for the whole home and identified devices. The feed includ
  name: Sense Realtime API
  slug: sense-realtime-api
- baseURL: https://api.sense.com/apiservice/api/v1
  baseurl_source: declared
  description: Authenticate and manage sessions
  name: Sense Authentication API
  slug: sense-authentication-api
- baseURL: https://api.sense.com/apiservice/api/v1
  baseurl_source: declared
  description: Device-level energy data and device information
  name: Sense Devices API
  slug: sense-devices-api
- baseURL: https://api.sense.com/apiservice/api/v1
  baseurl_source: declared
  description: Historical energy usage and solar production data
  name: Sense History API
  slug: sense-history-api
- baseURL: https://api.sense.com/apiservice/api/v1
  baseurl_source: declared
  description: Monitor overview, status, and device detection
  name: Sense Monitors API
  slug: sense-monitors-api
- baseURL: https://api.sense.com/apiservice/api/v1
  baseurl_source: declared
  description: User-level timeline and usage data
  name: Sense Users API
  slug: sense-users-api
artifact_total: 27
collections:
- collection_type: open
  name: Sense Client Authentication API
  slug: open-sense-authentication-api
- collection_type: open
  name: Sense Client Authentication Devices API
  slug: open-sense-devices-api
- collection_type: open
  name: Sense Client Authentication History API
  slug: open-sense-history-api
- collection_type: open
  name: Sense Client Authentication Monitors API
  slug: open-sense-monitors-api
- collection_type: open
  name: Sense Client Authentication Users API
  slug: open-sense-users-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/sense/overview
- group: agent
  href: https://artifacts.apis.io/sense/agentic-access/sense-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sense-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sense/security/sense-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sense-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sense/authentication/sense-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sense-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://sense.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.sense.com
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/scottbonline/sense
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/senseenergy
- group: company
  title: ''
  type: Blog
  url: https://blog.sense.com
- group: commercial
  title: ''
  type: Pricing
  url: https://sense.com/homes/buy-monitor/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sense.com
- group: other
  title: ''
  type: X
  url: https://x.com/sense
- group: commercial
  href: https://artifacts.apis.io/sense/plans/sense-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sense-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sense/rate-limits/sense-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sense-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sense/finops/sense-finops.yml
  title: ''
  type: FinOps
  url: finops/sense-finops.yml
created: '2026-06-13'
description: Sense is a ClimateTech company founded in 2013 that provides home energy intelligence through a high-resolution electrical monitoring device installed in residential electrical panels. The Sense platform captures real-time electricity usage data and uses machine learning to disaggregate power consumption into individual device-level signatures, enabling homeowners to understand exactly which appliances are using electricity and when. The API provides access to real-time power consumption and solar production data via a WebSocket realtime feed, and historical trend data via a REST interface covering daily, weekly, monthly, and annual usage breakdowns. Sense also supports device detection data, grid exchange metrics, and push notifications through integrations including Amazon Alexa. The company pivoted in 2025 to embed its machine learning technology directly into next-generation smart meters deployed by utility partners, expanding its reach to tens of millions of homes without
  requiring standalone hardware purchases.
examples:
- key_count: 2
  name: Sense Authenticate Request
  slug: sense-authenticate-request
- key_count: 4
  name: Sense Authenticate Response
  slug: sense-authenticate-response
- key_count: 6
  name: Sense Realtime Payload
  slug: sense-realtime-payload
- key_count: 1
  name: Sense Solar History Response
  slug: sense-solar-history-response
- key_count: 3
  name: Sense Usage History Response
  slug: sense-usage-history-response
finops:
- has_sources: false
  method: generated
  name: Sense Finops
  primary_unit: ''
  service_category: ''
  slug: sense-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sense.png
json_schemas:
- name: Sense Device
  property_count: 7
  slug: sense-device
- name: Sense Realtime Payload
  property_count: 6
  slug: sense-realtime-payload
- name: Sense Usage History
  property_count: 3
  slug: sense-usage-history
jsonld:
- class_count: 8
  name: Sense Context
  property_count: 39
  slug: sense-context
layout: provider
modified: '2026-06-13'
name: Sense
nav: Providers
network: true
overview: 'Sense publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Authentication API, Devices API, History API, and 3 more. Tagged areas include Energy, Home Energy Monitoring, IoT, Smart Home, and Electricity.


  The Sense catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sense''s developer surface includes authentication, documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Sense Plans Pricing
  plan_count: 3
  slug: sense-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: Sense Rate Limits
  slug: sense-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Sense — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: sense-jsonschema-spectral-rules
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 13.2
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.98
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.3
    catalog_earned_first_party: 0.0
    catalog_gap: 57.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 65.3
    developer_ergonomics: 24.4
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 35.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sense/sense-2026-06-20T193703.png
security:
- kind: authentication
  name: Sense Authentication
  slug: sense-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sense Domain Security
  slug: sense-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sense
tags:
- Energy
- Home Energy Monitoring
- IoT
- Smart Home
- Electricity
- Solar
- Device Detection
- Real-Time Data
- Climate Tech
website: https://sense.com
---
