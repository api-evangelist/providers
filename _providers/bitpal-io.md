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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: BitPal Agentic Access
  operation_count: 46
  slug: bitpal-io-agentic-access
  summary_line: 46 operations · 20 acting
api_count: 1
apis:
- description: Hosted Streamable HTTP MCP server (also published as the @bitpal/mcp stdio package) exposing BitPal docs search, integration guides, REST operation schemas, webhook event schemas and error codes witho
  name: BitPal MCP Server
  slug: bitpal-mcp-server
- baseURL: https://api.bitpal.io
  baseurl_source: declared
  description: Create a session per order, send the buyer to the hosted page (or build your own UI), and track it.
  name: BitPal Checkout sessions API
  slug: bitpal-io-checkout-sessions-api
- baseURL: https://api.bitpal.io
  baseurl_source: declared
  description: Buyers who paid you (created automatically from paid sessions) and their recent payments. Scoped to the current mode.
  name: BitPal Customers API
  slug: bitpal-io-customers-api
- baseURL: https://api.bitpal.io
  baseurl_source: declared
  description: The checkout events BitPal emits, with their webhook deliveries — for reconciliation and resending.
  name: BitPal Events API
  slug: bitpal-io-events-api
- baseURL: https://api.bitpal.io
  baseurl_source: declared
  description: Shareable hosted URLs for a price.
  name: BitPal Payment links API
  slug: bitpal-io-payment-links-api
- baseURL: https://api.bitpal.io
  baseurl_source: declared
  description: Catalog objects. Prices are immutable.
  name: BitPal Products & prices API
  slug: bitpal-io-products-prices-api
- baseURL: https://api.bitpal.io
  baseurl_source: declared
  description: 'Reconciliation: payments, payouts and fees for a date range, as JSON pages or one CSV.'
  name: BitPal Reports API
  slug: bitpal-io-reports-api
- baseURL: https://api.bitpal.io
  baseurl_source: declared
  description: Simulate a buyer payment in test mode and follow it, without a wallet; inspect webhook events and their deliveries.
  name: BitPal Sandbox API
  slug: bitpal-io-sandbox-api
- baseURL: https://api.bitpal.io
  baseurl_source: declared
  description: Manage where BitPal delivers signed events.
  name: BitPal Webhook endpoints API
  slug: bitpal-io-webhook-endpoints-api
- baseURL: https://api.bitpal.io
  baseurl_source: declared
  description: Signed JSON events BitPal POSTs to your endpoint. Delivered at least once.
  name: BitPal Webhook events API
  slug: bitpal-io-webhook-events-api
- baseURL: https://api.bitpal.io
  baseurl_source: declared
  description: Charge per API call with HTTP 402 and EIP-3009 authorizations.
  name: BitPal X402 API
  slug: bitpal-io-x402-api
artifact_total: 30
asyncapis:
- description: ''
  name: Bitpal Io Webhooks
  slug: bitpal-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/bitpal-io/agentic-access/bitpal-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bitpal-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/bitpal-io/rate-limits/bitpal-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bitpal-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bitpal-io/plans/bitpal-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bitpal-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bitpal-io/rules/bitpal-io-rules.yml
  title: ''
  type: Spectral
  url: rules/bitpal-io-rules.yml
- group: design
  href: https://artifacts.apis.io/bitpal-io/json-ld/bitpal-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bitpal-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/bitpal-io/vocabulary/bitpal-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bitpal-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bitpal-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bitpal-io/asyncapi/bitpal-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bitpal-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/bitpal-io/data-model/bitpal-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bitpal-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/bitpal-io/conventions/bitpal-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bitpal-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/bitpal-io/conventions/bitpal-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bitpal-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/bitpal-io/sandbox/bitpal-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/bitpal-io-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/bitpal-io/lifecycle/bitpal-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/bitpal-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bitpal-io/lifecycle/bitpal-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bitpal-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bitpal-io/errors/bitpal-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/bitpal-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/bitpal-io/errors/bitpal-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bitpal-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bitpal-io/conformance/bitpal-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bitpal-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bitpal-io/llms/bitpal-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bitpal-io-llms.txt
- group: build
  href: https://artifacts.apis.io/bitpal-io/mcp/bitpal-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/bitpal-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/bitpal-io/mcp/bitpal-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bitpal-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/bitpal-io/hosts/bitpal-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bitpal-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/bitpal-io/vendors/bitpal-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/bitpal-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/bitpal-io/packages/bitpal-io-packages.yml
  title: ''
  type: SDKs
  url: packages/bitpal-io-packages.yml
- group: build
  href: https://artifacts.apis.io/bitpal-io/packages/bitpal-io-packages.yml
  title: ''
  type: Packages
  url: packages/bitpal-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/bitpal-io/authentication/bitpal-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bitpal-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://bitpal.io/
- group: auth
  href: https://artifacts.apis.io/bitpal-io/security/bitpal-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitpal-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://bitpal.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://bitpal.io/docs/md/api.md
- group: start
  title: ''
  type: GettingStarted
  url: https://bitpal.io/docs/md/quickstart.md
- group: start
  title: ''
  type: Login
  url: https://bitpal.io/auth/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bitpal.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bitpal.io/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://bitpal.io/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/superlabs-x/bitpal-checkout-sdk
- group: company
  title: ''
  type: About
  url: https://bitpal.io/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://bitpal.io/privacy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://bitpal.io/docs/
created: '2026-12-24'
description: BitPal (bitpal.io, operated by Definity Labs) is a non-custodial stablecoin checkout for merchants and AI agents. Each order gets its own deposit address committed to the merchant's payout wallet; buyers pay in USDC, USDT or JPYC on networks such as Base, Arbitrum, Solana, BNB Chain, Polygon, Tron and Kaia, and funds settle same-chain, same-token to the merchant. Developers integrate through the BitPal Public REST API, the @bitpal/checkout SDK, no-code payment links, x402 pay-per-call, signed webhooks and a hosted MCP server.
image: https://bitpal.io/og-image.png
json_schemas:
- name: CheckoutSessionListItem
  property_count: 37
  slug: bitpal-io-checkout-session-list-item
- name: CheckoutSession
  property_count: 37
  slug: bitpal-io-checkout-session
- name: CreateCheckoutSessionRequest
  property_count: 12
  slug: bitpal-io-create-checkout-session-request
- name: PublicCheckoutSession
  property_count: 38
  slug: bitpal-io-public-checkout-session
- name: X402PaymentRequest
  property_count: 0
  slug: bitpal-io-x402-payment-request
- name: X402Requirements
  property_count: 0
  slug: bitpal-io-x402-requirements
jsonld:
- class_count: 61
  name: Bitpal Io Context
  property_count: 173
  slug: bitpal-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.bitpal.io requiring an API key; 15 tools listed.
  name: BitPal MCP Server
  slug: bitpal-mcp-server
modified: '2026-12-24'
name: BitPal
nav: Providers
network: true
overview: 'BitPal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Checkout sessions API, Customers API, Events API, and 8 more. Tagged areas include Company, Payments, Cryptocurrency, Stablecoins, and Checkout.


  The BitPal catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  BitPal''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, pricing, and 32 more developer resources.'
plans:
- name: BitPal Plans Pricing
  plan_count: 1
  slug: bitpal-io-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 2
  name: BitPal Rate Limits
  slug: bitpal-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: BitPal API Rules
  rule_count: 58
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 12
  slug: bitpal-io-rules
score:
  band: strong
  composite: 57.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 19.5
      score: 20.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.45
  coverage:
    artifact_dirs: 27
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 77.5
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 38.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 90.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: BitPal Authentication
  slug: bitpal-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: BitPal Domain Security
  slug: bitpal-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: bitpal-io-headless-deposit
  slug: bitpal-io-headless-deposit
  url: https://artifacts.apis.io/bitpal-io/skills/bitpal-io-headless-deposit.md
- name: bitpal-io-hosted-checkout
  slug: bitpal-io-hosted-checkout
  url: https://artifacts.apis.io/bitpal-io/skills/bitpal-io-hosted-checkout.md
- name: bitpal-io-webhook-endpoints
  slug: bitpal-io-webhook-endpoints
  url: https://artifacts.apis.io/bitpal-io/skills/bitpal-io-webhook-endpoints.md
- name: bitpal-io-x402-pay-per-call
  slug: bitpal-io-x402-pay-per-call
  url: https://artifacts.apis.io/bitpal-io/skills/bitpal-io-x402-pay-per-call.md
slug: bitpal-io
tags:
- Company
- Payments
- Cryptocurrency
- Stablecoins
- Checkout
- x402
- Webhook
- MCP
website: https://bitpal.io/
---
