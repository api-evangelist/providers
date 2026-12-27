---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 74.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 42
  human_in_the_loop: 0
  name: Streamlined Agentic Access
  operation_count: 90
  slug: streamlined-agentic-access
  summary_line: 90 operations · 42 acting
api_count: 3
apis:
- description: Remote Model Context Protocol server that lets AI assistants such as Claude, ChatGPT, Cursor and Codex look up and, with read-and-write consent, change customers, invoices, payments and notes in a Str
  name: Streamlined MCP Server
  slug: streamlined-mcp
- baseURL: https://api.streamlinedpayments.com/api/v1
  baseurl_source: declared
  description: Manage a customer's addresses and choose their default billing address.
  name: Streamlined Customer addresses API
  slug: streamlined-customer-addresses-api
- baseURL: https://api.streamlinedpayments.com/api/v1
  baseurl_source: declared
  description: List the applications your customers submit, and approve them. Approving can also set net terms and export the customer to Shopify. See [Approve customer applications](/guides/customer-applications).
  name: Streamlined Customer applications API
  slug: streamlined-customer-applications-api
- baseURL: https://api.streamlinedpayments.com/api/v1
  baseurl_source: declared
  description: Upload and manage files attached to a customer.
  name: Streamlined Customer files API
  slug: streamlined-customer-files-api
- baseURL: https://api.streamlinedpayments.com/api/v1
  baseurl_source: declared
  description: Organize customers into groups and manage who's in each one. A group can be linked to a Shopify B2B company.
  name: Streamlined Customer groups API
  slug: streamlined-customer-groups-api
- baseURL: https://api.streamlinedpayments.com/api/v1
  baseurl_source: declared
  description: Create, update and delete the businesses you sell to.
  name: Streamlined Customers API
  slug: streamlined-customers-api
- baseURL: https://api.streamlinedpayments.com/api/v1
  baseurl_source: declared
  description: Collect money from a customer before an invoice exists.
  name: Streamlined Deposit links API
  slug: streamlined-deposit-links-api
- baseURL: https://api.streamlinedpayments.com/api/v1
  baseurl_source: declared
  description: Create invoices from orders, then list, look up and update them.
  name: Streamlined Invoices API
  slug: streamlined-invoices-api
- baseURL: https://api.streamlinedpayments.com/api/v1
  baseurl_source: declared
  description: Create orders, add and remove line items, and schedule them.
  name: Streamlined Orders API
  slug: streamlined-orders-api
- baseURL: https://api.streamlinedpayments.com/api/v1
  baseurl_source: declared
  description: List payouts, including pending ones, and look one up.
  name: Streamlined Payouts API
  slug: streamlined-payouts-api
- baseURL: https://api.streamlinedpayments.com/api/v1
  baseurl_source: declared
  description: Create and update the products and services you sell, import them in bulk, and merge duplicates.
  name: Streamlined Products API
  slug: streamlined-products-api
- baseURL: https://api.streamlinedpayments.com/api/v1
  baseurl_source: declared
  description: 'Read the aging, sales, collections, and customer figures your dashboard and customer pages show. Amounts are in cents, in the currency each response names. See [Reports](/guides/reports) for how each '
  name: Streamlined Reports API
  slug: streamlined-reports-api
- baseURL: https://api.streamlinedpayments.com/api/v1
  baseurl_source: declared
  description: Get a signup link, or an email from our team, for a business you're helping start with Streamlined. For AI agents, with no API key. See [Sign up a business](/guides/sign-up-a-business).
  name: Streamlined Signup API
  slug: streamlined-signup-api
- baseURL: https://api.streamlinedpayments.com/api/v1
  baseurl_source: declared
  description: Record payments you received elsewhere and credit or debit notes, apply payments to invoices, and look up where each one went. See [Record and apply payments](/guides/record-and-apply-payments).
  name: Streamlined Transactions API
  slug: streamlined-transactions-api
- baseURL: https://api.streamlinedpayments.com/api/v1
  baseurl_source: declared
  description: Register HTTPS endpoints to receive events when something changes. See [Webhooks](/guides/webhooks) for signatures, retries and delivery guarantees.
  name: Streamlined Webhooks API
  slug: streamlined-webhooks-api
artifact_total: 35
asyncapis:
- description: ''
  name: Streamlined Webhooks
  slug: streamlined-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/streamlined/agentic-access/streamlined-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/streamlined-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/streamlined/rate-limits/streamlined-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/streamlined-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/streamlined/plans/streamlined-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/streamlined-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/streamlined/rules/streamlined-rules.yml
  title: ''
  type: Spectral
  url: rules/streamlined-rules.yml
- group: design
  href: https://artifacts.apis.io/streamlined/json-ld/streamlined-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/streamlined-context.jsonld
- group: design
  href: https://artifacts.apis.io/streamlined/vocabulary/streamlined-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/streamlined-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/streamlined/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/streamlined/asyncapi/streamlined-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/streamlined-webhooks.yml
- group: design
  href: https://artifacts.apis.io/streamlined/data-model/streamlined-data-model.yml
  title: ''
  type: DataModel
  url: data-model/streamlined-data-model.yml
- group: operate
  href: https://artifacts.apis.io/streamlined/changelog/streamlined-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/streamlined-changelog.yml
- group: design
  href: https://artifacts.apis.io/streamlined/conventions/streamlined-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/streamlined-conventions.yml
- group: design
  href: https://artifacts.apis.io/streamlined/conventions/streamlined-conventions.yml
  title: ''
  type: Conventions
  url: conventions/streamlined-conventions.yml
- group: start
  href: https://artifacts.apis.io/streamlined/sandbox/streamlined-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/streamlined-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/streamlined/scopes/streamlined-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/streamlined-scopes.yml
- group: design
  href: https://artifacts.apis.io/streamlined/lifecycle/streamlined-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/streamlined-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/streamlined/errors/streamlined-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/streamlined-problem-types.yml
- group: design
  href: https://artifacts.apis.io/streamlined/conformance/streamlined-conformance.yml
  title: ''
  type: Conformance
  url: conformance/streamlined-conformance.yml
- group: agent
  href: https://artifacts.apis.io/streamlined/llms/streamlined-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/streamlined-llms.txt
- group: other
  href: https://artifacts.apis.io/streamlined/a2a/streamlined-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/streamlined-a2a.yml
- group: build
  href: https://artifacts.apis.io/streamlined/mcp/streamlined-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/streamlined-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/streamlined/mcp/streamlined-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/streamlined-mcp.yml
- group: auth
  href: https://artifacts.apis.io/streamlined/well-known/streamlined-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/streamlined-help-security.txt
- group: agent
  href: https://artifacts.apis.io/streamlined/well-known/streamlined-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/streamlined-well-known.yml
- group: other
  href: https://artifacts.apis.io/streamlined/hosts/streamlined-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/streamlined-hosts.yml
- group: build
  href: https://artifacts.apis.io/streamlined/integrations/streamlined-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/streamlined-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/streamlined/vendors/streamlined-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/streamlined-vendors.yml
- group: auth
  href: https://artifacts.apis.io/streamlined/authentication/streamlined-authentication.yml
  title: ''
  type: Authentication
  url: authentication/streamlined-authentication.yml
- group: auth
  href: https://artifacts.apis.io/streamlined/security/streamlined-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/streamlined-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.streamlinedpayments.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.streamlinedpayments.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.streamlinedpayments.com/api-reference/orders/list-orders
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.streamlinedpayments.com/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.streamlinedpayments.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://streamlinedpayments.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://streamlinedpayments.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://help.streamlinedpayments.com/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.streamlinedpayments.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.streamlinedpayments.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.streamlinedpayments.com/terms-of-use
- group: start
  title: ''
  type: SignUp
  url: https://app.streamlinedpayments.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.streamlinedpayments.com/session/signin
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/streamlinedpayments
- group: other
  title: ''
  type: DataResidency
  url: https://app.streamlinedpayments.com/privacy-policy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://app.streamlinedpayments.com/privacy-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://app.streamlinedpayments.com/privacy-policy
created: '2026-12-23'
description: 'Streamlined is a B2B invoicing, accounts receivable and payments platform for wholesale and B2B sellers, automating order-to-cash: invoices and reminders, ACH, card, wire and check payments, QuickPay automatic billing, deposit links and automatic payment reconciliation, with real-time sync to Shopify, QuickBooks, NetSuite and HubSpot. Its public REST API and a remote OAuth-protected MCP server let developers and AI assistants manage customers, orders, invoices, payments, payouts and reports. Backed by SignalFire.'
image: https://cdn.prod.website-files.com/63a67e06bc8380addcba3398/64a9ed9611a1b2d91c5d5181_Open%20Graph.png
json_schemas:
- name: CollectionsReport
  property_count: 10
  slug: streamlined-collections-report
- name: CustomerDetail
  property_count: 1
  slug: streamlined-customer-detail
- name: CustomerInsights
  property_count: 23
  slug: streamlined-customer-insights
- name: DepositLink
  property_count: 16
  slug: streamlined-deposit-link
- name: InvoiceDetail
  property_count: 1
  slug: streamlined-invoice-detail
- name: PaymentInstructions
  property_count: 5
  slug: streamlined-payment-instructions
jsonld:
- class_count: 83
  name: Streamlined Context
  property_count: 202
  slug: streamlined-context
layout: provider
mcp_servers:
- description: Streamlined runs a hosted remote MCP server for AI assistants (Claude, ChatGPT, Claude Code, Codex, Cursor). Each person signs in with OAuth and picks Read only or Read and write; the company admin se
  name: Streamlined MCP Server
  slug: streamlined-mcp-server
modified: '2026-12-24'
name: Streamlined
nav: Providers
network: true
overview: 'Streamlined publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Customer addresses API, Customer applications API, Customer files API, and 12 more. Tagged areas include Company, Payments, B2B Payments, Invoicing, and Accounts Receivable.


  The Streamlined catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Streamlined''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 38 more developer resources.'
plans:
- name: Streamlined Plans Pricing
  plan_count: 3
  slug: streamlined-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 2
  name: Streamlined Rate Limits
  slug: streamlined-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Streamlined API Rules
  rule_count: 67
  severity_counts:
    error: 49
    hint: 0
    info: 4
    warn: 14
  slug: streamlined-rules
scopes:
- name: Streamlined Scopes
  scope_count: 2
  slug: streamlined-scopes
  summary_line: 2 scopes
score:
  band: exemplar
  composite: 67.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.51
      facet: regulatory
      mean: 19.5
      score: 42.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 63.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.59
  coverage:
    artifact_dirs: 30
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 81.2
    developer_ergonomics: 55.2
    discoverability: 90.0
    operational_transparency: 64.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 42.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Streamlined Authentication
  slug: streamlined-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Streamlined Domain Security
  slug: streamlined-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: streamlined-collect-a-deposit
  slug: streamlined-collect-a-deposit
  url: https://artifacts.apis.io/streamlined/skills/streamlined-collect-a-deposit.md
- name: streamlined-invoice-a-customer
  slug: streamlined-invoice-a-customer
  url: https://artifacts.apis.io/streamlined/skills/streamlined-invoice-a-customer.md
- name: streamlined-receivables-review
  slug: streamlined-receivables-review
  url: https://artifacts.apis.io/streamlined/skills/streamlined-receivables-review.md
- name: streamlined-record-and-apply-payment
  slug: streamlined-record-and-apply-payment
  url: https://artifacts.apis.io/streamlined/skills/streamlined-record-and-apply-payment.md
slug: streamlined
tags:
- Company
- Payments
- B2B Payments
- Invoicing
- Accounts Receivable
- Order-to-Cash
- Reconciliation
- MCP
website: https://www.streamlinedpayments.com/
---
