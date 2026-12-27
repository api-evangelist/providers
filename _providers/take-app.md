---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Take App Agentic Access
  operation_count: 28
  slug: take-app-agentic-access
  summary_line: 28 operations · 14 acting
api_count: 1
apis:
- description: Remote Model Context Protocol server (streamable HTTP) that lets AI assistants such as Claude and ChatGPT read and manage a single approved Take App store. OAuth 2.1 with dynamic client registration a
  name: Take App MCP Server
  slug: mcp-server
- baseURL: https://take.app
  baseurl_source: declared
  description: The Categories API from Take App, for categories.
  name: Take App Categories API
  slug: take-app-categories-api
- baseURL: https://take.app
  baseurl_source: declared
  description: The Customers API from Take App, for customers.
  name: Take App Customers API
  slug: take-app-customers-api
- baseURL: https://take.app
  baseurl_source: declared
  description: The Inventory API from Take App, for inventory.
  name: Take App Inventory API
  slug: take-app-inventory-api
- baseURL: https://take.app
  baseurl_source: declared
  description: The Me API from Take App, for me.
  name: Take App Me API
  slug: take-app-me-api
- baseURL: https://take.app
  baseurl_source: declared
  description: The Message templates API from Take App, for message templates.
  name: Take App Message templates API
  slug: take-app-message-templates-api
- baseURL: https://take.app
  baseurl_source: declared
  description: The Messages API from Take App, for messages.
  name: Take App Messages API
  slug: take-app-messages-api
- baseURL: https://take.app
  baseurl_source: declared
  description: The Orders API from Take App, for orders.
  name: Take App Orders API
  slug: take-app-orders-api
- baseURL: https://take.app
  baseurl_source: declared
  description: The Products API from Take App, for products.
  name: Take App Products API
  slug: take-app-products-api
artifact_total: 33
asyncapis:
- description: ''
  name: Take App Webhooks
  slug: take-app-webhooks
common:
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.take.app/
- group: start
  title: ''
  type: Sandbox
  url: https://take.app/sandbox/
- group: agent
  href: https://artifacts.apis.io/take-app/agentic-access/take-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/take-app-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/take-app/rate-limits/take-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/take-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/take-app/plans/take-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/take-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/take-app/rules/take-app-rules.yml
  title: ''
  type: Spectral
  url: rules/take-app-rules.yml
- group: design
  href: https://artifacts.apis.io/take-app/json-ld/take-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/take-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/take-app/vocabulary/take-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/take-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/take-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/take-app/asyncapi/take-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/take-app-webhooks.yml
- group: design
  href: https://artifacts.apis.io/take-app/data-model/take-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/take-app-data-model.yml
- group: operate
  href: https://artifacts.apis.io/take-app/changelog/take-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/take-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/take-app/conventions/take-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/take-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/take-app/conventions/take-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/take-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/take-app/scopes/take-app-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/take-app-scopes.yml
- group: operate
  href: https://artifacts.apis.io/take-app/lifecycle/take-app-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/take-app-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/take-app/lifecycle/take-app-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/take-app-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/take-app/errors/take-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/take-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/take-app/conformance/take-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/take-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/take-app/llms/take-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/take-app-llms.txt
- group: other
  href: https://artifacts.apis.io/take-app/a2a/take-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/take-app-a2a.yml
- group: build
  href: https://artifacts.apis.io/take-app/mcp/take-app-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/take-app-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/take-app/mcp/take-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/take-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/take-app/well-known/take-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/take-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/take-app/hosts/take-app-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/take-app-hosts.yml
- group: build
  href: https://artifacts.apis.io/take-app/integrations/take-app-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/take-app-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/take-app/vendors/take-app-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/take-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/take-app/authentication/take-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/take-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/take-app/security/take-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/take-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.take.app
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.take.app/api-reference
- group: docs
  title: ''
  type: Documentation
  url: https://platform.take.app/api-reference/v2/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://platform.take.app/api-reference/v2/introduction
- group: company
  title: ''
  type: Blog
  url: https://www.take.app/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.take.app/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.take.app/pricing
- group: start
  title: ''
  type: SignUp
  url: https://take.app/signup
- group: start
  title: ''
  type: Login
  url: https://take.app/login
- group: operate
  title: ''
  type: Support
  url: https://www.take.app/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.take.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.take.app/policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/takeapp
- group: company
  title: ''
  type: About
  url: https://www.take.app/about
- group: operate
  title: ''
  type: Contact
  url: https://www.take.app/contact
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.take.app/policy
created: '2026-12-23'
description: Take App is a WhatsApp-first commerce platform that lets small businesses create an online store, take chat orders and payments, run dine-in QR ordering and a mobile point of sale, and automate order notifications over WhatsApp. Backed by Meta and Y Combinator. Developers on the Business plan can use the Merchant API V2, a bearer-token REST API for products, categories, customers, orders, payments, inventory and WhatsApp messaging, plus signed webhooks and a remote OAuth-protected MCP server.
image: https://cdn.take.app/marketing/HV-iwqajs1bT0Vf9.jpg
json_schemas:
- name: MessageTemplateCreate
  property_count: 9
  slug: take-app-message-template-create
- name: OrderCreate
  property_count: 7
  slug: take-app-order-create
- name: Order
  property_count: 35
  slug: take-app-order
- name: ProductCreate
  property_count: 27
  slug: take-app-product-create
- name: Product
  property_count: 32
  slug: take-app-product
- name: ProductUpdate
  property_count: 27
  slug: take-app-product-update
jsonld:
- class_count: 48
  name: Take App Context
  property_count: 141
  slug: take-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at take.app over streamable HTTP requiring OAuth; 27 tools listed.
  name: Take App MCP Server
  slug: take-app-mcp-server
modified: '2026-12-24'
name: Take App
nav: Providers
network: true
overview: 'Take App publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Categories API, Customers API, Inventory API, and 6 more. Tagged areas include Company, Commerce, WhatsApp, Online Store, and Order.


  The Take App catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Take App''s developer surface includes sandbox, changelog, authentication, documentation, API reference, engineering blog, pricing, and 38 more developer resources.'
plans:
- name: Take App Plans Pricing
  plan_count: 3
  slug: take-app-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 1
  name: Take App Rate Limits
  slug: take-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Take App API Rules
  rule_count: 46
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 4
  slug: take-app-rules
scopes:
- name: Take App Scopes
  scope_count: 1
  slug: take-app-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 60.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 19.5
      score: 34.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.53
  coverage:
    artifact_dirs: 28
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 71.5
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 52.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 34.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Take App Authentication
  slug: take-app-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Take App Domain Security
  slug: take-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 8
skills:
- name: take-app-create-and-retrieve-customer
  slug: take-app-create-and-retrieve-customer
  url: https://artifacts.apis.io/take-app/skills/take-app-create-and-retrieve-customer.md
- name: take-app-create-order-and-pay
  slug: take-app-create-order-and-pay
  url: https://artifacts.apis.io/take-app/skills/take-app-create-order-and-pay.md
- name: take-app-inventory-management
  slug: take-app-inventory-management
  url: https://artifacts.apis.io/take-app/skills/take-app-inventory-management.md
- name: take-app-list-and-create-category
  slug: take-app-list-and-create-category
  url: https://artifacts.apis.io/take-app/skills/take-app-list-and-create-category.md
- name: take-app-manage-orders
  slug: take-app-manage-orders
  url: https://artifacts.apis.io/take-app/skills/take-app-manage-orders.md
- name: take-app-manage-product-lifecycle
  slug: take-app-manage-product-lifecycle
  url: https://artifacts.apis.io/take-app/skills/take-app-manage-product-lifecycle.md
- name: take-app-record-manual-payment
  slug: take-app-record-manual-payment
  url: https://artifacts.apis.io/take-app/skills/take-app-record-manual-payment.md
- name: take-app-whatsapp-template-message
  slug: take-app-whatsapp-template-message
  url: https://artifacts.apis.io/take-app/skills/take-app-whatsapp-template-message.md
slug: take-app
tags:
- Company
- Commerce
- WhatsApp
- Online Store
- Order
- Payments
- Point-of-Sale
- MCP
website: https://www.take.app
---
