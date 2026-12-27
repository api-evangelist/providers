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
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 1
  name: Two Agentic Access
  operation_count: 34
  slug: two-agentic-access
  summary_line: 34 operations · 16 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.two.inc
  baseurl_source: declared
  description: The API Key API from Two — 2 operation(s) for api key.
  name: Two API Key API
  slug: two-api-key-api
- baseURL: https://api.two.inc
  baseurl_source: declared
  description: The Invoice API from Two — 8 operation(s) for invoice.
  name: Two Invoice API
  slug: two-invoice-api
- baseURL: https://api.two.inc
  baseurl_source: declared
  description: The Order API from Two — 15 operation(s) for order.
  name: Two Order API
  slug: two-order-api
- baseURL: https://api.two.inc
  baseurl_source: declared
  description: The Order intent API from Two — 2 operation(s) for order intent.
  name: Two Order intent API
  slug: two-order-intent-api
- baseURL: https://api.two.inc
  baseurl_source: declared
  description: The Settlement report API from Two — 3 operation(s) for settlement report.
  name: Two Settlement report API
  slug: two-settlement-report-api
artifact_total: 29
asyncapis:
- description: ''
  name: Two Webhooks
  slug: two-webhooks
common:
- group: other
  href: https://artifacts.apis.io/two/capabilities/two-capability-edges.yml
  title: Two Business Capability Map
  type: CapabilityMap
  url: capabilities/two-capability-edges.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.two.inc/pricing
- group: start
  title: ''
  type: Login
  url: https://buyer.two.inc/login
- group: agent
  href: https://artifacts.apis.io/two/agentic-access/two-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/two-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/two/rules/two-rules.yml
  title: ''
  type: Spectral
  url: rules/two-rules.yml
- group: design
  href: https://artifacts.apis.io/two/json-ld/two-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/two-context.jsonld
- group: design
  href: https://artifacts.apis.io/two/vocabulary/two-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/two-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/two/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/two/asyncapi/two-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/two-webhooks.yml
- group: design
  href: https://artifacts.apis.io/two/data-model/two-data-model.yml
  title: ''
  type: DataModel
  url: data-model/two-data-model.yml
- group: design
  href: https://artifacts.apis.io/two/conventions/two-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/two-conventions.yml
- group: design
  href: https://artifacts.apis.io/two/conventions/two-conventions.yml
  title: ''
  type: Conventions
  url: conventions/two-conventions.yml
- group: auth
  href: https://artifacts.apis.io/two/authentication/two-authentication.yml
  title: ''
  type: Authentication
  url: authentication/two-authentication.yml
- group: build
  href: https://artifacts.apis.io/two/errors/two-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/two-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/two/errors/two-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/two-problem-types.yml
- group: design
  href: https://artifacts.apis.io/two/conformance/two-conformance.yml
  title: ''
  type: Conformance
  url: conformance/two-conformance.yml
- group: agent
  href: https://artifacts.apis.io/two/llms/two-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/two-llms.txt
- group: agent
  href: https://artifacts.apis.io/two/well-known/two-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/two-well-known.yml
- group: other
  href: https://artifacts.apis.io/two/hosts/two-hosts.yml
  title: ''
  type: Hosts
  url: hosts/two-hosts.yml
- group: other
  href: https://artifacts.apis.io/two/vendors/two-vendors.yml
  title: ''
  type: Vendors
  url: vendors/two-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.two.inc/llms/guides/path-to-trade-account-onboarding.txt
- group: auth
  href: https://artifacts.apis.io/two/security/two-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/two-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.two.inc
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.two.inc
- group: docs
  title: ''
  type: Documentation
  url: https://docs.two.inc
- group: docs
  title: ''
  type: APIReference
  url: https://docs.two.inc
- group: operate
  title: ''
  type: Support
  url: https://support.two.inc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.two.inc/company/legal/privacy-policy
- group: company
  title: ''
  type: Press
  url: https://www.two.inc/company/two-in-the-press
- group: other
  href: https://artifacts.apis.io/two/privacy/two-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/two-privacy-policy.yml
created: '2026-10-29'
description: Two is the global B2B payments leader for SMBs and enterprises, offering instant net‑terms to improve cash flow, average order value, and conversions. The platform provides a suite of APIs for checkout, trade accounts, billing, marketplace, and more, enabling businesses to embed financing directly into their payment flows. Backed by Sequoia Capital, Two serves thousands of merchants worldwide with a focus on seamless integration and robust security.
image: https://cdn.prod.website-files.com/67125812d0e0a2a3306a1206/68fb8312b3371671274c9163_Two%20Logo%20-%20navy_yellow%20(1).png
json_schemas:
- name: CreateMerchantAPIKeyResponseSchema
  property_count: 10
  slug: two-create-merchant-apikey-response-schema
- name: CreateOrderIntentRequestSchema
  property_count: 13
  slug: two-create-order-intent-request-schema
- name: CreateOrderRequestSchema
  property_count: 46
  slug: two-create-order-request-schema
- name: EditOrderRequestSchema
  property_count: 24
  slug: two-edit-order-request-schema
- name: InvoiceDetailsWithStatusSchema
  property_count: 28
  slug: two-invoice-details-with-status-schema
- name: MerchantAPIKeyResponseSchemaList
  property_count: 0
  slug: two-merchant-apikey-response-schema-list
- name: MerchantAPIKeyResponseSchema
  property_count: 9
  slug: two-merchant-apikey-response-schema
- name: OrderIntentResponseSchema
  property_count: 19
  slug: two-order-intent-response-schema
- name: OrderResponseSchema
  property_count: 77
  slug: two-order-response-schema
- name: PaginatedSettlementListCursorSchema
  property_count: 2
  slug: two-paginated-settlement-list-cursor-schema
jsonld:
- class_count: 112
  name: Two Context
  property_count: 288
  slug: two-context
layout: provider
modified: '2026-10-29'
name: Two
nav: Providers
network: true
overview: 'Two publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including API Key API, Invoice API, Order API, and 2 more. Tagged areas include Company, B2B Payments, Fintech, API Platform, and Checkout.


  The Two catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Two''s developer surface includes pricing, authentication, getting-started guide, documentation, API reference, support, and 24 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Two API Rules
  rule_count: 54
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 7
  slug: two-rules
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 19.5
      score: 14.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.56
  coverage:
    artifact_dirs: 31
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 73.4
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 16.7
  previous_composite: 41.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 83.3
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/two/two-2026-11-03T145326.png
security:
- kind: authentication
  name: Two Authentication
  slug: two-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Two Domain Security
  slug: two-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 8
skills:
- name: two-create-and-confirm-order
  slug: two-create-and-confirm-order
  url: https://artifacts.apis.io/two/skills/two-create-and-confirm-order.md
- name: two-create-and-get-order-intent
  slug: two-create-and-get-order-intent
  url: https://artifacts.apis.io/two/skills/two-create-and-get-order-intent.md
- name: two-create-and-retrieve-invoice
  slug: two-create-and-retrieve-invoice
  url: https://artifacts.apis.io/two/skills/two-create-and-retrieve-invoice.md
- name: two-create-order-intent
  slug: two-create-order-intent
  url: https://artifacts.apis.io/two/skills/two-create-order-intent.md
- name: two-create-order
  slug: two-create-order
  url: https://artifacts.apis.io/two/skills/two-create-order.md
- name: two-download-invoice-pdf
  slug: two-download-invoice-pdf
  url: https://artifacts.apis.io/two/skills/two-download-invoice-pdf.md
- name: two-manage-api-keys
  slug: two-manage-api-keys
  url: https://artifacts.apis.io/two/skills/two-manage-api-keys.md
- name: two-revoke-merchant-api-key
  slug: two-revoke-merchant-api-key
  url: https://artifacts.apis.io/two/skills/two-revoke-merchant-api-key.md
slug: two
tags:
- Company
- B2B Payments
- Fintech
- API Platform
- Checkout
- Trade Accounts
website: https://www.two.inc
---
