---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: PayStand Agentic Access
  operation_count: 12
  slug: paystand-agentic-access
  summary_line: 12 operations · 7 acting
api_count: 2
apis:
- description: 'Paystand v3 REST API for B2B payments: create and manage payments, refunds, disputes, payers, customer banks, accounts, balances, scheduled payments, transfers and withdrawals, plus the Assurety block'
  name: Paystand Developer API
  slug: paystand-developer-api
- baseURL: https://api.paystand.com/v3
  baseurl_source: declared
  description: The Balances API from PayStand — 2 operation(s) for balances.
  name: PayStand Balances API
  phrasing_intents:
  - id: create-an-account
    intent: Create a balances account
    question: How do I set up a new account for balance tracking?
  - id: balance-summary
    intent: Get a summary of balances
    question: What are the current balances across my accounts?
  phrasing_ops: 2
  slug: paystand-balances-api
- baseURL: https://api.paystand.com/v3
  baseurl_source: declared
  description: The Banks API from PayStand — 1 operation(s) for banks.
  name: PayStand Banks API
  phrasing_intents:
  - id: create-bank
    intent: Add a bank account for payouts
    question: How do I add a bank account for a customer's payouts?
  phrasing_ops: 1
  slug: paystand-banks-api
- baseURL: https://api.paystand.com/v3
  baseurl_source: declared
  description: The Oauth API from PayStand — 1 operation(s) for oauth.
  name: PayStand OAuth API
  phrasing_intents:
  - id: create-an-access-token
    intent: Create an OAuth access token
    question: How do I exchange a grant for an access token?
  phrasing_ops: 1
  slug: paystand-oauth-api
- baseURL: https://api.paystand.com/v3
  baseurl_source: declared
  description: The Payers API from PayStand — 1 operation(s) for payers.
  name: PayStand Payers API
  phrasing_intents:
  - id: create-a-payer
    intent: Create a payer
    question: How do I add a new payer to my PayStand account?
  phrasing_ops: 1
  slug: paystand-payers-api
- baseURL: https://api.paystand.com/v3
  baseurl_source: declared
  description: The Payments API from PayStand — 2 operation(s) for payments.
  name: PayStand Payments API
  phrasing_intents:
  - id: get-all-payments
    intent: List all payments
    question: What payments have I created?
  - id: create-payment
    intent: Create a secure payment
    question: How do I pay a customer with a card or bank account?
  phrasing_ops: 2
  slug: paystand-payments-api
- baseURL: https://api.paystand.com/v3
  baseurl_source: declared
  description: The Refunds API from PayStand — 1 operation(s) for refunds.
  name: PayStand Refunds API
  phrasing_intents:
  - id: list-all-refunds
    intent: List all refunds
    question: Which refunds have I issued?
  phrasing_ops: 1
  slug: paystand-refunds-api
- baseURL: https://api.paystand.com/v3
  baseurl_source: declared
  description: The Transfers API from PayStand — 1 operation(s) for transfers.
  name: PayStand Transfers API
  phrasing_intents:
  - id: list-all-transfers
    intent: List all transfers
    question: Which transfers have I created?
  phrasing_ops: 1
  slug: paystand-transfers-api
- baseURL: https://api.paystand.com/v3
  baseurl_source: declared
  description: The Withdrawals API from PayStand — 3 operation(s) for withdrawals.
  name: PayStand Withdrawals API
  phrasing_intents:
  - id: create-withdrawal
    intent: Withdraw funds to a bank account
    question: How do I send money from my Paystand account to a bank?
  - id: list-all-withdrawals
    intent: List all withdrawals
    question: Which withdrawals have I created?
  - id: update-an-auto-withdrawal-settings
    intent: Schedule automatic withdrawals
    question: Can funds be withdrawn automatically on a schedule?
  phrasing_ops: 3
  slug: paystand-withdrawals-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/paystand/capabilities/paystand-capability-edges.yml
  title: PayStand Business Capability Map
  type: CapabilityMap
  url: capabilities/paystand-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/paystand/plans/paystand-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paystand-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/paystand/agentic-access/paystand-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paystand-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/paystand/rules/paystand-rules.yml
  title: ''
  type: Spectral
  url: rules/paystand-rules.yml
- group: operate
  href: https://artifacts.apis.io/paystand/lifecycle/paystand-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/paystand-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/paystand/hosts/paystand-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paystand-hosts.yml
- group: other
  href: https://artifacts.apis.io/paystand/vendors/paystand-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paystand-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.paystand.com/press
- group: company
  title: ''
  type: BlogRSS
  url: https://www.paystand.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/paystand/security/paystand-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paystand-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.paystand.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.paystand.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.paystand.com/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://developers.paystand.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.paystand.com/reference/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.paystand.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.paystand.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paystand
- group: commercial
  title: ''
  type: Pricing
  url: https://www.paystand.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.paystand.com/v2/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.paystand.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.cptn.co/privacy-policy/9e569c48-09ec-4470-9690-5f41a96372a6
- group: operate
  title: ''
  type: StatusPage
  url: https://status.paystand.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.paystand.com
- group: agent
  href: https://artifacts.apis.io/paystand/llms/paystand-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paystand-llms.txt
- group: agent
  href: https://artifacts.apis.io/paystand/well-known/paystand-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paystand-well-known.yml
- group: build
  href: https://artifacts.apis.io/paystand/packages/paystand-packages.yml
  title: ''
  type: Packages
  url: packages/paystand-packages.yml
- group: build
  href: https://artifacts.apis.io/paystand/packages/paystand-packages.yml
  title: ''
  type: SDKs
  url: packages/paystand-packages.yml
- group: design
  href: https://artifacts.apis.io/paystand/components/paystand-components.yml
  title: ''
  type: Components
  url: components/paystand-components.yml
- group: commercial
  href: https://artifacts.apis.io/paystand/terms/paystand-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/paystand-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/paystand/eligibility/paystand-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/paystand-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/paystand/data-license/paystand-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/paystand-data-license.yml
created: '2026-07-17'
description: Paystand is a blockchain-enabled B2B payments and receivables automation platform that lets businesses send, receive, and reconcile payments with zero-fee bank-to-bank (ACH/EFT) transfers, card acceptance, and a Bitcoin-anchored "Assurety" certified audit trail. The Paystand Developer API (v3) exposes payments, refunds, disputes, payers, customer banks, accounts and balances, scheduled payments, transfers, withdrawals (including auto-withdrawal settings), a Checkout / Billing Portal embed surface, an Events resource, and the Assurety blockchain notarization APIs (assurors, chains, contracts, records, schemas, wallets). It integrates with major ERPs and e-commerce platforms (Magento, WooCommerce, BigCommerce) and is used to automate accounts receivable and payable for mid-market and enterprise finance teams.
finops:
- has_sources: true
  method: derived
  name: PayStand Finops
  primary_unit: ''
  service_category: ''
  slug: paystand-finops
  template: true
image: https://www.paystand.com/hubfs/paystand-logo.png
layout: provider
modified: '2026-10-06'
name: PayStand
nav: Providers
network: true
overview: 'PayStand publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Balances API, Banks API, OAuth API, and 6 more. Tagged areas include Company, Payments, B2B Payments, Accounts Receivable, and Accounts Payable.


  The PayStand catalog on APIs.io includes 1 Spectral governance ruleset.


  PayStand''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 25 more developer resources.'
plans:
- name: PayStand Plans Pricing
  plan_count: 0
  slug: paystand-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: PayStand API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: paystand-rules
scopes:
- name: PayStand Scopes
  scope_count: 1
  slug: paystand-scopes
  summary_line: 1 scope · clientCredentials/authorizationCode
score:
  band: developing
  composite: 50.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 19.5
      score: 27.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.72
  coverage:
    artifact_dirs: 36
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 47.9
    contract_governance: 31.8
    contract_quality: 58.9
    developer_ergonomics: 60.5
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 50.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/paystand/paystand-2026-08-07T191655.png
security:
- kind: authentication
  name: PayStand Authentication
  slug: paystand-authentication
  summary_line: oauth2/apiKey/http · 4 schemes
- kind: domain-security
  name: PayStand Domain Security
  slug: paystand-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: paystand
tags:
- Company
- Payments
- B2B Payments
- Accounts Receivable
- Accounts Payable
- Fintech
- Blockchain
- ACH
- Billing
- Checkout
website: https://www.paystand.com
---
