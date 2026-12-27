---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 0
  name: Swipe Agentic Access
  operation_count: 61
  slug: swipe-agentic-access
  summary_line: 61 operations · 32 acting
api_count: 2
apis:
- description: Hosted remote Model Context Protocol server that connects Claude, ChatGPT and other AI assistants to a Swipe account after an OAuth sign-in, to look up and create documents, payments, customers, vendo
  name: Swipe MCP
  slug: swipe-mcp
- baseURL: https://app.getswipe.in/api/partner
  baseurl_source: declared
  description: The Customer API from Swipe, for customer.
  name: Swipe Customer API
  slug: swipe-customer-api
- baseURL: https://app.getswipe.in/api/partner
  baseurl_source: declared
  description: The Customer V2 API from Swipe, for customer v2.
  name: Swipe Customer V2 API
  slug: swipe-customer-v2-api
- baseURL: https://app.getswipe.in/api/partner
  baseurl_source: declared
  description: The Document API from Swipe, for document.
  name: Swipe Document API
  slug: swipe-document-api
- baseURL: https://app.getswipe.in/api/partner
  baseurl_source: declared
  description: The Document V2 API from Swipe, for document v2.
  name: Swipe Document V2 API
  slug: swipe-document-v2-api
- baseURL: https://app.getswipe.in/api/partner
  baseurl_source: declared
  description: The EwayBill API from Swipe, for ewaybill.
  name: Swipe Eway Bill API
  slug: swipe-ewaybill-api
- baseURL: https://app.getswipe.in/api/partner
  baseurl_source: declared
  description: The Expense V2 API from Swipe, for expense v2.
  name: Swipe Expense V2 API
  slug: swipe-expense-v2-api
- baseURL: https://app.getswipe.in/api/partner
  baseurl_source: declared
  description: The Inventory V2 API from Swipe, for inventory v2.
  name: Swipe Inventory V2 API
  slug: swipe-inventory-v2-api
- baseURL: https://app.getswipe.in/api/partner
  baseurl_source: declared
  description: The Payment API from Swipe, for payment.
  name: Swipe Payment API
  slug: swipe-payment-api
- baseURL: https://app.getswipe.in/api/partner
  baseurl_source: declared
  description: The Payment V2 API from Swipe, for payment v2.
  name: Swipe Payment V2 API
  slug: swipe-payment-v2-api
- baseURL: https://app.getswipe.in/api/partner
  baseurl_source: declared
  description: The Product API from Swipe, for product.
  name: Swipe Product API
  slug: swipe-product-api
- baseURL: https://app.getswipe.in/api/partner
  baseurl_source: declared
  description: The Product V2 API from Swipe, for product v2.
  name: Swipe Product V2 API
  slug: swipe-product-v2-api
- baseURL: https://app.getswipe.in/api/partner
  baseurl_source: declared
  description: The Subscriptions API from Swipe, for subscriptions.
  name: Swipe Subscriptions API
  slug: swipe-subscriptions-api
- baseURL: https://app.getswipe.in/api/partner
  baseurl_source: declared
  description: The Subscriptions V2 API from Swipe, for subscriptions v2.
  name: Swipe Subscriptions V2 API
  slug: swipe-subscriptions-v2-api
- baseURL: https://app.getswipe.in/api/partner
  baseurl_source: declared
  description: The Utility API from Swipe, for utility.
  name: Swipe Utility API
  slug: swipe-utility-api
- baseURL: https://app.getswipe.in/api/partner
  baseurl_source: declared
  description: The Utility V2 API from Swipe, for utility v2.
  name: Swipe Utility V2 API
  slug: swipe-utility-v2-api
- baseURL: https://app.getswipe.in/api/partner
  baseurl_source: declared
  description: The Vendor V2 API from Swipe, for vendor v2.
  name: Swipe Vendor V2 API
  slug: swipe-vendor-v2-api
artifact_total: 38
asyncapis:
- description: ''
  name: Swipe Webhooks
  slug: swipe-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/swipe/agentic-access/swipe-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/swipe-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/swipe/rate-limits/swipe-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/swipe-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/swipe/plans/swipe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/swipe-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/swipe/rules/swipe-rules.yml
  title: ''
  type: Spectral
  url: rules/swipe-rules.yml
- group: design
  href: https://artifacts.apis.io/swipe/json-ld/swipe-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/swipe-context.jsonld
- group: design
  href: https://artifacts.apis.io/swipe/vocabulary/swipe-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/swipe-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/swipe/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/swipe/asyncapi/swipe-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/swipe-webhooks.yml
- group: design
  href: https://artifacts.apis.io/swipe/data-model/swipe-data-model.yml
  title: ''
  type: DataModel
  url: data-model/swipe-data-model.yml
- group: operate
  href: https://artifacts.apis.io/swipe/changelog/swipe-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/swipe-changelog.yml
- group: design
  href: https://artifacts.apis.io/swipe/conventions/swipe-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/swipe-conventions.yml
- group: design
  href: https://artifacts.apis.io/swipe/conventions/swipe-conventions.yml
  title: ''
  type: Conventions
  url: conventions/swipe-conventions.yml
- group: start
  href: https://artifacts.apis.io/swipe/sandbox/swipe-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/swipe-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/swipe/authentication/swipe-authentication.yml
  title: ''
  type: Authentication
  url: authentication/swipe-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.getswipe.in/llms.txt
- group: design
  href: https://artifacts.apis.io/swipe/lifecycle/swipe-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/swipe-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/swipe/errors/swipe-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/swipe-error-codes.yml
- group: design
  href: https://artifacts.apis.io/swipe/errors/swipe-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/swipe-problem-types.yml
- group: design
  href: https://artifacts.apis.io/swipe/conformance/swipe-conformance.yml
  title: ''
  type: Conformance
  url: conformance/swipe-conformance.yml
- group: other
  href: https://artifacts.apis.io/swipe/overlays/swipe-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/swipe-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/swipe/llms/swipe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swipe-llms.txt
- group: other
  href: https://artifacts.apis.io/swipe/a2a/swipe-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/swipe-a2a.yml
- group: build
  href: https://artifacts.apis.io/swipe/mcp/swipe-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/swipe-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/swipe/mcp/swipe-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/swipe-mcp.yml
- group: agent
  href: https://artifacts.apis.io/swipe/well-known/swipe-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/swipe-well-known.yml
- group: other
  href: https://artifacts.apis.io/swipe/hosts/swipe-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/swipe-hosts.yml
- group: build
  href: https://artifacts.apis.io/swipe/integrations/swipe-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/swipe-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/swipe/vendors/swipe-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/swipe-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getswipe.in/
- group: auth
  href: https://artifacts.apis.io/swipe/security/swipe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swipe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getswipe.in
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.getswipe.in/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://developers.getswipe.in/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://developers.getswipe.in/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.getswipe.in/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://developers.getswipe.in/pricing
- group: operate
  title: ''
  type: Support
  url: https://community.getswipe.in/c/api-integration/14
- group: company
  title: ''
  type: Blog
  url: https://getswipe.in/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getswipe.in/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getswipe.in/policy
- group: build
  title: ''
  type: Postman
  url: https://god.gw.postman.com/run-collection/43895811-b7327b9d-1e50-4fed-af6f-660a918aa817?action=collection%2Ffork&source=rip_markdown&collection-url=entityId%3D43895811-b7327b9d-1e50-4fed-af6f-660a918aa817%26entityType%3Dcollection%26workspaceId%3D5d3fc3f0-668c-499e-833b-03222666ba2a
- group: build
  title: ''
  type: Integrations
  url: https://getswipe.in/integrations
- group: operate
  title: ''
  type: Contact
  url: https://getswipe.in/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/swipebilling
- group: other
  title: ''
  type: X
  url: https://twitter.com/swipebilling
created: '2026-12-23'
description: Swipe (Nextspeed Technologies Private Limited) makes GST billing, invoicing, POS and inventory software for Indian small businesses, and publishes the Swipe Partner API so other applications can create GST invoices and other documents, manage customers, vendors, products and inventory, record payments and expenses, and generate e-invoices and e-way bills. It also runs a hosted Swipe MCP server that connects AI assistants to a Swipe account over OAuth.
image: https://getswipe.in/images/logo.svg
json_schemas:
- name: BaseCustomerV2
  property_count: 21
  slug: swipe-base-customer-v2
- name: BaseDocumentEditV2
  property_count: 27
  slug: swipe-base-document-edit-v2
- name: BaseDocument
  property_count: 24
  slug: swipe-base-document
- name: BaseDocumentV2
  property_count: 30
  slug: swipe-base-document-v2
- name: EwayBillModel
  property_count: 15
  slug: swipe-eway-bill-model
- name: ExpenseCreateRequestV2
  property_count: 12
  slug: swipe-expense-create-request-v2
jsonld:
- class_count: 120
  name: Swipe Context
  property_count: 188
  slug: swipe-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.getswipe.in over SSE requiring OAuth.
  name: Swipe MCP
  slug: swipe-mcp
modified: '2026-12-24'
name: Swipe
nav: Providers
network: true
overview: 'Swipe publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Customer API, Customer V2 API, Document API, and 14 more. Tagged areas include Billing, Invoicing, Inventory, Point-of-Sale, and GST.


  The Swipe catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Swipe''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, pricing, and 38 more developer resources.'
plans:
- name: Swipe Plans Pricing
  plan_count: 5
  slug: swipe-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 6
  name: Swipe Rate Limits
  slug: swipe-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Swipe API Rules
  rule_count: 54
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 8
  slug: swipe-rules
score:
  band: strong
  composite: 59.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.29
  coverage:
    artifact_dirs: 30
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 62.9
    developer_ergonomics: 69.2
    discoverability: 85.0
    operational_transparency: 71.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 7
      marker_coverage: 100.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Swipe Authentication
  slug: swipe-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Swipe Domain Security
  slug: swipe-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 6
skills:
- name: swipe-create-gst-invoice
  slug: swipe-create-gst-invoice
  url: https://artifacts.apis.io/swipe/skills/swipe-create-gst-invoice.md
- name: swipe-generate-eway-bill
  slug: swipe-generate-eway-bill
  url: https://artifacts.apis.io/swipe/skills/swipe-generate-eway-bill.md
- name: swipe-log-expense
  slug: swipe-log-expense
  url: https://artifacts.apis.io/swipe/skills/swipe-log-expense.md
- name: swipe-manage-customers
  slug: swipe-manage-customers
  url: https://artifacts.apis.io/swipe/skills/swipe-manage-customers.md
- name: swipe-move-stock
  slug: swipe-move-stock
  url: https://artifacts.apis.io/swipe/skills/swipe-move-stock.md
- name: swipe-record-customer-payment
  slug: swipe-record-customer-payment
  url: https://artifacts.apis.io/swipe/skills/swipe-record-customer-payment.md
slug: swipe
tags:
- Billing
- Invoicing
- Inventory
- Point-of-Sale
- GST
- E-Invoicing
- Payments
- Accounting
- Small Business
- India
- MCP
website: https://getswipe.in
---
