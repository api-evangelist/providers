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
    error_semantics: verified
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
    pagination_ratio: partial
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
  score: 27.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: BodyTrace Agentic Access
  operation_count: 6
  slug: bodytrace-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 1
apis:
- baseURL: https://us.data.bodytrace.com/1
  baseurl_source: declared
  description: Modeled threshold and connectivity alerts.
  name: BodyTrace Alerts API
  slug: bodytrace-alerts-api
- baseURL: https://us.data.bodytrace.com/1
  baseurl_source: declared
  description: Modeled surface for raw per-transmission device messages.
  name: BodyTrace Data Messages API
  slug: bodytrace-data-messages-api
- baseURL: https://us.data.bodytrace.com/1
  baseurl_source: declared
  description: Modeled device listing and status keyed by IMEI.
  name: BodyTrace Devices API
  slug: bodytrace-devices-api
- baseURL: https://us.data.bodytrace.com/1
  baseurl_source: declared
  description: Confirmed pull surface for device readings (data values).
  name: BodyTrace Observations API
  slug: bodytrace-observations-api
- baseURL: https://us.data.bodytrace.com/1
  baseurl_source: declared
  description: Modeled device enrollment and delivery configuration.
  name: BodyTrace Provisioning API
  slug: bodytrace-provisioning-api
artifact_total: 18
collections:
- collection_type: open
  name: BodyTrace RPM Data Alerts API
  slug: open-bodytrace-alerts-api
- collection_type: open
  name: BodyTrace RPM Data Alerts Data Messages API
  slug: open-bodytrace-data-messages-api
- collection_type: open
  name: BodyTrace RPM Data Alerts Devices API
  slug: open-bodytrace-devices-api
- collection_type: open
  name: BodyTrace RPM Data Alerts Observations API
  slug: open-bodytrace-observations-api
- collection_type: open
  name: BodyTrace RPM Data Alerts Provisioning API
  slug: open-bodytrace-provisioning-api
- collection_type: open
  name: BodyTrace RPM Data API
  slug: open-bodytrace
common:
- group: other
  href: https://artifacts.apis.io/bodytrace/capabilities/bodytrace-capability-edges.yml
  title: BodyTrace Business Capability Map
  type: CapabilityMap
  url: capabilities/bodytrace-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bodytrace/agentic-access/bodytrace-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bodytrace-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bodytrace/security/bodytrace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bodytrace-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bodytrace/authentication/bodytrace-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bodytrace-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bodytrace
- group: company
  title: ''
  type: Website
  url: https://www.bodytrace.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.bodytrace.com/medical/
- group: commercial
  href: https://artifacts.apis.io/bodytrace/plans/bodytrace-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bodytrace-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bodytrace/rate-limits/bodytrace-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bodytrace-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bodytrace/finops/bodytrace-finops.yml
  title: ''
  type: FinOps
  url: finops/bodytrace-finops.yml
created: '2026-07-05'
description: BodyTrace makes cellular-connected remote patient monitoring (RPM) devices - blood pressure monitors, body-weight scales, and pulse oximeters - that transmit readings directly over the cellular network with no phone, app, Wi-Fi, or Bluetooth pairing required. Each device encrypts measurements end-to-end and sends them to the BodyTrace platform, which exposes the data to healthcare organizations, EHRs, and RPM programs over a simple HTTP API using HTTP Basic authentication. Consumers can pull device readings (data values) on a polling loop or receive them pushed to a configured HTTP endpoint. BodyTrace sells to organizations, not individuals; API and device provisioning are arranged through BodyTrace sales.
finops:
- has_sources: true
  method: generated
  name: BodyTrace Finops
  primary_unit: ''
  service_category: Healthcare and Medical Devices
  slug: bodytrace-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bodytrace.png
layout: provider
modified: '2026-07-05'
name: BodyTrace
nav: Providers
network: true
overview: 'BodyTrace publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Alerts API, Data Messages API, Devices API, and 2 more. Tagged areas include Remote Patient Monitoring, RPM, Cellular, Medical Devices, and Digital Health.


  The BodyTrace catalog on APIs.io includes 1 Spectral governance ruleset.


  BodyTrace''s developer surface includes authentication, documentation, and 8 more developer resources.'
plans:
- name: BodyTrace Plans Pricing
  plan_count: 2
  slug: bodytrace-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 3
  name: BodyTrace Rate Limits
  slug: bodytrace-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: BodyTrace API Rules
  rule_count: 69
  severity_counts:
    error: 67
    hint: 0
    info: 1
    warn: 1
  slug: bodytrace-rules
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.73
      facet: regulatory
      mean: 12.1
      score: 7.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.8
  coverage:
    artifact_dirs: 14
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 55.2
    developer_ergonomics: 22.1
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 26.8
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
    regime: Health
    regime_id: health
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bodytrace/bodytrace-2026-07-25T203525.png
security:
- kind: authentication
  name: BodyTrace Authentication
  slug: bodytrace-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: BodyTrace Domain Security
  slug: bodytrace-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bodytrace
tags:
- Remote Patient Monitoring
- RPM
- Cellular
- Medical Devices
- Digital Health
- Blood Pressure
- Connected Devices
- IoT
website: https://www.bodytrace.com
---
