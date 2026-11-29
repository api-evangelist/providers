---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.6
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: Pinch Payments Agentic Access
  operation_count: 56
  slug: pinch-payments-agentic-access
  summary_line: 56 operations · 26 acting
api_count: 10
apis:
- baseURL: https://api.getpinch.com.au
  baseurl_source: declared
  description: The Connect API from Pinch Payments — 1 operation(s) for connect.
  name: Pinch Payments Connect API
  slug: pinch-payments-connect-api
- baseURL: https://api.getpinch.com.au
  baseurl_source: declared
  description: The Contacts API from Pinch Payments — 2 operation(s) for contacts.
  name: Pinch Payments Contacts API
  slug: pinch-payments-contacts-api
- baseURL: https://api.getpinch.com.au
  baseurl_source: declared
  description: The Events API from Pinch Payments — 2 operation(s) for events.
  name: Pinch Payments Events API
  slug: pinch-payments-events-api
- baseURL: https://api.getpinch.com.au
  baseurl_source: declared
  description: The Fees API from Pinch Payments — 2 operation(s) for fees.
  name: Pinch Payments Fees API
  slug: pinch-payments-fees-api
- baseURL: https://api.getpinch.com.au
  baseurl_source: declared
  description: The Health API from Pinch Payments — 1 operation(s) for health.
  name: Pinch Payments Health API
  slug: pinch-payments-health-api
- baseURL: https://api.getpinch.com.au
  baseurl_source: declared
  description: The Merchant Financial Data API from Pinch Payments — 2 operation(s) for merchant financial data.
  name: Pinch Payments Merchant Financial Data API
  slug: pinch-payments-merchant-financial-data-api
- baseURL: https://api.getpinch.com.au
  baseurl_source: declared
  description: The Merchants API from Pinch Payments — 3 operation(s) for merchants.
  name: Pinch Payments Merchants API
  slug: pinch-payments-merchants-api
- baseURL: https://api.getpinch.com.au
  baseurl_source: declared
  description: The Payers API from Pinch Payments — 4 operation(s) for payers.
  name: Pinch Payments Payers API
  slug: pinch-payments-payers-api
- baseURL: https://api.getpinch.com.au
  baseurl_source: declared
  description: The Payment Links API from Pinch Payments — 3 operation(s) for payment links.
  name: Pinch Payments Payment Links API
  slug: pinch-payments-payment-links-api
- baseURL: https://api.getpinch.com.au
  baseurl_source: declared
  description: The Payments API from Pinch Payments — 7 operation(s) for payments.
  name: Pinch Payments API
  slug: pinch-payments-payments-api
- baseURL: https://api.getpinch.com.au
  baseurl_source: declared
  description: The Plans API from Pinch Payments — 3 operation(s) for plans.
  name: Pinch Payments Plans API
  slug: pinch-payments-plans-api
- baseURL: https://api.getpinch.com.au
  baseurl_source: declared
  description: The Refund API from Pinch Payments — 1 operation(s) for refund.
  name: Pinch Payments Refund API
  slug: pinch-payments-refund-api
- baseURL: https://api.getpinch.com.au
  baseurl_source: declared
  description: The Refunds API from Pinch Payments — 2 operation(s) for refunds.
  name: Pinch Payments Refunds API
  slug: pinch-payments-refunds-api
- baseURL: https://api.getpinch.com.au
  baseurl_source: declared
  description: The Subscriptions API from Pinch Payments — 2 operation(s) for subscriptions.
  name: Pinch Payments Subscriptions API
  slug: pinch-payments-subscriptions-api
- baseURL: https://api.getpinch.com.au
  baseurl_source: declared
  description: The Tokens API from Pinch Payments — 1 operation(s) for tokens.
  name: Pinch Payments Tokens API
  slug: pinch-payments-tokens-api
- baseURL: https://api.getpinch.com.au
  baseurl_source: declared
  description: The Transfers API from Pinch Payments — 3 operation(s) for transfers.
  name: Pinch Payments Transfers API
  slug: pinch-payments-transfers-api
- baseURL: https://api.getpinch.com.au
  baseurl_source: declared
  description: The Webhooks API from Pinch Payments — 2 operation(s) for webhooks.
  name: Pinch Payments Webhooks API
  slug: pinch-payments-webhooks-api
artifact_total: 52
asyncapis:
- description: ''
  name: Pinch Payments Webhooks
  slug: pinch-payments-webhooks
collections:
- collection_type: postman
  name: authentication-api
  slug: postman-pinch-payments-authentication
- collection_type: postman
  name: pinch-api-contacts
  slug: postman-pinch-payments-contacts
- collection_type: postman
  name: pinch-api
  slug: postman-pinch-payments-core
- collection_type: postman
  name: pinch-api-merchant-financial-data
  slug: postman-pinch-payments-merchant-financial-data
- collection_type: postman
  name: pinch-api-merchants
  slug: postman-pinch-payments-merchants
- collection_type: postman
  name: pinch-api-payers
  slug: postman-pinch-payments-payers
- collection_type: postman
  name: pinch-api-payment-links
  slug: postman-pinch-payments-payment-links
- collection_type: postman
  name: pinch-api-payments
  slug: postman-pinch-payments-payments
- collection_type: postman
  name: pinch-api-transfers
  slug: postman-pinch-payments-transfers
- collection_type: postman
  name: pinch-api-webhooks
  slug: postman-pinch-payments-webhooks
- collection_type: open
  name: authentication-api
  slug: open-pinch-payments-authentication
- collection_type: open
  name: pinch-api-contacts
  slug: open-pinch-payments-contacts
- collection_type: open
  name: pinch-api
  slug: open-pinch-payments-core
- collection_type: open
  name: pinch-api-merchant-financial-data
  slug: open-pinch-payments-merchant-financial-data
- collection_type: open
  name: pinch-api-merchants
  slug: open-pinch-payments-merchants
- collection_type: open
  name: pinch-api-payers
  slug: open-pinch-payments-payers
- collection_type: open
  name: pinch-api-payment-links
  slug: open-pinch-payments-payment-links
- collection_type: open
  name: pinch-api-payments
  slug: open-pinch-payments-payments
- collection_type: open
  name: pinch-api-transfers
  slug: open-pinch-payments-transfers
- collection_type: open
  name: pinch-api-webhooks
  slug: open-pinch-payments-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/pinch-payments/plans/pinch-payments-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pinch-payments-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://getpinch.com.au/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/pinch-payments/capabilities/pinch-payments-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/pinch-payments-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/pinch-payments/overview
- group: auth
  href: https://artifacts.apis.io/pinch-payments/scopes/pinch-payments-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pinch-payments-scopes.yml
- group: agent
  href: https://artifacts.apis.io/pinch-payments/agentic-access/pinch-payments-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pinch-payments-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pinch-payments/security/pinch-payments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pinch-payments-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pinch-payments/authentication/pinch-payments-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pinch-payments-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://getpinch.com.au/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.getpinch.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getpinch.com.au/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.getpinch.com.au/reference/things-to-know
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getpinch.com.au/docs/get-started-with-the-pinch-api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PinchPayments
- group: build
  title: ''
  type: Postman
  url: https://github.com/PinchPayments/postman-pinch-api
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getpinch.com.au/
- group: commercial
  title: ''
  type: Pricing
  url: https://getpinch.com.au/pricing
- group: company
  title: ''
  type: Blog
  url: https://getpinch.com.au/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://helpdesk.getpinch.com.au/
- group: start
  title: ''
  type: SignUp
  url: https://app.getpinch.com.au/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getpinch.com.au/Legal/Terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getpinch.com.au/Legal/Privacy/
- group: build
  href: https://artifacts.apis.io/pinch-payments/packages/pinch-payments-packages.yml
  title: ''
  type: Packages
  url: packages/pinch-payments-packages.yml
- group: build
  href: https://artifacts.apis.io/pinch-payments/packages/pinch-payments-packages.yml
  title: ''
  type: SDKs
  url: packages/pinch-payments-packages.yml
- group: agent
  href: https://artifacts.apis.io/pinch-payments/mcp/pinch-payments-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pinch-payments-mcp.yml
- group: build
  href: https://artifacts.apis.io/pinch-payments/mcp/pinch-payments-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/pinch-payments-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pinch-payments/llms/pinch-payments-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pinch-payments-llms.txt
- group: other
  href: https://artifacts.apis.io/pinch-payments/overlays/pinch-payments-core-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pinch-payments-core-overlay.yaml
- group: design
  href: https://artifacts.apis.io/pinch-payments/conformance/pinch-payments-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pinch-payments-conformance.yml
- group: design
  href: https://artifacts.apis.io/pinch-payments/errors/pinch-payments-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pinch-payments-problem-types.yml
- group: build
  href: https://artifacts.apis.io/pinch-payments/errors/pinch-payments-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/pinch-payments-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/pinch-payments/lifecycle/pinch-payments-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pinch-payments-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.getpinch.com.au/docs/versioning
- group: start
  href: https://artifacts.apis.io/pinch-payments/sandbox/pinch-payments-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pinch-payments-sandbox.yml
- group: design
  href: https://artifacts.apis.io/pinch-payments/conventions/pinch-payments-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pinch-payments-conventions.yml
- group: design
  href: https://artifacts.apis.io/pinch-payments/conventions/pinch-payments-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pinch-payments-conventions.yml
- group: operate
  href: https://artifacts.apis.io/pinch-payments/changelog/pinch-payments-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pinch-payments-changelog.yml
- group: design
  href: https://artifacts.apis.io/pinch-payments/components/pinch-payments-components.yml
  title: ''
  type: Components
  url: components/pinch-payments-components.yml
- group: design
  href: https://artifacts.apis.io/pinch-payments/data-model/pinch-payments-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pinch-payments-data-model.yml
- group: design
  href: https://artifacts.apis.io/pinch-payments/asyncapi/pinch-payments-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pinch-payments-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/pinch-payments/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/pinch-payments/terms/pinch-payments-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pinch-payments-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pinch-payments/privacy/pinch-payments-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pinch-payments-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pinch-payments/eligibility/pinch-payments-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pinch-payments-eligibility.yml
created: '2026-07-24'
description: 'Pinch Payments is an Australian, Brisbane-based payment orchestration and payment-facilitator platform that automates invoice collection and receivables for service businesses, bookkeepers, and software platforms across Australia and New Zealand. Marketing itself as "Aussie-Made Payments Infrastructure," Pinch lets merchants accept direct debit (bank account) and card payments (Visa, Mastercard, American Express), build payment plans and subscriptions, tokenise payment sources client-side with its CaptureJS library, and reconcile settlements back into Xero, QuickBooks, and MYOB. Its Glassbox / Managed Merchants offering is a Payfac-as-a-Service seam with KYC, compliance, and sub-merchant onboarding for platforms acting as aggregators or marketplaces. Pinch is genuinely API-first: it ships a fully documented REST API (JSON, OAuth2 client-credentials auth), a ReadMe-hosted developer portal with a live API explorer, per-product OpenAPI 3.1 definitions, a published Postman collection,
  an official .NET SDK, Zapier/n8n/viaSocket no-code connectors, webhooks for real-time events, and an llms.txt + docs MCP server for AI-assisted integration.'
finops:
- has_sources: true
  method: derived
  name: Pinch Payments Finops
  primary_unit: transaction
  service_category: ''
  slug: pinch-payments-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at docs.getpinch.com.au over HTTP; 6 tools listed.
  name: Pinch API Docs MCP
  slug: pinch-api-docs-mcp
modified: '2026-10-06'
name: Pinch Payments
nav: Providers
network: true
overview: 'Pinch Payments publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Connect API, Contacts API, Events API, and 14 more. Tagged areas include Payments, Australia, Payment Gateway, Payment Processing, and Direct Debit.


  The Pinch Payments catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Pinch Payments'' developer surface includes authentication, documentation, API reference, getting-started guide, pricing, engineering blog, signup flow, and 37 more developer resources.'
plans:
- name: Pinch Payments Plans Pricing
  plan_count: 4
  slug: pinch-payments-plans-pricing
- name: Pinch Payments Price Estimates
  plan_count: 0
  slug: pinch-payments-price-estimates
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Pinch Payments API Rules
  rule_count: 46
  severity_counts:
    error: 30
    hint: 0
    info: 2
    warn: 14
  slug: pinch-payments-rules
scopes:
- name: Pinch Payments Scopes
  scope_count: 1
  slug: pinch-payments-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: strong
  composite: 63.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 19.5
      score: 25.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 61.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.66
  coverage:
    artifact_dirs: 39
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 55.2
    developer_ergonomics: 78.0
    discoverability: 76.7
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    - new-zealand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 63.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/pinch-payments/pinch-payments-2026-08-17T081230.png
security:
- kind: authentication
  name: Pinch Payments Authentication
  slug: pinch-payments-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Pinch Payments Domain Security
  slug: pinch-payments-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: Set up a direct debit and reconcile settlement
  slug: pinch-payments-direct-debit-and-reconcile
- name: Onboard a managed (sub-) merchant
  slug: pinch-payments-managed-merchant-onboarding
- name: Create a plan and subscribe a payer
  slug: pinch-payments-plan-and-subscription
- name: Issue an idempotent refund
  slug: pinch-payments-refund-with-nonce
- name: Take a realtime card payment
  slug: pinch-payments-take-card-payment
slug: pinch-payments
tags:
- Payments
- Australia
- Payment Gateway
- Payment Processing
- Direct Debit
- Card Payments
- Subscription
- Billing
- Payment Facilitator
- Account-to-Account
- New Zealand
website: https://getpinch.com.au/
---
