---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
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
    operation_distinctiveness: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for HopDrive mobility platform, providing endpoints for moves, appointments, locations, etc.
  name: HopDrive API
  slug: hopdrive-api-2
- baseURL: https://api.hopdrive.com
  baseurl_source: declared
  description: HopDrive API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-04); not the provider's own document.
  name: HopDrive API
  slug: hopdrive-api
artifact_total: 16
asyncapis:
- description: ''
  name: Hopdrive Webhooks
  slug: hopdrive-webhooks
common:
- group: design
  href: https://artifacts.apis.io/hopdrive/rules/hopdrive-rules.yml
  title: ''
  type: Spectral
  url: rules/hopdrive-rules.yml
- group: design
  href: https://artifacts.apis.io/hopdrive/json-ld/hopdrive-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hopdrive-context.jsonld
- group: design
  href: https://artifacts.apis.io/hopdrive/vocabulary/hopdrive-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hopdrive-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hopdrive/asyncapi/hopdrive-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hopdrive-webhooks.yml
- group: design
  href: https://artifacts.apis.io/hopdrive/data-model/hopdrive-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hopdrive-data-model.yml
- group: auth
  href: https://artifacts.apis.io/hopdrive/authentication/hopdrive-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hopdrive-authentication.yml
- group: design
  href: https://artifacts.apis.io/hopdrive/lifecycle/hopdrive-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hopdrive-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hopdrive/conformance/hopdrive-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hopdrive-conformance.yml
- group: other
  href: https://artifacts.apis.io/hopdrive/hosts/hopdrive-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hopdrive-hosts.yml
- group: other
  href: https://artifacts.apis.io/hopdrive/vendors/hopdrive-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hopdrive-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hopdrive.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hopdrive.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://hopdrive.com/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://api.hopdrive.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://api.hopdrive.com/docs
- group: auth
  href: https://artifacts.apis.io/hopdrive/security/hopdrive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hopdrive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hopdrive.com/
created: '2026-12-03'
description: HopDrive provides a mobility platform that enables dealerships and service centers to offer on‑demand valet, mobile service, and shuttle rides for customers. By integrating with dealer management systems, HopDrive automates scheduling, GPS tracking, two‑way SMS updates, photo documentation, and digital signatures, delivering measurable ROI through increased service revenue and higher customer satisfaction. The service includes vetted drivers, liability insurance, and a driver portal, while offering a dealer portal for dispatch and analytics. HopDrive aims to simplify short‑distance logistics for automotive service operations.
image: https://hopdrive.com/preview.png
json_schemas:
- name: GetInvoicesIdResponse
  property_count: 11
  slug: hopdrive-get-invoices-id-response
- name: GetInvoicesResponse
  property_count: 1
  slug: hopdrive-get-invoices-response
- name: GetLocationsIdResponse
  property_count: 21
  slug: hopdrive-get-locations-id-response
- name: GetV1LocationsLocationidResponse
  property_count: 21
  slug: hopdrive-get-v1-locations-locationid-response
- name: GetV1LocationsResponse
  property_count: 1
  slug: hopdrive-get-v1-locations-response
- name: PatchV1WebhooksIdRequest
  property_count: 5
  slug: hopdrive-patch-v1-webhooks-id-request
- name: PatchV1WebhooksIdResponse
  property_count: 10
  slug: hopdrive-patch-v1-webhooks-id-response
- name: PostV1WebhooksRequest
  property_count: 6
  slug: hopdrive-post-v1-webhooks-request
- name: PostV1WebhooksResponse
  property_count: 10
  slug: hopdrive-post-v1-webhooks-response
jsonld:
- class_count: 10
  name: Hopdrive Context
  property_count: 31
  slug: hopdrive-context
layout: provider
modified: '2026-12-03'
name: HopDrive
nav: Providers
network: true
overview: 'HopDrive is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Mobility, Logistics, and Software Platform.


  The HopDrive catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  HopDrive''s developer surface includes authentication, documentation, getting-started guide, and 14 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: HopDrive API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 3
  slug: hopdrive-rules
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 29.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.75
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 32.6
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 30.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hopdrive/hopdrive-2026-12-08T215030.png
security:
- kind: authentication
  name: HopDrive Authentication
  slug: hopdrive-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: HopDrive Domain Security
  slug: hopdrive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hopdrive
tags:
- Automotive
- Mobility
- Logistics
- Software Platform
website: https://hopdrive.com/
---
