---
access_model:
  confidence: low
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.fuelcloud.com
  baseurl_source: declared
  description: 'FuelCloud API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: FuelCloud API
  slug: fuelcloud-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/fuelcloud/plans/fuelcloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fuelcloud-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fuelcloud/rules/fuelcloud-rules.yml
  title: ''
  type: Spectral
  url: rules/fuelcloud-rules.yml
- group: design
  href: https://artifacts.apis.io/fuelcloud/json-ld/fuelcloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fuelcloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/fuelcloud/vocabulary/fuelcloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fuelcloud-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fuelcloud/data-model/fuelcloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fuelcloud-data-model.yml
- group: design
  href: https://artifacts.apis.io/fuelcloud/conformance/fuelcloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fuelcloud-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fuelcloud/well-known/fuelcloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fuelcloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/fuelcloud/hosts/fuelcloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fuelcloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/fuelcloud/vendors/fuelcloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fuelcloud-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.fuelcloud.com/
- group: start
  title: ''
  type: Login
  url: https://dashboard.fuelcloud.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://help.fuelcloud.com/hc/en-us/articles/360033805413-Account-Setup-Guide
- group: docs
  title: ''
  type: Documentation
  url: https://developer.fuelcloud.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FuelCloud
- group: auth
  href: https://artifacts.apis.io/fuelcloud/security/fuelcloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fuelcloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fuelcloud.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://fuelcloud.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://fuelcloud.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fuelcloud.com/legal/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fuelcloud.com/legal/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://fuelcloud.com/resources/contact-us
coverage:
  checked: '2026-11-15'
  detail: Developer portal renders HTML with examples but provides no machine‑readable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://developer.fuelcloud.com/
  - status: 200
    url: https://api.fuelcloud.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-15'
description: FuelCloud provides cloud-based fuel management solutions for fleets, enabling real-time tracking of fuel usage, theft prevention, and operational control from anywhere. Their platform combines hardware, a mobile app, and a web portal to deliver reliable, easy-to-use tools for inventory tracking, custom reporting, and ROI calculation, helping fleet operators stay in control even on the busiest days.
json_schemas:
- name: GetRestV10TankResponse
  property_count: 22
  slug: fuelcloud-get-rest-v10-tank-response
- name: GetRestV10TankTankidResponse
  property_count: 22
  slug: fuelcloud-get-rest-v10-tank-tankid-response
- name: PatchRestV10TankTankidRequest
  property_count: 5
  slug: fuelcloud-patch-rest-v10-tank-tankid-request
- name: PatchRestV10TankTankidResponse
  property_count: 22
  slug: fuelcloud-patch-rest-v10-tank-tankid-response
jsonld:
- class_count: 4
  name: Fuelcloud Context
  property_count: 22
  slug: fuelcloud-context
layout: provider
modified: '2026-11-15'
name: FuelCloud
nav: Providers
network: true
overview: 'FuelCloud is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fuel Management, Fleet Operations, Cloud Services, and IoT.


  The FuelCloud catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FuelCloud''s developer surface includes support, getting-started guide, documentation, pricing, engineering blog, and 16 more developer resources.'
plans:
- name: FuelCloud Plans Pricing
  plan_count: 1
  slug: fuelcloud-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: FuelCloud API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: fuelcloud-rules
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 30.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.43
  coverage:
    artifact_dirs: 19
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 27.9
    discoverability: 62.5
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.4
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
screenshot: https://apis.io/screenshots/fuelcloud/fuelcloud-2026-12-08T210946.png
security:
- kind: domain-security
  name: FuelCloud Domain Security
  slug: fuelcloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fuelcloud
tags:
- Company
- Fuel Management
- Fleet Operations
- Cloud Services
- IoT
website: https://fuelcloud.com/
---
