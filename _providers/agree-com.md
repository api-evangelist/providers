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
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.2
  scored_at: '2026-12-12'
api_count: 1
apis:
- baseURL: https://secure.agree.com/api/v1
  baseurl_source: declared
  description: 'Create, send, and manage agreements with recipients and field assignments. ## Overview Agreements are documents that require signatures from one or more recipients. Each agreement is created from a te'
  name: Agree.com Agreements API
  slug: agree-com-agreements-api
- baseURL: https://secure.agree.com/api/v1
  baseurl_source: declared
  description: 'Manage your organization''s contacts - the people and companies you do business with. ## Overview Contacts are the foundation of your billing workflow. Before you can send an invoice, you need someone '
  name: Agree.com Contacts API
  slug: agree-com-contacts-api
- baseURL: https://secure.agree.com/api/v1
  baseurl_source: declared
  description: The Customers API from Agree.com — 2 operation(s) for customers.
  name: Agree.com Customers API
  slug: agree-com-customers-api
- baseURL: https://secure.agree.com/api/v1
  baseurl_source: declared
  description: 'Create, send, and track payment requests to your customers. ## Overview Invoices are the core of Agree''s payment system. An invoice represents a request for payment that you send to a customer. When c'
  name: Agree.com Invoices API
  slug: agree-com-invoices-api
- baseURL: https://secure.agree.com/api/v1
  baseurl_source: declared
  description: 'Read-only analytics for revenue, cashflow, and accounts receivable recovery. ## Overview Report endpoints mirror the in-app **Reports** dashboards (`/reports/revenue`, `/reports/cashflow`, `/reports/r'
  name: Agree.com Reports API
  slug: agree-com-reports-api
- baseURL: https://secure.agree.com/api/v1
  baseurl_source: declared
  description: 'Receive real-time notifications when events occur in your Agree account. ## Overview Webhooks push event data to your application as soon as something happens - like when an invoice is paid or a payme'
  name: Agree.com Webhooks API
  slug: agree-com-webhooks-api
- baseURL: https://secure.agree.com
  baseurl_source: declared
  description: 'Bill customers for what they use. A metered subscription has a rate card (a price per unit) and a billing cadence. After each period ends, you report the units used and Agree sends the invoice. These '
  name: Agree.com Subscriptions API
  slug: agree-com-subscriptions-api
artifact_total: 20
asyncapis:
- description: Real-time event notifications from the Agree contract-to-cash platform. Agree POSTs a signed JSON body to endpoints you register through POST /api/v1/webhooks. Twelve event types are published, coveri
  name: Agree.com Webhooks
  slug: agree-com-webhooks-asyncapi
common:
- group: other
  href: https://artifacts.apis.io/agree-com/capabilities/agree-com-capability-edges.yml
  title: ''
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
- group: docs
  href: https://artifacts.apis.io/agree-com/openapi/agree-com-api-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/agree-com-api-openapi.json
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
random_paper: 12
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
  composite: 57.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 19.5
      score: 25.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.94
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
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
  previous_composite: 57.4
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
    score: 25.9
  schema_version: 0.35.0
  scored_at: '2026-12-12'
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
- name: agree-com-send-agreement-for-signature
  slug: agree-com-send-agreement-for-signature
- name: agree-com-webhook-intake
  slug: agree-com-webhook-intake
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
