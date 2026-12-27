---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
- acting_count: 7
  human_in_the_loop: 0
  name: Tive Agentic Access
  operation_count: 15
  slug: tive-agentic-access
  summary_line: 15 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.tive.com/public/v3
  baseurl_source: declared
  description: The Alerts API from Tive — 1 operation(s) for alerts.
  name: Tive Alerts API
  slug: tive-alerts-api
- baseURL: https://api.tive.com/public/v3
  baseurl_source: declared
  description: The Authentication API from Tive — 1 operation(s) for authentication.
  name: Tive Authentication API
  slug: tive-authentication-api
- baseURL: https://api.tive.com/public/v3
  baseurl_source: declared
  description: The Devices API from Tive — 2 operation(s) for devices.
  name: Tive Devices API
  slug: tive-devices-api
- baseURL: https://api.tive.com/public/v3
  baseurl_source: declared
  description: The Sensor Data API from Tive — 1 operation(s) for sensor data.
  name: Tive Sensor Data API
  slug: tive-sensor-data-api
- baseURL: https://api.tive.com/public/v3
  baseurl_source: declared
  description: The Shipments API from Tive — 3 operation(s) for shipments.
  name: Tive Shipments API
  slug: tive-shipments-api
- baseURL: https://api.tive.com/public/v3
  baseurl_source: declared
  description: The Webhooks API from Tive — 2 operation(s) for webhooks.
  name: Tive Webhooks API
  slug: tive-webhooks-api
artifact_total: 20
collections:
- collection_type: open
  name: Tive Public Alerts API
  slug: open-tive-alerts-api
- collection_type: open
  name: Tive Public Alerts Authentication API
  slug: open-tive-authentication-api
- collection_type: open
  name: Tive Public Alerts Devices API
  slug: open-tive-devices-api
- collection_type: open
  name: Tive Public Alerts Sensor Data API
  slug: open-tive-sensor-data-api
- collection_type: open
  name: Tive Public Alerts Shipments API
  slug: open-tive-shipments-api
- collection_type: open
  name: Tive Public Alerts Webhooks API
  slug: open-tive-webhooks-api
- collection_type: open
  name: Tive Public API
  slug: open-tive
common:
- group: other
  href: https://artifacts.apis.io/tive/capabilities/tive-capability-edges.yml
  title: Tive Business Capability Map
  type: CapabilityMap
  url: capabilities/tive-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tive/agentic-access/tive-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tive-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tive/security/tive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tive-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tive/authentication/tive-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tive-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tive-inc-
- group: company
  title: ''
  type: Website
  url: https://www.tive.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.tive.com/docs
- group: commercial
  href: https://artifacts.apis.io/tive/plans/tive-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tive-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tive/rate-limits/tive-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tive-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tive/finops/tive-finops.yml
  title: ''
  type: FinOps
  url: finops/tive-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.tive.com/blog
created: '2026-06-21'
description: Tive is a real-time supply-chain and shipment visibility platform built on cellular IoT trackers. The Tive Public API (v3) lets you programmatically create and track shipments, manage trackers/devices, pull sensor data (location, temperature, humidity, pressure, light, motion, battery), configure alert presets, and subscribe to webhooks for push event delivery.
finops:
- has_sources: true
  method: generated
  name: Tive Finops
  primary_unit: ''
  service_category: Supply Chain and Logistics
  slug: tive-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tive.png
layout: provider
modified: '2026-06-21'
name: Tive
nav: Providers
network: true
overview: 'Tive publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Alerts API, Authentication API, Devices API, and 3 more. Tagged areas include Supply Chain, Shipment Visibility, Logistics, IoT, and Trackers.


  The Tive catalog on APIs.io includes 1 Spectral governance ruleset.


  Tive''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Tive Plans Pricing
  plan_count: 1
  slug: tive-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 3
  name: Tive Rate Limits
  slug: tive-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Tive API Rules
  rule_count: 59
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 2
  slug: tive-rules
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.77
  coverage:
    artifact_dirs: 17
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 51.2
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 27.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tive/tive-2026-09-02T163825.png
security:
- kind: authentication
  name: Tive Authentication
  slug: tive-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tive Domain Security
  slug: tive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tive
tags:
- Supply Chain
- Shipment Visibility
- Logistics
- IoT
- Trackers
- Real-Time
website: https://www.tive.com
---
