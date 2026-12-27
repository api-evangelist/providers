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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://secure.agree.com/api/v1
  baseurl_source: declared
  description: 'Create, send, and manage agreements with recipients and field assignments. ## Overview Agreements are documents that require signatures from one or more recipients. Each agreement is created from a te'
  name: Agree.com Agreements API
  phrasing_intents:
  - id: AgreeWeb.API.V1.AgreementController.pdf
    intent: Download an agreement's PDF
    question: How do I download the current version of an agreement as a PDF?
  - id: AgreeWeb.API.V1.AgreementController.send
    intent: Send an agreement to its recipients
    question: How do I email an agreement to its signers?
  - id: AgreeWeb.API.V1.AgreementController.create_and_send
    intent: Create and send an agreement from a template
    question: How do I create an agreement from a template and send it in one step?
  - id: AgreeWeb.API.V1.AgreementController.templates
    intent: List agreement templates
    question: What agreement templates are available to my organization?
  - id: AgreeWeb.API.V1.AgreementController.send_reminder
    intent: Email a signing reminder for an agreement
    question: How do I remind signers who haven't signed an agreement yet?
  - id: AgreeWeb.API.V1.AgreementController.index
    intent: List agreements
    question: Which agreements exist in my organization?
  - id: AgreeWeb.API.V1.AgreementController.create
    intent: Create an agreement from a template
    question: How do I create an agreement from a template without sending it yet?
  - id: AgreeWeb.API.V1.AgreementController.show_template
    intent: Get an agreement template
    question: What fields does a particular agreement template have?
  phrasing_ops: 12
  slug: agree-com-agreements-api
- baseURL: https://secure.agree.com/api/v1
  baseurl_source: declared
  description: 'Manage your organization''s contacts - the people and companies you do business with. ## Overview Contacts are the foundation of your billing workflow. Before you can send an invoice, you need someone '
  name: Agree.com Contacts API
  phrasing_intents:
  - id: AgreeWeb.API.V1.ContactController.index
    intent: List contacts
    question: Who are the contacts in my organization's address book?
  - id: AgreeWeb.API.V1.ContactController.create
    intent: Add a contact
    question: How do I add a new person to my address book?
  - id: AgreeWeb.API.V1.ContactController.delete
    intent: Delete a contact
    question: How do I remove a contact from my address book?
  - id: AgreeWeb.API.V1.ContactController.show
    intent: Get a contact
    question: What details are stored for one contact?
  - id: AgreeWeb.API.V1.ContactController.update(2)
    intent: Patch a contact
    question: Can I change just one field on a contact?
  - id: AgreeWeb.API.V1.ContactController.update
    intent: Replace a contact
    question: How do I overwrite a contact's details?
  phrasing_ops: 6
  slug: agree-com-contacts-api
- baseURL: https://secure.agree.com/api/v1
  baseurl_source: declared
  description: The Customers API from Agree.com — 2 operation(s) for customers.
  name: Agree.com Customers API
  phrasing_intents:
  - id: AgreeWeb.API.V1.CustomerController.show
    intent: Get a customer and their contacts
    question: How do I look up a customer's name, business type and address?
  - id: AgreeWeb.API.V1.CustomerController.update(2)
    intent: Patch a customer's details
    question: Can I change just a customer's name without resending everything?
  - id: AgreeWeb.API.V1.CustomerController.update
    intent: Replace a customer's details
    question: How do I change a customer's business type or address?
  - id: AgreeWeb.API.V1.CustomerController.index
    intent: List customers
    question: Which customers are in my address book?
  - id: AgreeWeb.API.V1.CustomerController.create
    intent: Create a customer
    question: How do I add a new business to bill?
  phrasing_ops: 5
  slug: agree-com-customers-api
- baseURL: https://secure.agree.com/api/v1
  baseurl_source: declared
  description: 'Create, send, and track payment requests to your customers. ## Overview Invoices are the core of Agree''s payment system. An invoice represents a request for payment that you send to a customer. When c'
  name: Agree.com Invoices API
  phrasing_intents:
  - id: AgreeWeb.API.V1.InvoiceController.receipt_pdf
    intent: Download a paid invoice's receipt PDF
    question: Where do I get the receipt PDF for a paid invoice?
  - id: AgreeWeb.API.V1.InvoiceController.mark_as_sent
    intent: Mark an invoice as sent
    question: How do I mark an invoice as sent?
  - id: AgreeWeb.API.V1.InvoiceController.send
    intent: Send an invoice to its recipient
    question: How do I send an invoice to its recipient?
  - id: AgreeWeb.API.V1.InvoiceController.index
    intent: List invoices
    question: Which invoices have I sent?
  - id: AgreeWeb.API.V1.InvoiceController.create
    intent: Create an invoice
    question: How do I create an invoice for a customer?
  - id: AgreeWeb.API.V1.InvoiceController.pdf
    intent: Download an invoice PDF
    question: Where do I get the PDF of an invoice?
  - id: AgreeWeb.API.V1.InvoiceController.delete
    intent: Delete an invoice
    question: How do I delete an invoice?
  - id: AgreeWeb.API.V1.InvoiceController.show
    intent: Get an invoice
    question: What are the details of a specific invoice?
  phrasing_ops: 12
  slug: agree-com-invoices-api
- baseURL: https://secure.agree.com/api/v1
  baseurl_source: declared
  description: 'Read-only analytics for revenue, cashflow, and accounts receivable recovery. ## Overview Report endpoints mirror the in-app **Reports** dashboards (`/reports/revenue`, `/reports/cashflow`, `/reports/r'
  name: Agree.com Reports API
  phrasing_intents:
  - id: AgreeWeb.API.V1.ReportController.revenue_stats
    intent: Get ARR, MRR and net revenue retention
    question: What is my annual and monthly recurring revenue?
  - id: AgreeWeb.API.V1.ReportController.recovery_aging_trend
    intent: Track overdue amounts and days overdue
    question: How much is overdue and how many days overdue on average?
  - id: AgreeWeb.API.V1.ReportController.revenue_chart
    intent: Chart MRR and ARR history and forecast
    question: How has my MRR and ARR trended over time?
  - id: AgreeWeb.API.V1.ReportController.recovery_leakage_stage_durations
    intent: Compare average days between invoice stages
    question: How long do invoices spend in each stage compared to last six months?
  - id: AgreeWeb.API.V1.ReportController.recovery_leakage_stats
    intent: Count and value invoices by stage
    question: How many invoices are drafted, outstanding, overdue and paid?
  - id: AgreeWeb.API.V1.ReportController.recovery_leakage_waterfall
    intent: Show the invoice progression waterfall
    question: What does the invoice progression waterfall look like?
  - id: AgreeWeb.API.V1.ReportController.cashflow_chart
    intent: Chart cash collected history and forecast
    question: How much cash have I collected each month?
  - id: AgreeWeb.API.V1.ReportController.recovery_leakage_stalled_invoices
    intent: List invoices stuck in a workflow stage
    question: Which invoices are stuck in a workflow stage?
  phrasing_ops: 15
  slug: agree-com-reports-api
- baseURL: https://secure.agree.com/api/v1
  baseurl_source: declared
  description: 'Receive real-time notifications when events occur in your Agree account. ## Overview Webhooks push event data to your application as soon as something happens - like when an invoice is paid or a payme'
  name: Agree.com Webhooks API
  phrasing_intents:
  - id: AgreeWeb.API.V1.WebhookEndpointController.index
    intent: List webhook endpoints
    question: Which webhook endpoints does my organization have?
  - id: AgreeWeb.API.V1.WebhookEndpointController.create
    intent: Create a webhook endpoint
    question: How do I get paid-in-full events delivered to my server?
  - id: AgreeWeb.API.V1.WebhookEndpointController.delete
    intent: Delete a webhook endpoint
    question: How do I stop events being delivered to a URL?
  - id: AgreeWeb.API.V1.WebhookEndpointController.show
    intent: Get a webhook endpoint
    question: What URL and events does a specific webhook endpoint deliver to?
  - id: AgreeWeb.API.V1.WebhookEndpointController.update(2)
    intent: Patch a webhook endpoint
    question: Can I change just the events a webhook endpoint listens to?
  - id: AgreeWeb.API.V1.WebhookEndpointController.update
    intent: Update a webhook endpoint
    question: Can I change the URL of an existing webhook endpoint?
  - id: AgreeWeb.API.V1.WebhookEndpointController.test
    intent: Send a test webhook
    question: How do I check that my webhook endpoint is receiving events?
  phrasing_ops: 7
  slug: agree-com-webhooks-api
- baseURL: https://secure.agree.com
  baseurl_source: declared
  description: 'Bill customers for what they use. A metered subscription has a rate card (a price per unit) and a billing cadence. After each period ends, you report the units used and Agree sends the invoice. These '
  name: Agree.com Subscriptions API
  phrasing_intents:
  - id: AgreeWeb.API.V1.MeteredBillingController.period
    intent: Get a usage period and its invoice
    question: What usage did a customer bill for in a metered billing period?
  - id: AgreeWeb.API.V1.MeteredBillingController.index
    intent: List metered subscriptions
    question: Which subscriptions are set up for metered billing?
  - id: AgreeWeb.API.V1.MeteredBillingController.create
    intent: Create a metered subscription
    question: How do I bill a customer for usage instead of a flat fee?
  - id: AgreeWeb.API.V1.MeteredBillingController.show
    intent: Get a metered subscription
    question: What rate card and current period does a metered subscription have?
  - id: AgreeWeb.API.V1.MeteredBillingController.commit
    intent: Commit usage and send the metered invoice
    question: How do I bill a customer for the usage I recorded?
  - id: AgreeWeb.API.V1.MeteredBillingController.periods
    intent: List usage periods
    question: Which metered billing periods are still waiting for usage?
  phrasing_ops: 6
  slug: agree-com-subscriptions-api
artifact_total: 20
asyncapis:
- description: Real-time event notifications from the Agree contract-to-cash platform. Agree POSTs a signed JSON body to endpoints you register through POST /api/v1/webhooks. Twelve event types are published, coveri
  name: Agree.com Webhooks
  slug: agree-com-webhooks-asyncapi
common:
- group: other
  href: https://artifacts.apis.io/agree-com/capabilities/agree-com-capability-edges.yml
  title: Agree.com Business Capability Map
  type: CapabilityMap
  url: capabilities/agree-com-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://agree.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://agree.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://secure.agree.com/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://secure.agree.com/documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://secure.agree.com/documentation#section/Introduction/Quick-Start
- group: commercial
  title: ''
  type: Pricing
  url: https://agree.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://secure.agree.com/signup
- group: start
  title: ''
  type: Login
  url: https://secure.agree.com/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agree.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agree.com/privacy
- group: build
  title: ''
  type: Integrations
  url: https://agree.com/integrations
- group: agent
  href: https://artifacts.apis.io/agree-com/mcp/agree-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agree-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/agree-com/well-known/agree-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agree-com-well-known.yml
- group: auth
  href: https://artifacts.apis.io/agree-com/authentication/agree-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agree-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/agree-com/scopes/agree-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/agree-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/agree-com/conventions/agree-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agree-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/agree-com/errors/agree-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agree-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agree-com/data-model/agree-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agree-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/agree-com/lifecycle/agree-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agree-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/agree-com/conformance/agree-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agree-com-conformance.yml
- group: docs
  href: https://artifacts.apis.io/agree-com/asyncapi/agree-com-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/agree-com-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/agree-com/asyncapi/agree-com-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/agree-com-webhooks-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/agree-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/agree-com/llms/agree-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agree-com-llms.txt
- group: other
  href: https://artifacts.apis.io/agree-com/overlays/agree-com-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/agree-com-api-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/agree-com/plans/agree-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agree-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/agree-com/rate-limits/agree-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agree-com-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/agree-com/packages/agree-com-packages.yml
  title: ''
  type: Packages
  url: packages/agree-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/agree-com/security/agree-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agree-com-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/agree-com/terms/agree-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agree-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agree-com/privacy/agree-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agree-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agree-com/eligibility/agree-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agree-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agree-com/ai-preferences/agree-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agree-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/agree-com/data-license/agree-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agree-com-data-license.yml
created: '2026-09-12'
description: Agree.com is a contract-to-cash platform that combines free, unlimited e-signatures with invoicing, billing and integrated payments, positioning itself directly against DocuSign and Bill.com by giving the signature product away and monetizing the money movement that follows it. The company raised a $7.2M seed round led by Pelion Venture Partners in May 2025 after a $3M pre-seed led by Better Tomorrow Ventures. It markets an "agentic revenue operating system" built from named AI agents for contracts, billing, collections, recovery, reconciliation and insight. For developers it publishes a 56-operation REST API covering agreements, invoices, contacts, customers, cash-flow and recovery reporting, and webhooks, described by a real OpenAPI 3.0 document served anonymously at secure.agree.com/documentation/openapi, plus a hosted remote MCP server at secure.agree.com/mcp discoverable through RFC 9728 protected resource metadata and guarded by an OAuth 2.1 authorization server with PKCE
  and dynamic client registration.
finops:
- has_sources: true
  method: derived
  name: Agree.com Finops
  primary_unit: subscription
  service_category: ''
  slug: agree-com-finops
  template: false
image: https://agree.com/img/social/social-media-card.png
layout: provider
mcp_servers:
- description: 'Agree.com operates a hosted, remote Model Context Protocol server at https://secure.agree.com/mcp. It was discovered through RFC 9728 protected-resource metadata rather than the documentation: the res'
  name: Agree.com MCP Server
  slug: agree-com-mcp-server
modified: '2026-09-12'
name: Agree.com
nav: Providers
network: true
overview: 'Agree.com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Agreements API, Contacts API, Customers API, and 4 more. Tagged areas include Agreements, E-Signature, Contract Management, Invoicing, and Billing.


  The Agree.com catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Agree.com''s developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, authentication, and 29 more developer resources.'
plans:
- name: Agree.com Plans Pricing
  plan_count: 4
  slug: agree-com-plans-pricing
- name: Agree.com Price Estimates
  plan_count: 0
  slug: agree-com-price-estimates
random_paper: 0
rate_limits:
- limit_count: 0
  name: Agree.com Rate Limits
  slug: agree-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Agree.com API Rules
  rule_count: 66
  severity_counts:
    error: 56
    hint: 0
    info: 3
    warn: 7
  slug: agree-com-rules
scopes:
- name: Agree.com Scopes
  scope_count: 1
  slug: agree-com-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 58.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.22
      facet: regulatory
      mean: 19.5
      score: 27.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.19
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 31.8
    contract_quality: 74.9
    developer_ergonomics: 50.6
    discoverability: 75.0
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.2
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/agree-com/agree-com-2026-10-11T093252.png
security:
- kind: authentication
  name: Agree.com Authentication
  slug: agree-com-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Agree.com Domain Security
  slug: agree-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: agree-com-invoice-and-collect
  slug: agree-com-invoice-and-collect
  url: https://artifacts.apis.io/agree-com/skills/agree-com-invoice-and-collect.md
- name: agree-com-send-agreement-for-signature
  slug: agree-com-send-agreement-for-signature
  url: https://artifacts.apis.io/agree-com/skills/agree-com-send-agreement-for-signature.md
- name: agree-com-webhook-intake
  slug: agree-com-webhook-intake
  url: https://artifacts.apis.io/agree-com/skills/agree-com-webhook-intake.md
slug: agree-com
tags:
- Agreements
- E-Signature
- Contract Management
- Invoicing
- Billing
- Payments
- Accounts Receivable
- Fintech
- Financial Services
- Webhook
- MCP
- Agent-Native
website: https://agree.com/
---
