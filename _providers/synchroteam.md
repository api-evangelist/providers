---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: served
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://ws.synchroteam.com
  baseurl_source: declared
  description: Synchroteam API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-20); not the provider's own document.
  name: Synchroteam API
  slug: synchroteam-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/synchroteam/plans/synchroteam-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/synchroteam-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/synchroteam/rules/synchroteam-rules.yml
  title: ''
  type: Spectral
  url: rules/synchroteam-rules.yml
- group: design
  href: https://artifacts.apis.io/synchroteam/json-ld/synchroteam-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/synchroteam-context.jsonld
- group: design
  href: https://artifacts.apis.io/synchroteam/vocabulary/synchroteam-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/synchroteam-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/synchroteam/data-model/synchroteam-data-model.yml
  title: ''
  type: DataModel
  url: data-model/synchroteam-data-model.yml
- group: design
  href: https://artifacts.apis.io/synchroteam/conformance/synchroteam-conformance.yml
  title: ''
  type: Conformance
  url: conformance/synchroteam-conformance.yml
- group: agent
  href: https://artifacts.apis.io/synchroteam/well-known/synchroteam-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/synchroteam-well-known.yml
- group: other
  href: https://artifacts.apis.io/synchroteam/hosts/synchroteam-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/synchroteam-hosts.yml
- group: other
  href: https://artifacts.apis.io/synchroteam/vendors/synchroteam-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/synchroteam-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.synchroteam.com/terms-and-conditions.php
- group: operate
  title: ''
  type: Support
  url: https://support.synchroteam.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.synchroteam.com/privacy.php
- group: commercial
  title: ''
  type: Pricing
  url: https://www.synchroteam.com/pricing.php
- group: start
  title: ''
  type: Login
  url: https://security.synchroteam.com/app/Account/Login
- group: company
  title: ''
  type: Blog
  url: https://www.synchroteam.com/blog
- group: auth
  href: https://artifacts.apis.io/synchroteam/security/synchroteam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synchroteam-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.synchroteam.com
coverage:
  checked: '2026-12-20'
  detail: API spec endpoints like /openapi.json return 404, and no documentation host provides a machine‑readable contract.
  evidence:
  - status: 404
    url: https://api.synchroteam.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Synchroteam provides a cloud‑based field service management platform that helps businesses schedule, dispatch, and track mobile workforces such as technicians, inspectors, and service agents. The solution includes real‑time job management, parts inventory, invoicing, customer portals, and a mobile app for Android and iOS. Founded in France, Synchroteam joined the Nomadia Group in July 2023, expanding its SaaS offering across Europe and the Americas. It serves industries including utilities, maintenance, medical, telecom, and HVAC, offering features like route optimization, lone‑worker protection, and API integration for custom workflows.
json_schemas:
- name: GetApiV3InvoiceDetailsResponse
  property_count: 17
  slug: synchroteam-get-api-v3-invoice-details-response
- name: GetApiV3InvoiceListResponse
  property_count: 17
  slug: synchroteam-get-api-v3-invoice-list-response
- name: GetApiV3InvoiceSendResponse
  property_count: 17
  slug: synchroteam-get-api-v3-invoice-send-response
- name: GetApiV3QuotationDuplicateResponse
  property_count: 17
  slug: synchroteam-get-api-v3-quotation-duplicate-response
- name: GetApiV3RecurrenceSendResponse
  property_count: 35
  slug: synchroteam-get-api-v3-recurrence-send-response
- name: PostApiV3InvoiceSendResponse
  property_count: 17
  slug: synchroteam-post-api-v3-invoice-send-response
jsonld:
- class_count: 114
  name: Synchroteam Context
  property_count: 127
  slug: synchroteam-context
layout: provider
modified: '2026-12-20'
name: Synchroteam
nav: Providers
network: true
overview: 'Synchroteam is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Field Service Management, Workforce Management, Route Optimization, CRM, and Inventory.


  The Synchroteam catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Synchroteam''s developer surface includes support, pricing, engineering blog, and 14 more developer resources.'
plans:
- name: Synchroteam Plans Pricing
  plan_count: 2
  slug: synchroteam-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Synchroteam API Rules
  rule_count: 46
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 5
  slug: synchroteam-rules
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 28.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.16
  coverage:
    artifact_dirs: 16
    catalog_earned: 68.8
    catalog_earned_first_party: 8.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 7.0
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Synchroteam Domain Security
  slug: synchroteam-domain-security
  summary_line: TLSv1.3 · DMARC
slug: synchroteam
tags:
- Field Service Management
- Workforce Management
- Route Optimization
- CRM
- Inventory
- Scheduling
- Mobile App
website: https://www.synchroteam.com
---
