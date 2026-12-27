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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.7
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: OPC-UA (IEC 62541) is the industrial interoperability standard for secure, reliable data exchange in industrial automation and IoT environments. It provides a platform-independent, service-oriented ar
  name: OPC Unified Architecture (OPC-UA)
  slug: opc-ua
- description: MQTT (Message Queuing Telemetry Transport, ISO/IEC 20922) is a lightweight pub/sub messaging protocol widely used in SCADA and IIoT applications for sensor data collection and device control. MQTT bro
  name: MQTT Protocol
  slug: mqtt
- description: Modbus is a serial communication protocol widely used in industrial automation and SCADA systems for connecting electronic devices. Modbus TCP/IP enables integration over standard Ethernet networks, m
  name: Modbus Protocol
  slug: modbus
- description: Inductive Automation's Ignition SCADA platform provides a REST API for reading and writing tag values, managing alarms, retrieving historical data, and controlling system resources. Ignition is one of
  name: Ignition SCADA REST API
  slug: ignition-api
- description: SCADA historians store time-series process data for analysis, reporting, and compliance. Major historian vendors (OSIsoft PI, Aspen InfoPlus.21, GE Proficy Historian) expose REST APIs for querying his
  name: Historian and Alarm Data APIs
  slug: had-api
artifact_total: 15
common:
- group: commercial
  href: https://artifacts.apis.io/scada/plans/scada-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scada-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/scada/rate-limits/scada-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scada-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/scada/finops/scada-finops.yml
  title: ''
  type: FinOps
  url: finops/scada-finops.yml
- group: auth
  href: https://artifacts.apis.io/scada/security/scada-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scada-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.isa.org/
- group: other
  title: ''
  type: Standards Body
  url: https://opcfoundation.org/
- group: other
  title: ''
  type: Standards Body
  url: https://www.iec.ch/
- group: docs
  title: ''
  type: Documentation
  url: https://www.cisa.gov/topics/industrial-control-systems
- group: build
  title: ''
  type: GitHub
  url: https://github.com/topics/scada
- group: design
  href: https://artifacts.apis.io/scada/vocabulary/scada-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scada-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/scada/json-ld/scada-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scada-context.jsonld
created: '2025-01-01'
description: SCADA (Supervisory Control and Data Acquisition) is an industrial control system architecture used to monitor and control industrial processes, infrastructure, and facility-based equipment. It is widely used in manufacturing, energy, water treatment, oil and gas, transportation, and other critical infrastructure sectors to collect real-time data from remote sensors and control equipment. Modern SCADA systems increasingly expose REST APIs, OPC-UA endpoints, and MQTT brokers for integration with enterprise systems, cloud platforms, and AI/ML workloads.
examples:
- key_count: 4
  name: SCADA Tag Reading Example
  slug: scada-tag-reading-example
finops:
- has_sources: false
  method: generated
  name: SCADA Finops
  primary_unit: request
  service_category: API
  slug: scada-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/scada.png
json_schemas:
- name: ScadaAlarm
  property_count: 16
  slug: scada-alarm
- name: ScadaTag
  property_count: 12
  slug: scada-tag
json_structures:
- name: SCADA Tag Structure
  property_count: 0
  slug: scada-tag-structure
jsonld:
- class_count: 6
  name: Scada Context
  property_count: 23
  slug: scada-context
layout: provider
modified: '2026-05-02'
name: SCADA
nav: Providers
network: true
overview: 'SCADA is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Critical Infrastructure, ICS, Industrial Automation, Industrial IoT, and OT Security.


  The SCADA catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SCADA''s developer surface includes documentation, GitHub presence, and 9 more developer resources.'
plans:
- name: SCADA Plans Pricing
  plan_count: 3
  slug: scada-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: SCADA Rate Limits
  slug: scada-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SCADA — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: scada-jsonschema-spectral-rules
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 18.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.9
  coverage:
    artifact_dirs: 13
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 23.5
    contract_quality: 17.5
    developer_ergonomics: 9.3
    discoverability: 62.5
    operational_transparency: 11.9
  previous_composite: 16.9
  provenance: null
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
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/scada/scada-2026-06-20T193448.png
security:
- kind: domain-security
  name: SCADA Domain Security
  slug: scada-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scada
tags:
- Critical Infrastructure
- ICS
- Industrial Automation
- Industrial IoT
- OT Security
- SCADA
website: https://www.isa.org/
---
