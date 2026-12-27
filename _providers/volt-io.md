---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Volt Agentic Access
  operation_count: 21
  slug: volt-io-agentic-access
  summary_line: 21 operations · 10 acting
api_count: 1
apis:
- description: 'Volt''s Global Payments API initiates account-to-account (pay by bank) payments across open-banking and real-time schemes (UK Faster Payments, SEPA, Pix, PayTo and more), creating payments, retrieving '
  name: Volt Payments API
  slug: volt-payments-api
- description: The Mandates API manages recurring account-to-account payments, including variable recurring payments (VRP) and mandate lifecycle, letting merchants set up and collect repeat bank payments under a cus
  name: Volt Mandates API
  slug: volt-mandates-api
- description: The Verify (Account Identification) API confirms bank account ownership and details before payment, supporting confirmation-of-payee style checks to reduce misdirected payments and fraud.
  name: Volt Verify API
  slug: volt-verify-api
- description: The Reporting (Reporter) API exposes transaction, settlement and reconciliation data so merchants can retrieve reports on payments, payouts and account activity across the Volt platform.
  name: Volt Reporting API
  slug: volt-reporting-api
- description: The Authentication API issues OAuth2 access tokens for the Volt gateway. A POST to /oauth exchanges client_id, client_secret and username/password (resource-owner password grant) for a Bearer access_t
  name: Volt Authentication API
  slug: volt-authentication-api
- baseURL: https://gateway.volt.io
  baseurl_source: declared
  description: Verification services for ensuring beneficiary account ownership.
  name: Volt Account Holder Verification API
  phrasing_intents:
  - id: get-account-holder-verification-details
    intent: Get an account holder verification
    question: What documents and status does a specific account holder verification show?
  - id: approve-account-holder-verification
    intent: Approve an account holder verification
    question: How do I approve a customer's identity verification?
  - id: reject-account-holder-verification
    intent: Reject an account holder verification
    question: How do I reject a customer's identity verification?
  phrasing_ops: 3
  slug: volt-io-account-holder-verification-api
- baseURL: https://gateway.volt.io
  baseurl_source: declared
  description: Management of accounts.
  name: Volt Accounts API
  phrasing_intents:
  - id: get-accounts
    intent: List accounts
    question: Which accounts do I have in Volt?
  - id: get-account-details
    intent: Get an account's details
    question: What are the details of one of my accounts?
  - id: close-account
    intent: Close an account
    question: How do I close an account?
  - id: get-account-beneficiaries
    intent: List an account's beneficiaries
    question: Who are the beneficiaries on an account?
  phrasing_ops: 4
  slug: volt-io-accounts-api
- baseURL: https://gateway.volt.io
  baseurl_source: declared
  description: Issuance and management of account aliases for global reconciliation.
  name: Volt Aliases API
  phrasing_intents:
  - id: get-aliases
    intent: List an account's aliases
    question: Which aliases are assigned to an account?
  - id: order-aliases
    intent: Order aliases for an account
    question: How do I order new aliases for an account?
  - id: get-alias-order-status
    intent: Check an alias order's status
    question: Has my alias order been fulfilled?
  - id: get-alias-details
    intent: Get an alias's details
    question: What are the details of a specific alias?
  - id: change-alias-state
    intent: Activate or deactivate an alias
    question: How do I deactivate an alias?
  - id: close-alias
    intent: Close an alias permanently
    question: Can a closed alias ever be reopened?
  phrasing_ops: 6
  slug: volt-io-aliases-api
- baseURL: https://gateway.volt.io
  baseurl_source: declared
  description: Named account order operations.
  name: Volt Named Accounts API
  phrasing_intents:
  - id: create-named-account-order
    intent: Order a named account
    question: How do I open a named account for an onboarding entity?
  - id: get-named-account-order-status
    intent: Check a named account order
    question: Has my named account order been processed yet?
  phrasing_ops: 2
  slug: volt-io-named-accounts-api
- baseURL: https://gateway.volt.io
  baseurl_source: declared
  description: Operations related to sandbox operations.
  name: Volt Sandbox API
  slug: volt-io-sandbox-api
- baseURL: https://gateway.volt.io
  baseurl_source: declared
  description: Operations related to movement of funds, including payouts, settlements, and internal transactions.
  name: Volt Transactions API
  phrasing_intents:
  - id: get-transactions
    intent: List transactions across accounts
    question: Which transactions have been rejected on my account?
  - id: get-transaction-details
    intent: Get a transaction's details
    question: What are the full details of one transaction?
  - id: create-transaction
    intent: Create a transaction on an account
    question: How do I send a payout from an account?
  phrasing_ops: 3
  slug: volt-io-transactions-api
- baseURL: https://gateway.volt.io
  baseurl_source: declared
  description: Operations related to trusted accounts.
  name: Volt Trusted accounts API
  phrasing_intents:
  - id: list-trusted-accounts
    intent: List trusted accounts
    question: Which accounts are trusted in Volt?
  phrasing_ops: 1
  slug: volt-io-trusted-accounts-api
artifact_total: 46
asyncapis:
- description: ''
  name: Volt Io Webhooks
  slug: volt-io-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/volt-io/finops/volt-io-finops.yml
  title: ''
  type: FinOps
  url: finops/volt-io-finops.yml
- group: design
  href: https://artifacts.apis.io/volt-io/rules/volt-io-rules.yml
  title: ''
  type: Spectral
  url: rules/volt-io-rules.yml
- group: design
  href: https://artifacts.apis.io/volt-io/json-ld/volt-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/volt-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/volt-io/vocabulary/volt-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/volt-io-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/volt-io/hosts/volt-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/volt-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/volt-io/integrations/volt-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/volt-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/volt-io/vendors/volt-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/volt-io-vendors.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/volt/overview
- group: commercial
  href: https://artifacts.apis.io/volt-io/plans/volt-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/volt-io-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/volt-io/capabilities/volt-io-capability-edges.yml
  title: Volt Business Capability Map
  type: X-CapabilityMap
  url: capabilities/volt-io-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/volt-io/overlays/volt-io-accounts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/volt-io-accounts-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/volt-io/mcp/volt-io-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/volt-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/volt-io/security/volt-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/volt-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/volt-io/security/volt-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/volt-io-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/volt-io/agentic-access/volt-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/volt-io-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/volt-io/authentication/volt-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/volt-io-authentication.yml
- group: auth
  title: ''
  type: Security
  url: https://www.volt.io/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/volt-io/well-known/volt-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/volt-io-security.txt
- group: agent
  href: https://artifacts.apis.io/volt-io/well-known/volt-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/volt-io-well-known.yml
- group: agent
  href: https://artifacts.apis.io/volt-io/llms/volt-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/volt-io-llms.txt
- group: build
  href: https://artifacts.apis.io/volt-io/packages/volt-io-packages.yml
  title: ''
  type: Packages
  url: packages/volt-io-packages.yml
- group: build
  href: https://artifacts.apis.io/volt-io/packages/volt-io-packages.yml
  title: ''
  type: SDKs
  url: packages/volt-io-packages.yml
- group: design
  href: https://artifacts.apis.io/volt-io/conventions/volt-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/volt-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/volt-io/conventions/volt-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/volt-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/volt-io/errors/volt-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/volt-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/volt-io/conformance/volt-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/volt-io-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://volt.io/compliance/
- group: design
  href: https://artifacts.apis.io/volt-io/lifecycle/volt-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/volt-io-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.volt.io/implementation/payments/migration-guide
- group: start
  href: https://artifacts.apis.io/volt-io/sandbox/volt-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/volt-io-sandbox.yml
- group: design
  href: https://artifacts.apis.io/volt-io/components/volt-io-components.yml
  title: ''
  type: Components
  url: components/volt-io-components.yml
- group: design
  href: https://artifacts.apis.io/volt-io/asyncapi/volt-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/volt-io-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/volt-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/volt-io
- group: commercial
  title: ''
  type: Pricing
  url: https://volt.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://docs.volt.io/onboarding
- group: company
  title: ''
  type: Website
  url: https://volt.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://volt.io/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.volt.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.volt.io/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.volt.io/get-started
- group: operate
  title: ''
  type: StatusPage
  url: https://status.volt.io/
- group: company
  title: ''
  type: Blog
  url: https://volt.io/content-hub/
- group: company
  title: ''
  type: Newsroom
  url: https://volt.io/newsroom/
- group: start
  title: ''
  type: Login
  url: https://fuzebox.volt.io/
- group: operate
  title: ''
  type: Support
  url: https://volt.io/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://volt.io/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://volt.io/legal/privacy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/voltio
- group: other
  href: https://artifacts.apis.io/volt-io/privacy/volt-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/volt-io-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/volt-io/deprecation/volt-io-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/volt-io-deprecation-policy.yml
created: '2026-07-24'
description: 'Volt is a London-headquartered real-time payments company that operates a global account-to-account (A2A) "pay by bank" network built on open banking rails. Founded in 2019, Volt connects merchants to bank-initiated payments across the UK (Faster Payments / Open Banking under PSD2), Europe (SEPA), Brazil (Pix), Australia (PayTo), and other real-time schemes through a single API, so shoppers pay directly from their bank account without cards. Its platform spans payment initiation, refunds, payouts, recurring payments (mandates / variable recurring payments), Volt Accounts and virtual IBANs for settlement and collections, account verification (confirmation of payee), and reconciliation reporting. Volt sells to merchants and PSPs across ecommerce, travel, gaming, iGaming and financial services, and is FCA-authorised in its home market of the United Kingdom. Volt ships a genuine, API-native developer surface: a public developer portal and OpenAPI-backed API reference at docs.volt.io,
  a single production gateway host (gateway.volt.io) with a sandbox, OAuth2 authentication, and webhooks for asynchronous payment events. The docs.volt.io API reference renders schemas server-side, but Volt publishes a real OpenAPI 3.0.1 definition for its Accounts API (virtual IBANs, named accounts, settlement) in the github.com/volt-io/volt-io-accounts repository, and ships first-party mobile checkout SDKs (iOS/Android) plus e-commerce plugins in the same GitHub organization.'
finops:
- has_sources: true
  method: derived
  name: Volt Finops
  primary_unit: ''
  service_category: ''
  slug: volt-io-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: AccountBeneficiaryMinimalDetails
  property_count: 2
  slug: volt-io-account-beneficiary-minimal-details
- name: AccountCloseRequest
  property_count: 1
  slug: volt-io-account-close-request
- name: AccountDetails
  property_count: 12
  slug: volt-io-account-details
- name: AccountHolderVerificationDetails
  property_count: 8
  slug: volt-io-account-holder-verification-details
- name: AccountMinimalDetails
  property_count: 11
  slug: volt-io-account-minimal-details
- name: AliasCloseRequest
  property_count: 1
  slug: volt-io-alias-close-request
- name: AliasDetails
  property_count: 9
  slug: volt-io-alias-details
- name: AliasMinimalDetails
  property_count: 8
  slug: volt-io-alias-minimal-details
- name: AliasOrderDetails
  property_count: 8
  slug: volt-io-alias-order-details
- name: AliasesOrderRequest
  property_count: 3
  slug: volt-io-aliases-order-request
- name: ChangeAliasStateRequest
  property_count: 1
  slug: volt-io-change-alias-state-request
- name: InternalTransactionRequest
  property_count: 7
  slug: volt-io-internal-transaction-request
- name: NamedAccountOrderDetails
  property_count: 7
  slug: volt-io-named-account-order-details
- name: NamedAccountOrderRequest
  property_count: 3
  slug: volt-io-named-account-order-request
- name: PayoutTransactionRequest
  property_count: 7
  slug: volt-io-payout-transaction-request
- name: RefundTransactionRequest
  property_count: 7
  slug: volt-io-refund-transaction-request
- name: SettlementTransactionRequest
  property_count: 7
  slug: volt-io-settlement-transaction-request
- name: SimulatedIncomingTransaction
  property_count: 5
  slug: volt-io-simulated-incoming-transaction
- name: TransactionDetails
  property_count: 21
  slug: volt-io-transaction-details
- name: TransactionMinimalDetails
  property_count: 20
  slug: volt-io-transaction-minimal-details
- name: TrustedAccountMinimalDetails
  property_count: 8
  slug: volt-io-trusted-account-minimal-details
jsonld:
- class_count: 64
  name: Volt Io Context
  property_count: 81
  slug: volt-io-context
layout: provider
modified: '2026-07-24'
name: Volt
nav: Providers
network: true
overview: 'Volt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Account Holder Verification API, Accounts API, Aliases API, and 9 more. Tagged areas include Payments, United Kingdom, Open Banking, Account-to-Account, and Real-Time Payments.


  The Volt catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Volt''s developer surface includes authentication, sandbox, pricing, signup flow, documentation, API reference, getting-started guide, and 44 more developer resources.'
plans:
- name: Volt Plans Pricing
  plan_count: 0
  slug: volt-io-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Volt API Rules
  rule_count: 66
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 7
  slug: volt-io-rules
score:
  band: developing
  composite: 49.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.33
      facet: regulatory
      mean: 20.4
      score: 18.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.02
  coverage:
    artifact_dirs: 42
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.7
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 71.8
    developer_ergonomics: 64.0
    discoverability: 75.0
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 44.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 87.5
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 18.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/volt-io/volt-io-2026-08-17T082816.png
security:
- kind: authentication
  name: Volt Authentication
  slug: volt-io-authentication
  summary_line: http/oauth2 · 1 scheme
- kind: domain-security
  name: Volt Domain Security
  slug: volt-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Volt Vulnerability Disclosure
  slug: volt-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: create-a-payout-from-a-volt-account
  slug: volt-io-create-payout
  url: https://artifacts.apis.io/volt-io/skills/volt-io-create-payout.md
- name: list-accounts
  slug: volt-io-list-accounts
  url: https://artifacts.apis.io/volt-io/skills/volt-io-list-accounts.md
- name: order-and-activate-volt-account-aliases
  slug: volt-io-order-account-aliases
  url: https://artifacts.apis.io/volt-io/skills/volt-io-order-account-aliases.md
- name: verify-a-beneficiary-account-before-payout
  slug: volt-io-verify-beneficiary
  url: https://artifacts.apis.io/volt-io/skills/volt-io-verify-beneficiary.md
slug: volt-io
tags:
- Payments
- United Kingdom
- Open Banking
- Account-to-Account
- Real-Time Payments
- Payment Initiation
- Payouts
- Recurring Payments
- Cross-Border
- Pay by Bank
website: https://volt.io/
---
