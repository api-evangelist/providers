---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for Wilson by Cartage, providing endpoints for freight quoting, booking, tracking and payments.
  name: Wilson API
  slug: wilson-api
- baseURL: https://v2.cartage.ai
  baseurl_source: declared
  description: Cartage API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-13); not the provider's own document.
  name: Cartage API
  slug: cartage-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/cartage/rules/cartage-rules.yml
  title: ''
  type: Spectral
  url: rules/cartage-rules.yml
- group: design
  href: https://artifacts.apis.io/cartage/json-ld/cartage-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cartage-context.jsonld
- group: design
  href: https://artifacts.apis.io/cartage/vocabulary/cartage-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cartage-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cartage/data-model/cartage-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cartage-data-model.yml
- group: design
  href: https://artifacts.apis.io/cartage/conformance/cartage-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cartage-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cartage/llms/cartage-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cartage-llms.txt
- group: other
  href: https://artifacts.apis.io/cartage/hosts/cartage-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cartage-hosts.yml
- group: other
  href: https://artifacts.apis.io/cartage/vendors/cartage-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cartage-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cartage.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cartage.ai/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://cartage.ai/guides
- group: auth
  href: https://artifacts.apis.io/cartage/security/cartage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cartage-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cartage.ai
coverage:
  checked: '2026-12-13'
  detail: Docs are served as a JavaScript single-page app, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://cartage.ai/docs/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-13'
description: Cartage builds Wilson, an AI logistics agent that quotes, books, tracks and pays for freight for manufacturers and distributors. Backed by Y Combinator (2024), Cartage aims to simplify shipping with AI-driven automation, providing real-time pricing, booking, tracking, and payment processing through its platform.
image: https://cartage.ai/img/og-wilson.png
json_schemas:
- name: GetPV2ShipmentResponse
  property_count: 29
  slug: cartage-get-pv2-shipment-response
- name: PostPV2AddressbookResponse
  property_count: 3
  slug: cartage-post-pv2-addressbook-response
- name: PostPV2ProductResponse
  property_count: 3
  slug: cartage-post-pv2-product-response
- name: PostPV2SalesorderResponse
  property_count: 3
  slug: cartage-post-pv2-salesorder-response
- name: PostPV2ShipmentRequest
  property_count: 2
  slug: cartage-post-pv2-shipment-request
- name: PostPV2ShipmentResponse
  property_count: 3
  slug: cartage-post-pv2-shipment-response
jsonld:
- class_count: 19
  name: Cartage Context
  property_count: 39
  slug: cartage-context
layout: provider
modified: '2026-12-13'
name: Cartage
nav: Providers
network: true
overview: 'Cartage is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Logistics, Freight, and Automation.


  The Cartage catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cartage''s developer surface includes documentation and 12 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Cartage API Rules
  rule_count: 49
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 1
  slug: cartage-rules
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.19
      facet: regulatory
      mean: 15.1
      score: 13.8
      weight: 0.15
    base: 21.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.36
  coverage:
    artifact_dirs: 16
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 21.4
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
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cartage Domain Security
  slug: cartage-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cartage
tags:
- Company
- Artificial Intelligence
- Logistics
- Freight
- Automation
website: https://cartage.ai
---
