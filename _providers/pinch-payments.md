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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.3
  scored_at: '2026-12-26'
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
  phrasing_intents:
  - id: tokens
    intent: Get a Connect access token
    question: How do I get an access token for the Connect API?
  phrasing_ops: 1
  slug: pinch-payments-connect-api
- baseURL: https://api.getpinch.com.au
  baseurl_source: declared
  description: The Contacts API from Pinch Payments — 2 operation(s) for contacts.
  name: Pinch Payments Contacts API
  phrasing_intents:
  - id: delete-contact
    intent: Delete a contact
    question: How do I remove a contact from my merchant account?
  - id: get-contact
    intent: Get a contact
    question: Can I look up one contact by ID?
  - id: get-contacts
    intent: List contacts
    question: Which contacts are on file for my merchant?
  - id: save-contact
    intent: Create or update a contact
    question: How do I add a new contact or update an existing one?
  phrasing_ops: 4
  slug: pinch-payments-contacts-api
- baseURL: https://api.getpinch.com.au
  baseurl_source: declared
  description: The Events API from Pinch Payments — 2 operation(s) for events.
  name: Pinch Payments Events API
  phrasing_intents:
  - id: get-event
    intent: Get a payment event
    question: What happened in a particular payment event?
  - id: list-all-events
    intent: List payment events
    question: Which payment events happened over a date range?
  phrasing_ops: 2
  slug: pinch-payments-events-api
- baseURL: https://api.getpinch.com.au
  baseurl_source: declared
  description: The Fees API from Pinch Payments — 2 operation(s) for fees.
  name: Pinch Payments Fees API
  phrasing_intents:
  - id: calculate-fees
    intent: Calculate fees for a transaction
    question: How much will I pay in fees for a charge of a given amount?
  - id: get-fees
    intent: Get the current fee schedule
    question: What are the current fees for my merchant?
  phrasing_ops: 2
  slug: pinch-payments-fees-api
- baseURL: https://api.getpinch.com.au
  baseurl_source: declared
  description: The Health API from Pinch Payments — 1 operation(s) for health.
  name: Pinch Payments Health API
  phrasing_intents:
  - id: health
    intent: Check an auth token's health
    question: Is my auth token still valid?
  phrasing_ops: 1
  slug: pinch-payments-health-api
- baseURL: https://api.getpinch.com.au
  baseurl_source: declared
  description: The Merchant Financial Data API from Pinch Payments — 2 operation(s) for merchant financial data.
  name: Pinch Payments Merchant Financial Data API
  phrasing_intents:
  - id: getCurrentMerchantFinancialData
    intent: Get the most recent merchant financial data
    question: What is the most recent financial data on file for my merchant account?
  - id: saveMerchantFinancialData
    intent: Save or update merchant financial data
    question: How do I report my total annual turnover and card sales?
  phrasing_ops: 2
  slug: pinch-payments-merchant-financial-data-api
- baseURL: https://api.getpinch.com.au
  baseurl_source: declared
  description: The Merchants API from Pinch Payments — 3 operation(s) for merchants.
  name: Pinch Payments Merchants API
  phrasing_intents:
  - id: create-managed-merchant
    intent: Create a managed merchant
    question: How do I onboard a new merchant under my account?
  - id: list-managed-merchants
    intent: List managed merchants
    question: Which merchants have I managed through Pinch?
  - id: update-merchant
    intent: Update a managed merchant
    question: Can I change a managed merchant's bank account details?
  - id: upload-document
    intent: Upload a compliance document for a merchant
    question: How do I upload a bank statement for a merchant?
  phrasing_ops: 4
  slug: pinch-payments-merchants-api
- baseURL: https://api.getpinch.com.au
  baseurl_source: declared
  description: The Payers API from Pinch Payments — 4 operation(s) for payers.
  name: Pinch Payments Payers API
  phrasing_intents:
  - id: create-payment-source
    intent: Add a bank account or card to a payer
    question: How do I let a payer add a bank account or credit card?
  - id: delete-payer
    intent: Delete a payer
    question: How do I delete a payer?
  - id: get-payer
    intent: Get a payer's details
    question: What are the details of a payer?
  - id: delete-payment-source
    intent: Remove a payment source from a payer
    question: How do I remove a bank account from a payer?
  - id: list-payers
    intent: List payers
    question: Who are my payers?
  - id: save-payer
    intent: Create or update a payer
    question: How do I add a new payer?
  phrasing_ops: 6
  slug: pinch-payments-payers-api
- baseURL: https://api.getpinch.com.au
  baseurl_source: declared
  description: The Payment Links API from Pinch Payments — 3 operation(s) for payment links.
  name: Pinch Payments Payment Links API
  phrasing_intents:
  - id: create-payment-link
    intent: Create a payment link
    question: How do I send a customer a link to pay me?
  - id: get-payment-links
    intent: List payment links
    question: Which payment links have I created?
  - id: delete-payment-link
    intent: Delete a payment link
    question: How do I remove a payment link I no longer need?
  - id: get-payment-link
    intent: Get a payment link
    question: What are the details of one payment link?
  - id: get-payment-links-by-payer
    intent: List a payer's payment links
    question: Which payment links have been created for a particular payer?
  phrasing_ops: 5
  slug: pinch-payments-payment-links-api
- baseURL: https://api.getpinch.com.au
  baseurl_source: declared
  description: The Payments API from Pinch Payments — 7 operation(s) for payments.
  name: Pinch Payments API
  phrasing_intents:
  - id: check-payment-nonce
    intent: Check a payment nonce
    question: How do I verify a payment nonce before charging a card?
  - id: delete-payment
    intent: Delete a payment
    question: Can I cancel a payment that hasn't been processed yet?
  - id: get-payment
    intent: Get a payment
    question: What are the details of a specific payment?
  - id: list-payments-for-payer
    intent: List a payer's payments
    question: Which payments have been made by a particular payer?
  - id: list-processed-payments
    intent: List processed payments
    question: Which payments have already been processed?
  - id: list-scheduled-payments
    intent: List scheduled payments
    question: Which payments are scheduled for the future?
  - id: realtime-payment
    intent: Charge a payer in real time
    question: How do I charge a payer's card immediately?
  - id: save-payment
    intent: Schedule a payment
    question: How do I schedule a payment for a future date?
  phrasing_ops: 8
  slug: pinch-payments-payments-api
- baseURL: https://api.getpinch.com.au
  baseurl_source: declared
  description: The Plans API from Pinch Payments — 3 operation(s) for plans.
  name: Pinch Payments Plans API
  phrasing_intents:
  - id: get_plans-planid-calculated-payments
    intent: Calculate a plan's payments
    question: How much will a plan charge over time?
  - id: delete-plan
    intent: Delete a plan
    question: How do I delete a plan?
  - id: get-plan
    intent: Get a plan
    question: What are the details of a plan?
  - id: list-plans
    intent: List plans
    question: Which plans have I created?
  - id: save-plan
    intent: Create or update a plan
    question: How do I create a plan with fixed payments?
  phrasing_ops: 5
  slug: pinch-payments-plans-api
- baseURL: https://api.getpinch.com.au
  baseurl_source: declared
  description: The Refund API from Pinch Payments — 1 operation(s) for refund.
  name: Pinch Payments Refund API
  phrasing_intents:
  - id: get-refund
    intent: Get a refund
    question: What is the status of a refund I issued?
  phrasing_ops: 1
  slug: pinch-payments-refund-api
- baseURL: https://api.getpinch.com.au
  baseurl_source: declared
  description: The Refunds API from Pinch Payments — 2 operation(s) for refunds.
  name: Pinch Payments Refunds API
  phrasing_intents:
  - id: check-refund-nonce
    intent: Check whether a refund nonce is taken
    question: Has this refund nonce already been used?
  - id: create-a-refund
    intent: Refund a payment
    question: How do I refund a customer's payment?
  - id: list-refunds
    intent: List refunds
    question: Which refunds have been issued?
  phrasing_ops: 3
  slug: pinch-payments-refunds-api
- baseURL: https://api.getpinch.com.au
  baseurl_source: declared
  description: The Subscriptions API from Pinch Payments — 2 operation(s) for subscriptions.
  name: Pinch Payments Subscriptions API
  phrasing_intents:
  - id: cancel-subscription
    intent: Cancel a subscription
    question: How do I cancel a subscription?
  - id: get-subscription
    intent: Get a subscription
    question: How do I see the plan and status of a subscription?
  - id: create-subscription
    intent: Subscribe a payer to a plan
    question: How do I subscribe a payer to a plan?
  - id: list-subscriptions
    intent: List subscriptions
    question: Which subscriptions does a payer have?
  phrasing_ops: 4
  slug: pinch-payments-subscriptions-api
- baseURL: https://api.getpinch.com.au
  baseurl_source: declared
  description: The Tokens API from Pinch Payments — 1 operation(s) for tokens.
  name: Pinch Payments Tokens API
  phrasing_intents:
  - id: tokenise
    intent: Tokenise a credit card or bank account
    question: How do I turn a card number into a token I can charge later?
  phrasing_ops: 1
  slug: pinch-payments-tokens-api
- baseURL: https://api.getpinch.com.au
  baseurl_source: declared
  description: The Transfers API from Pinch Payments — 3 operation(s) for transfers.
  name: Pinch Payments Transfers API
  phrasing_intents:
  - id: get-transfer
    intent: Get a transfer
    question: What are the details of a transfer?
  - id: list-all-transfers
    intent: List all transfers
    question: Which transfers have been processed?
  - id: list-transfer-line-items
    intent: List line items of a transfer
    question: What line items make up a transfer?
  phrasing_ops: 3
  slug: pinch-payments-transfers-api
- baseURL: https://api.getpinch.com.au
  baseurl_source: declared
  description: The Webhooks API from Pinch Payments — 2 operation(s) for webhooks.
  name: Pinch Payments Webhooks API
  phrasing_intents:
  - id: create-or-update-webhook
    intent: Create or update a webhook
    question: How do I register a callback URL to receive events?
  - id: list-webhooks
    intent: List webhooks
    question: Which webhooks are registered on my account?
  - id: delete-webhook
    intent: Delete a webhook
    question: How do I stop a webhook from receiving events?
  - id: get-webhook
    intent: Get a webhook
    question: What URI and event types does a specific webhook use?
  phrasing_ops: 4
  slug: pinch-payments-webhooks-api
artifact_total: 53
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
  href: https://artifacts.apis.io/pinch-payments/finops/pinch-payments-finops.yml
  title: ''
  type: FinOps
  url: finops/pinch-payments-finops.yml
- group: design
  href: https://artifacts.apis.io/pinch-payments/rules/pinch-payments-rules.yml
  title: ''
  type: Spectral
  url: rules/pinch-payments-rules.yml
- group: design
  href: https://artifacts.apis.io/pinch-payments/vocabulary/pinch-payments-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pinch-payments-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pinch-payments/well-known/pinch-payments-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pinch-payments-well-known.yml
- group: other
  href: https://artifacts.apis.io/pinch-payments/hosts/pinch-payments-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pinch-payments-hosts.yml
- group: build
  href: https://artifacts.apis.io/pinch-payments/integrations/pinch-payments-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pinch-payments-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pinch-payments/vendors/pinch-payments-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pinch-payments-vendors.yml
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
  title: Pinch Payments Business Capability Map
  type: X-CapabilityMap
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
  title: Pinch .NET SDK (NuGet)
  type: SDKs
  url: packages/pinch-payments-packages.yml
- group: agent
  href: https://artifacts.apis.io/pinch-payments/mcp/pinch-payments-mcp.yml
  title: Pinch API Docs MCP
  type: MCPServer
  url: mcp/pinch-payments-mcp.yml
- group: build
  href: https://artifacts.apis.io/pinch-payments/mcp/pinch-payments-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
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


  Pinch Payments'' developer surface includes authentication, documentation, API reference, getting-started guide, pricing, engineering blog, signup flow, and 44 more developer resources.'
plans:
- name: Pinch Payments Plans Pricing
  plan_count: 4
  slug: pinch-payments-plans-pricing
- name: Pinch Payments Price Estimates
  plan_count: 0
  slug: pinch-payments-price-estimates
random_paper: 16
rate_limits:
- limit_count: 0
  name: Pinch Payments Rate Limits
  slug: pinch-payments-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Pinch Payments API Rules
  rule_count: 45
  severity_counts:
    error: 24
    hint: 0
    info: 3
    warn: 18
  slug: pinch-payments-rules
scopes:
- name: Pinch Payments Scopes
  scope_count: 1
  slug: pinch-payments-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: strong
  composite: 65.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 19.5
      score: 26.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 62.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.09
  coverage:
    artifact_dirs: 45
    catalog_earned: 60.8
    catalog_earned_first_party: 12.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.7
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 55.2
    developer_ergonomics: 80.7
    discoverability: 80.0
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    - new-zealand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 63.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
- name: set-up-a-direct-debit-and-reconcile-settlement
  slug: pinch-payments-direct-debit-and-reconcile
  url: https://artifacts.apis.io/pinch-payments/skills/pinch-payments-direct-debit-and-reconcile.md
- name: Onboard a managed (sub-) merchant
  slug: pinch-payments-managed-merchant-onboarding
  url: https://artifacts.apis.io/pinch-payments/skills/pinch-payments-managed-merchant-onboarding.md
- name: create-a-plan-and-subscribe-a-payer
  slug: pinch-payments-plan-and-subscription
  url: https://artifacts.apis.io/pinch-payments/skills/pinch-payments-plan-and-subscription.md
- name: issue-an-idempotent-refund
  slug: pinch-payments-refund-with-nonce
  url: https://artifacts.apis.io/pinch-payments/skills/pinch-payments-refund-with-nonce.md
- name: take-a-realtime-card-payment
  slug: pinch-payments-take-card-payment
  url: https://artifacts.apis.io/pinch-payments/skills/pinch-payments-take-card-payment.md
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
