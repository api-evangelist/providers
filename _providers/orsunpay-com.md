---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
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
    markdown_negotiation: true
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
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 2
  name: Orsun Pay Agentic Access
  operation_count: 50
  slug: orsunpay-com-agentic-access
  summary_line: 50 operations · 28 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.orsunpay.com
  baseurl_source: declared
  description: The Cashier embedding policy API from Orsun Pay — 1 operation(s) for cashier embedding policy.
  name: Orsun Pay Cashier embedding policy API
  slug: orsunpay-com-cashier-embedding-policy-api
- baseURL: https://api.orsunpay.com
  baseurl_source: declared
  description: The Cashier player API from Orsun Pay — 16 operation(s) for cashier player.
  name: Orsun Pay Cashier player API
  slug: orsunpay-com-cashier-player-api
- baseURL: https://api.orsunpay.com
  baseurl_source: declared
  description: The Cashier sessions (merchant S2S) API from Orsun Pay — 4 operation(s) for cashier sessions (merchant s2s).
  name: Orsun Pay Cashier sessions (merchant S2S) API
  slug: orsunpay-com-cashier-sessions-merchant-s2s-api
- baseURL: https://api.orsunpay.com
  baseurl_source: declared
  description: Create, list and deactivate shareable merchant payment links
  name: Orsun Pay Payment links API
  slug: orsunpay-com-payment-links-api
- baseURL: https://api.orsunpay.com
  baseurl_source: declared
  description: Create merchant sales and payouts
  name: Orsun Pay Payments API
  slug: orsunpay-com-payments-api
- baseURL: https://api.orsunpay.com
  baseurl_source: declared
  description: Request refunds and read stored refund outcomes
  name: Orsun Pay Refunds API
  slug: orsunpay-com-refunds-api
- baseURL: https://api.orsunpay.com
  baseurl_source: declared
  description: Poll stored merchant transaction status
  name: Orsun Pay Transactions API
  slug: orsunpay-com-transactions-api
- baseURL: https://api.orsunpay.com
  baseurl_source: declared
  description: The Usage billing API from Orsun Pay — 13 operation(s) for usage billing.
  name: Orsun Pay Usage billing API
  slug: orsunpay-com-usage-billing-api
- baseURL: https://api.orsunpay.com
  baseurl_source: declared
  description: Signed merchant event deliveries
  name: Orsun Pay Webhooks API
  slug: orsunpay-com-webhooks-api
artifact_total: 42
asyncapis:
- description: ''
  name: Orsunpay Com Webhooks
  slug: orsunpay-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/orsunpay-com/capabilities/orsunpay-com-capability-edges.yml
  title: Orsun Pay Business Capability Map
  type: CapabilityMap
  url: capabilities/orsunpay-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/orsunpay-com/agentic-access/orsunpay-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/orsunpay-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/orsunpay-com/plans/orsunpay-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orsunpay-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/orsunpay-com/rules/orsunpay-com-rules.yml
  title: ''
  type: Spectral
  url: rules/orsunpay-com-rules.yml
- group: design
  href: https://artifacts.apis.io/orsunpay-com/json-ld/orsunpay-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/orsunpay-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/orsunpay-com/vocabulary/orsunpay-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/orsunpay-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/orsunpay-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/orsunpay-com/asyncapi/orsunpay-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/orsunpay-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/orsunpay-com/data-model/orsunpay-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/orsunpay-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/orsunpay-com/changelog/orsunpay-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/orsunpay-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/orsunpay-com/conventions/orsunpay-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/orsunpay-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/orsunpay-com/conventions/orsunpay-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/orsunpay-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/orsunpay-com/authentication/orsunpay-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orsunpay-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/orsunpay-com/lifecycle/orsunpay-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/orsunpay-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/orsunpay-com/errors/orsunpay-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/orsunpay-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/orsunpay-com/conformance/orsunpay-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/orsunpay-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/orsunpay-com/llms/orsunpay-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orsunpay-com-llms.txt
- group: other
  href: https://artifacts.apis.io/orsunpay-com/a2a/orsunpay-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/orsunpay-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/orsunpay-com/well-known/orsunpay-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/orsunpay-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/orsunpay-com/hosts/orsunpay-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orsunpay-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/orsunpay-com/vendors/orsunpay-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/orsunpay-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://orsunpay.com/products/webhooks/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://orsunpay.com/legal/terms/
- group: auth
  title: ''
  type: Security
  url: https://orsunpay.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orsunpay.com/legal/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://orsunpay.com/pricing/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.orsunpay.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://orsunpay.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.orsunpay.com/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.orsunpay.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/orsunpay-com/security/orsunpay-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orsunpay-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orsunpay.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.orsunpay.com
created: '2026-11-06'
description: OrsunPay provides a payment orchestration platform that lets businesses connect multiple payment providers, create hosted checkout pages, generate payment links, and manage payouts, refunds and reporting. The service includes tools for merchant cabinets, risk management, and developer APIs, and supports use cases such as e‑commerce, subscriptions, marketplaces, iGaming, crypto payments and donations.
image: https://orsunpay.com/og/en/home.png
json_schemas:
- name: CashierCreateSessionDto
  property_count: 6
  slug: orsunpay-com-cashier-create-session-dto
- name: CashierDepositDto
  property_count: 6
  slug: orsunpay-com-cashier-deposit-dto
- name: CashierGrantResponseDto
  property_count: 6
  slug: orsunpay-com-cashier-grant-response-dto
- name: CashierMintGrantDto
  property_count: 2
  slug: orsunpay-com-cashier-mint-grant-dto
- name: CashierQuoteResponseDto
  property_count: 8
  slug: orsunpay-com-cashier-quote-response-dto
- name: CashierRevokeSessionDto
  property_count: 1
  slug: orsunpay-com-cashier-revoke-session-dto
- name: CashierWalletReceiptDto
  property_count: 13
  slug: orsunpay-com-cashier-wallet-receipt-dto
- name: CreateRefundDto
  property_count: 3
  slug: orsunpay-com-create-refund-dto
- name: CryptoIssueDto
  property_count: 7
  slug: orsunpay-com-crypto-issue-dto
- name: CryptoQuoteDto
  property_count: 5
  slug: orsunpay-com-crypto-quote-dto
- name: PaymentLinkResponseDto
  property_count: 19
  slug: orsunpay-com-payment-link-response-dto
- name: PaymentResponseDto
  property_count: 7
  slug: orsunpay-com-payment-response-dto
- name: PayoutRequestDto
  property_count: 15
  slug: orsunpay-com-payout-request-dto
- name: RefundResponseDto
  property_count: 1
  slug: orsunpay-com-refund-response-dto
- name: RefundsResponseDto
  property_count: 2
  slug: orsunpay-com-refunds-response-dto
- name: SaleRequestDto
  property_count: 15
  slug: orsunpay-com-sale-request-dto
- name: TransactionStatusResponseDto
  property_count: 2
  slug: orsunpay-com-transaction-status-response-dto
- name: UsageSubscriptionDetailResponseDto
  property_count: 26
  slug: orsunpay-com-usage-subscription-detail-response-dto
- name: UsageSubscriptionResponseDto
  property_count: 24
  slug: orsunpay-com-usage-subscription-response-dto
- name: WithdrawalQuoteDto
  property_count: 4
  slug: orsunpay-com-withdrawal-quote-dto
- name: WithdrawalRequestDto
  property_count: 8
  slug: orsunpay-com-withdrawal-request-dto
jsonld:
- class_count: 49
  name: Orsunpay Com Context
  property_count: 136
  slug: orsunpay-com-context
layout: provider
modified: '2026-11-06'
name: Orsun Pay
nav: Providers
network: true
overview: 'Orsun Pay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Cashier embedding policy API, Cashier player API, Cashier sessions (merchant S2S) API, and 6 more. Tagged areas include Payments, Payment Orchestration, Checkout, Payment Links, and Merchant Cabinet.


  The Orsun Pay catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Orsun Pay''s developer surface includes changelog, authentication, pricing, engineering blog, getting-started guide, API reference, documentation, and 26 more developer resources.'
plans:
- name: Orsun Pay Plans Pricing
  plan_count: 2
  slug: orsunpay-com-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Orsun Pay API Rules
  rule_count: 57
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 7
  slug: orsunpay-com-rules
score:
  band: developing
  composite: 51.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.55
      facet: regulatory
      mean: 19.5
      score: 23.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.02
  coverage:
    artifact_dirs: 28
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 75.5
    developer_ergonomics: 43.6
    discoverability: 83.9
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 23.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Orsun Pay Authentication
  slug: orsunpay-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Orsun Pay Domain Security
  slug: orsunpay-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 5
skills:
- name: orsunpay-com-cashier-session-flow
  slug: orsunpay-com-cashier-session-flow
  url: https://artifacts.apis.io/orsunpay-com/skills/orsunpay-com-cashier-session-flow.md
- name: orsunpay-com-deposit-funds
  slug: orsunpay-com-deposit-funds
  url: https://artifacts.apis.io/orsunpay-com/skills/orsunpay-com-deposit-funds.md
- name: orsunpay-com-payment-link-lifecycle
  slug: orsunpay-com-payment-link-lifecycle
  url: https://artifacts.apis.io/orsunpay-com/skills/orsunpay-com-payment-link-lifecycle.md
- name: orsunpay-com-process-sale
  slug: orsunpay-com-process-sale
  url: https://artifacts.apis.io/orsunpay-com/skills/orsunpay-com-process-sale.md
- name: orsunpay-com-refunds-process
  slug: orsunpay-com-refunds-process
  url: https://artifacts.apis.io/orsunpay-com/skills/orsunpay-com-refunds-process.md
slug: orsunpay-com
tags:
- Payments
- Payment Orchestration
- Checkout
- Payment Links
- Merchant Cabinet
- iGaming
- Crypto Payments
- Donations
website: https://orsunpay.com
---
