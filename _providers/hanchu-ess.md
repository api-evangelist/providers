---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://idaas-sandbox.hanchuess.com
  baseurl_source: declared
  description: 'Hanchu ESS API as documented publicly: 19 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: Hanchu ESS API
  slug: hanchu-ess-api
artifact_total: 14
asyncapis:
- description: ''
  name: Hanchu Ess Webhooks
  slug: hanchu-ess-webhooks
common:
- group: other
  href: https://artifacts.apis.io/hanchu-ess/capabilities/hanchu-ess-capability-edges.yml
  title: Hanchu ESS Business Capability Map
  type: CapabilityMap
  url: capabilities/hanchu-ess-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/hanchu-ess/vendors/hanchu-ess-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hanchu-ess-vendors.yml
- group: design
  href: https://artifacts.apis.io/hanchu-ess/rules/hanchu-ess-rules.yml
  title: ''
  type: Spectral
  url: rules/hanchu-ess-rules.yml
- group: design
  href: https://artifacts.apis.io/hanchu-ess/json-ld/hanchu-ess-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hanchu-ess-context.jsonld
- group: design
  href: https://artifacts.apis.io/hanchu-ess/vocabulary/hanchu-ess-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hanchu-ess-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hanchu-ess/asyncapi/hanchu-ess-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hanchu-ess-webhooks.yml
- group: design
  href: https://artifacts.apis.io/hanchu-ess/data-model/hanchu-ess-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hanchu-ess-data-model.yml
- group: auth
  href: https://artifacts.apis.io/hanchu-ess/authentication/hanchu-ess-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hanchu-ess-authentication.yml
- group: design
  href: https://artifacts.apis.io/hanchu-ess/conformance/hanchu-ess-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hanchu-ess-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hanchu-ess/llms/hanchu-ess-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hanchu-ess-llms.txt
- group: agent
  href: https://artifacts.apis.io/hanchu-ess/well-known/hanchu-ess-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hanchu-ess-well-known.yml
- group: other
  href: https://artifacts.apis.io/hanchu-ess/hosts/hanchu-ess-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hanchu-ess-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hanchuess.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.hanchuess.com/news/1
- group: docs
  title: ''
  type: APIReference
  url: https://docs.hanchuess.com/home/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hanchuess.com/home/customer-lifecycle/onboarding
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hanchuess.com/
- group: auth
  href: https://artifacts.apis.io/hanchu-ess/security/hanchu-ess-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hanchu-ess-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hanchuess.com/
- group: company
  title: ''
  type: AboutUs
  url: https://www.hanchuess.com/about
- group: operate
  title: ''
  type: Support
  url: https://www.hanchuess.com/contact
coverage:
  checked: '2026-11-17'
  detail: iESS portal redirects to a login page, blocking unauthenticated access to API documentation.
  evidence:
  - status: 200
    url: https://iess.hanchuess.com
  reason: auth-required
  state: gated
created: '2026-11-16'
description: Hanchu ESS provides smart energy storage solutions for residential, commercial, and utility-scale applications. Their product line includes modular battery systems, hybrid inverters, and cloud‑based energy management platforms that help customers store renewable energy, reduce peak demand costs, and ensure reliable backup power. The company emphasizes sustainability, advanced battery technology, and integrated services to support clean energy transition worldwide.
json_schemas:
- name: PostV1AccountDetailResponse
  property_count: 15
  slug: hanchu-ess-post-v1-account-detail-response
- name: PostV1DeviceBatteryChargeDischargeRecordsRequest
  property_count: 5
  slug: hanchu-ess-post-v1-device-battery-charge-discharge-records-request
- name: PostV1DeviceBatteryChargeDischargeRecordsResponse
  property_count: 12
  slug: hanchu-ess-post-v1-device-battery-charge-discharge-records-response
- name: PostV1DeviceInverterHistoricalRequest
  property_count: 8
  slug: hanchu-ess-post-v1-device-inverter-historical-request
- name: PostV1DeviceInverterHistoricalResponse
  property_count: 37
  slug: hanchu-ess-post-v1-device-inverter-historical-response
- name: PostV1OemResubscribeRequest
  property_count: 7
  slug: hanchu-ess-post-v1-oem-resubscribe-request
- name: PostV1OemSubscribeRequest
  property_count: 6
  slug: hanchu-ess-post-v1-oem-subscribe-request
- name: PostV1StationListResponse
  property_count: 5
  slug: hanchu-ess-post-v1-station-list-response
jsonld:
- class_count: 30
  name: Hanchu Ess Context
  property_count: 43
  slug: hanchu-ess-context
layout: provider
modified: '2026-11-16'
name: Hanchu ESS
nav: Providers
network: true
overview: 'Hanchu ESS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Storage, Battery, and Renewables.


  The Hanchu ESS catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Hanchu ESS''s developer surface includes authentication, API reference, getting-started guide, documentation, support, and 16 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Hanchu ESS API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: hanchu-ess-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 13.2
      score: 12.7
      weight: 0.15
    base: 30.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.37
  coverage:
    artifact_dirs: 20
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 44.2
    discoverability: 71.4
    operational_transparency: 7.1
  previous_composite: 30.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 12.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hanchu-ess/hanchu-ess-2026-12-08T213819.png
security:
- kind: authentication
  name: Hanchu ESS Authentication
  slug: hanchu-ess-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Hanchu ESS Domain Security
  slug: hanchu-ess-domain-security
  summary_line: TLSv1.3 · HSTS
slug: hanchu-ess
tags:
- Company
- Energy
- Storage
- Battery
- Renewables
- Smart Grid
website: https://hanchuess.com/
---
