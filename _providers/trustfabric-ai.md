---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 182
  human_in_the_loop: 7
  name: TrustFabric Agentic Access
  operation_count: 345
  slug: trustfabric-ai-agentic-access
  summary_line: 345 operations · 182 acting · 7 human-in-the-loop
api_count: 1
apis:
- description: Payment orchestration platform API as documented in the developer portal.
  name: PAID API
  slug: paid-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Embedded component authentication tokens
  name: TrustFabric Account Sessions API
  slug: trustfabric-ai-account-sessions-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Card account updater service for detecting expired, replaced, or closed cards
  name: TrustFabric Account Updater API
  slug: trustfabric-ai-account-updater-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Merchant account management
  name: TrustFabric Accounts API
  slug: trustfabric-ai-accounts-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Action-required notification inbox
  name: TrustFabric Actions API
  slug: trustfabric-ai-actions-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Activity stream and event correlation
  name: TrustFabric Activity API
  slug: trustfabric-ai-activity-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Self-serve sandbox and merchant-issued agent key management for MCP callers
  name: TrustFabric Agent Keys API
  slug: trustfabric-ai-agent-keys-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Scoped API key management
  name: TrustFabric API Keys API
  slug: trustfabric-ai-api-keys-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: API version management and deprecation
  name: TrustFabric API Versioning API
  slug: trustfabric-ai-api-versioning-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Audit trail, chain verification, and export
  name: TrustFabric Audit API
  slug: trustfabric-ai-audit-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Authentication, SSO, and MFA
  name: TrustFabric Auth API
  slug: trustfabric-ai-auth-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Plans, subscriptions, and billing cycles
  name: TrustFabric Billing API
  slug: trustfabric-ai-billing-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Binance Pay webhook ingestion with RSA-SHA256 verification over canonical timestamp+nonce+body
  name: TrustFabric Binance Pay API
  slug: trustfabric-ai-binance-pay-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Hosted and embedded checkout sessions
  name: TrustFabric Checkout API
  slug: trustfabric-ai-checkout-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: White-label checkout customization and branding
  name: TrustFabric Checkout Theme API
  slug: trustfabric-ai-checkout-theme-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: ClearBank GBP/EUR domestic + SEPA Instant webhook ingestion with RSA-SHA256 verification
  name: TrustFabric Clear Bank API
  slug: trustfabric-ai-clearbank-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: On-demand and scheduled compliance report generation
  name: TrustFabric Compliance Reports API
  slug: trustfabric-ai-compliance-reports-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Per-rail consent matrix, grant ledger, and foregone-value (shadow-value) estimates
  name: TrustFabric Consent API
  slug: trustfabric-ai-consent-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Bitcoin / Ethereum watch-only address registration and inbound transaction monitoring
  name: TrustFabric Crypto API
  slug: trustfabric-ai-crypto-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Dynamic currency conversion offers
  name: TrustFabric DCC API
  slug: trustfabric-ai-dcc-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Dispute/chargeback lifecycle and evidence
  name: TrustFabric Disputes API
  slug: trustfabric-ai-disputes-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Dwolla ACH webhook ingestion and bank-account R-code propagation
  name: TrustFabric Dwolla API
  slug: trustfabric-ai-dwolla-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Ledger events and reconciliation queries
  name: TrustFabric Financial Events API
  slug: trustfabric-ai-financial-events-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Fraud signal collection, risk assessment, and rule management
  name: TrustFabric Fraud Signals API
  slug: trustfabric-ai-fraud-signals-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Cross-border routing rules and preview
  name: TrustFabric Geo Routing API
  slug: trustfabric-ai-geo-routing-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Stored-value gift card issuance, redemption, reloading, and balance management
  name: TrustFabric Gift Cards API
  slug: trustfabric-ai-gift-cards-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Health, readiness, and metrics endpoints
  name: TrustFabric Health API
  slug: trustfabric-ai-health-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Installment plans and BNPL provider hooks (Klarna, Affirm, Afterpay, internal)
  name: TrustFabric Installments API
  slug: trustfabric-ai-installments-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: 'Model Context Protocol agent surface: JSON-RPC tool calling (streamable HTTP + legacy SSE transports) and discovery documents'
  name: TrustFabric MCP API
  slug: trustfabric-ai-mcp-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Network token provisioning, lifecycle management, and cryptogram generation
  name: TrustFabric Network Tokenization API
  slug: trustfabric-ai-network-tokenization-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Balance transactions and platform notifications
  name: TrustFabric Observer API
  slug: trustfabric-ai-observer-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Hosted onboarding for sub-merchants
  name: TrustFabric Onboarding API
  slug: trustfabric-ai-onboarding-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Multi-party payout orchestration
  name: TrustFabric Orchestration API
  slug: trustfabric-ai-orchestration-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: 'Payment intent lifecycle: create, authorize, capture, refund'
  name: TrustFabric Payment Intents API
  slug: trustfabric-ai-payment-intents-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: 'Payment method vault: card and bank account tokenization'
  name: TrustFabric Payment Methods API
  slug: trustfabric-ai-payment-methods-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Payout, split, and transfer management
  name: TrustFabric Payouts API
  slug: trustfabric-ai-payouts-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Plaid bank-account linking, balance / identity retrieval, item lifecycle
  name: TrustFabric Plaid API
  slug: trustfabric-ai-plaid-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: 'Platform management: legal entities, account holders, balance accounts, transfer instruments, capabilities, payout programs, onboarding links, reserves'
  name: TrustFabric Platform API
  slug: trustfabric-ai-platform-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Provider registry and connection management
  name: TrustFabric Providers API
  slug: trustfabric-ai-providers-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Per-merchant rate limit configuration
  name: TrustFabric Rate Limits API
  slug: trustfabric-ai-rate-limits-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Statement ingestion, reconciliation runs, and reports
  name: TrustFabric Reconciliation API
  slug: trustfabric-ai-reconciliation-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: 'BI export: financial events, settlements, reconciliation, summary'
  name: TrustFabric Reports API
  slug: trustfabric-ai-reports-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: PEP, sanctions, and adverse media screening with watchlist management
  name: TrustFabric Screening API
  slug: trustfabric-ai-screening-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Settlement lifecycle management
  name: TrustFabric Settlements API
  slug: trustfabric-ai-settlements-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Solana SPL token (USDC) receive, refund, and disburse. Outbound paths refuse without a configured SolanaSigner
  name: TrustFabric Solana API
  slug: trustfabric-ai-solana-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Platform tax report generation, filing, settings, and annual summaries (1099-K, VAT, GST, DAC7)
  name: TrustFabric Tax Reporting API
  slug: trustfabric-ai-tax-reporting-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Sandbox/test mode toggle
  name: TrustFabric Test Mode API
  slug: trustfabric-ai-test-mode-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Terms of service version management and acceptance tracking
  name: TrustFabric TOS Acceptance API
  slug: trustfabric-ai-tos-acceptance-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Configurable transaction monitoring rules, evaluation, and alert management
  name: TrustFabric Transaction Monitoring API
  slug: trustfabric-ai-transaction-monitoring-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: USDC stablecoin deposit address issuance, transaction listing, and inbound finality
  name: TrustFabric USDC API
  slug: trustfabric-ai-usdc-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Document verification and requirement management
  name: TrustFabric Verification API
  slug: trustfabric-ai-verification-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: Webhook event management, testing, and replay
  name: TrustFabric Webhooks API
  slug: trustfabric-ai-webhooks-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: 'x402 payment-challenge protocol: discovery, challenge issuance, and payment-receipt verification'
  name: TrustFabric X402 API
  slug: trustfabric-ai-x402-api
- baseURL: https://api.trustfabric.ai
  baseurl_source: declared
  description: PayPal webhook ingestion (order / capture / refund / dispute) with REST cert-chain signature verification
  name: TrustFabric Pay Pal API
  slug: trustfabric-ai-pay-pal-api
artifact_total: 61
asyncapis:
- description: ''
  name: Trustfabric Ai Webhooks
  slug: trustfabric-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/trustfabric-ai/capabilities/trustfabric-ai-capability-edges.yml
  title: TrustFabric Business Capability Map
  type: CapabilityMap
  url: capabilities/trustfabric-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/trustfabric-ai/agentic-access/trustfabric-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trustfabric-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/trustfabric-ai/plans/trustfabric-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trustfabric-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/trustfabric-ai/rules/trustfabric-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/trustfabric-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/trustfabric-ai/json-ld/trustfabric-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trustfabric-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/trustfabric-ai/vocabulary/trustfabric-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trustfabric-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/trustfabric-ai/asyncapi/trustfabric-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/trustfabric-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/trustfabric-ai/data-model/trustfabric-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trustfabric-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/trustfabric-ai/changelog/trustfabric-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trustfabric-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/trustfabric-ai/conventions/trustfabric-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/trustfabric-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/trustfabric-ai/conventions/trustfabric-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trustfabric-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/trustfabric-ai/authentication/trustfabric-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trustfabric-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/trustfabric-ai/errors/trustfabric-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trustfabric-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trustfabric-ai/conformance/trustfabric-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trustfabric-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trustfabric-ai/llms/trustfabric-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trustfabric-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/trustfabric-ai/well-known/trustfabric-ai-paid-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trustfabric-ai-paid-security.txt
- group: auth
  href: https://artifacts.apis.io/trustfabric-ai/well-known/trustfabric-ai-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trustfabric-ai-api-security.txt
- group: agent
  href: https://artifacts.apis.io/trustfabric-ai/well-known/trustfabric-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trustfabric-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/trustfabric-ai/hosts/trustfabric-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trustfabric-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/trustfabric-ai/vendors/trustfabric-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trustfabric-ai-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://paid.trustfabric.ai/dashboard/webhooks
- group: start
  title: ''
  type: Login
  url: https://paid.trustfabric.ai/login
- group: start
  title: ''
  type: GettingStarted
  url: https://paid.trustfabric.ai/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://paid.trustfabric.ai/docs/api
- group: auth
  href: https://artifacts.apis.io/trustfabric-ai/security/trustfabric-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trustfabric-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trustfabric.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://paid.trustfabric.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://paid.trustfabric.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://paid.trustfabric.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://paid.trustfabric.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paid.trustfabric.ai/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://paid.trustfabric.ai/status
- group: operate
  title: ''
  type: Support
  url: https://paid.trustfabric.ai/contact
created: '2026-11-27'
description: TrustFabric provides a payment orchestration platform called PAID for the agentic economy. It enables developers to integrate card payments via Stripe, offering a cryptographically auditable ledger, webhooks, and a suite of APIs for checkout sessions, security, and compliance. The service emphasizes PCI DSS scope minimization, high uptime, and transparent transaction handling, targeting agents and platforms seeking seamless payment integration.
image: https://paid.trustfabric.ai/og.png
jsonld:
- class_count: 46
  name: Trustfabric Ai Context
  property_count: 173
  slug: trustfabric-ai-context
layout: provider
modified: '2026-11-27'
name: TrustFabric
nav: Providers
network: true
overview: 'TrustFabric publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 54 APIs, including Account Sessions API, Account Updater API, Accounts API, and 51 more. Tagged areas include Payments, Fintech, Platform, and Agentic Economy.


  The TrustFabric catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  TrustFabric''s developer surface includes changelog, authentication, getting-started guide, API reference, documentation, pricing, support, and 26 more developer resources.'
plans:
- name: TrustFabric Plans Pricing
  plan_count: 1
  slug: trustfabric-ai-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: TrustFabric API Rules
  rule_count: 56
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 9
  slug: trustfabric-ai-rules
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.22
      facet: regulatory
      mean: 19.5
      score: 27.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 54.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.36
  coverage:
    artifact_dirs: 24
    catalog_earned: 56.8
    catalog_earned_first_party: 8.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 69.1
    developer_ergonomics: 53.5
    discoverability: 75.0
    operational_transparency: 45.2
  previous_composite: 57.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 53
    mcp: derived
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
    score: 22.2
security:
- kind: authentication
  name: TrustFabric Authentication
  slug: trustfabric-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: TrustFabric Domain Security
  slug: trustfabric-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: trustfabric-ai
tags:
- Payments
- Fintech
- Platform
- Agentic Economy
website: https://trustfabric.ai/
---
