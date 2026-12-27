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
  band: agent-ready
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
    idempotency: documented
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
    pagination_ratio: partial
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
  score: 38.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: BCB Group Agentic Access
  operation_count: 24
  slug: bcb-group-agentic-access
  summary_line: 24 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.bcb.group
  baseurl_source: declared
  description: The Accounts API from BCB Group — 4 operation(s) for accounts.
  name: BCB Group Accounts API
  phrasing_intents:
  - id: Accounts_BalanceV4
    intent: Get an account's balance
    question: What is the current balance of a BCB Group account?
  - id: Accounts_ListAccountsV3
    intent: List accounts
    question: Which accounts exist in my BCB Group account?
  - id: Accounts_TransactionDetailV3
    intent: Get a transaction's details
    question: What are the details of a specific transaction in an account?
  - id: Accounts_TransactionsV3
    intent: List an account's transactions
    question: What transactions have happened on an account?
  phrasing_ops: 4
  slug: bcb-group-accounts-api
- baseURL: https://api.bcb.group
  baseurl_source: declared
  description: The Authentication API from BCB Group — 1 operation(s) for authentication.
  name: BCB Group Authentication API
  phrasing_intents:
  - id: Auth_GetTokenV1
    intent: Get a bearer token for the API
    question: How do I get a bearer token to call the BCB Group Payments API?
  phrasing_ops: 1
  slug: bcb-group-authentication-api
- baseURL: https://api.bcb.group
  baseurl_source: declared
  description: The Beneficiaries API from BCB Group — 2 operation(s) for beneficiaries.
  name: BCB Group Beneficiaries API
  phrasing_intents:
  - id: Beneficiaries_CreateBeneficiaryV4
    intent: Add a beneficiary bank account
    question: How do I add a beneficiary bank account to my account?
  - id: Beneficiaries_ListBeneficiariesV3
    intent: List my beneficiaries
    question: Which beneficiaries are set up on my account?
  phrasing_ops: 2
  slug: bcb-group-beneficiaries-api
- baseURL: https://api.bcb.group
  baseurl_source: declared
  description: The BLINC API from BCB Group — 2 operation(s) for blinc.
  name: BCB Group BLINC API
  phrasing_intents:
  - id: Accounts_BlincBeneficiariesV3
    intent: List BLINC members I'm connected to
    question: Which BLINC members am I connected to?
  - id: Accounts_BlincAccountV3
    intent: Get a BLINC member's account details
    question: What are the details of a BLINC member's account?
  phrasing_ops: 2
  slug: bcb-group-blinc-api
- baseURL: https://api.bcb.group
  baseurl_source: declared
  description: The Notifications API from BCB Group — 1 operation(s) for notifications.
  name: BCB Group Notifications API
  phrasing_intents:
  - id: Notifications_PaymentsStatusWebhook
    intent: Register a webhook for payment status
    question: How do I get notified when a payment's status changes?
  phrasing_ops: 1
  slug: bcb-group-notifications-api
- baseURL: https://api.bcb.group
  baseurl_source: declared
  description: The Payments API from BCB Group — 7 operation(s) for payments.
  name: BCB Group Payments API
  phrasing_intents:
  - id: Payments_VerificationOfPayeeApproveV1
    intent: Approve a payment with a name mismatch
    question: How do I approve a payment where the beneficiary name doesn't match the account name?
  - id: Payments_VerificationOfPayeeCancelV1
    intent: Cancel a payment with a name mismatch
    question: How do I cancel a payment that failed beneficiary name verification?
  - id: Payments_AuthorisePaymentV5
    intent: Make a payment
    question: How do I send a payment from my account to a beneficiary?
  - id: Payments_PaymentByIdV1
    intent: Get a payment by transaction ID
    question: What are the details of a payment with a given transaction ID?
  - id: Payments_getPaymentByNonceV1
    intent: Look up a payment by its nonce
    question: How can I check the status of a payment from its nonce?
  - id: Payments_ListPaymentsForAccountV1
    intent: List payments for an account
    question: Which payments have been made from my account?
  - id: Payments_ReverseDepositV1
    intent: Reverse a deposit
    question: How do I reverse a deposit that was made by mistake?
  phrasing_ops: 7
  slug: bcb-group-payments-api
- baseURL: https://api.bcb.group
  baseurl_source: declared
  description: The Tools API from BCB Group — 1 operation(s) for tools.
  name: BCB Group Tools API
  phrasing_intents:
  - id: Tools_BankLookup
    intent: Get a bank's BIC from an IBAN
    question: How do I find the BIC of the bank that holds a given IBAN?
  phrasing_ops: 1
  slug: bcb-group-tools-api
- baseURL: https://api.bcb.group
  baseurl_source: declared
  description: The Virtual Accounts API from BCB Group — 6 operation(s) for virtual accounts.
  name: BCB Group Virtual Accounts API
  phrasing_intents:
  - id: VirtualAccounts_ListAccountsV1
    intent: List virtual accounts on a segregated account
    question: Which virtual accounts are set up under my segregated account?
  - id: VirtualAccounts_AuthorisePaymentV1
    intent: Pay out from a virtual account
    question: How do I send a payment from a virtual account?
  - id: VirtualAccounts_CloseVirtualAccountV1
    intent: Close a virtual account
    question: How do I close a virtual account?
  - id: VirtualAccounts_CreateVirtualAccountV2
    intent: Create virtual accounts for owners
    question: How do I create virtual accounts for a batch of owners?
  - id: VirtualAccounts_UpdateOwnerAddressV1
    intent: Update a virtual account owner's address
    question: How do I update the owner's address on a virtual account?
  - id: VirtualAccounts_UpdateOwnerBankDetailsV1
    intent: Update a virtual account owner's bank details
    question: How do I add the owner's bank account details to a virtual account?
  phrasing_ops: 6
  slug: bcb-group-virtual-accounts-api
artifact_total: 25
asyncapis:
- description: ''
  name: Bcb Group Webhooks
  slug: bcb-group-webhooks
collections:
- collection_type: open
  name: BCB Group Payments Accounts API
  slug: open-bcb-group-accounts-api
- collection_type: open
  name: BCB Group Payments Accounts Authentication API
  slug: open-bcb-group-authentication-api
- collection_type: open
  name: BCB Group Payments Accounts Beneficiaries API
  slug: open-bcb-group-beneficiaries-api
- collection_type: open
  name: BCB Group Payments Accounts BLINC API
  slug: open-bcb-group-blinc-api
- collection_type: open
  name: BCB Group Payments Accounts Notifications API
  slug: open-bcb-group-notifications-api
- collection_type: open
  name: BCB Group Accounts Payments API
  slug: open-bcb-group-payments-api
- collection_type: open
  name: BCB Group Payments Accounts Tools API
  slug: open-bcb-group-tools-api
- collection_type: open
  name: BCB Group Payments Accounts Virtual Accounts API
  slug: open-bcb-group-virtual-accounts-api
common:
- group: other
  href: https://artifacts.apis.io/bcb-group/capabilities/bcb-group-capability-edges.yml
  title: BCB Group Business Capability Map
  type: CapabilityMap
  url: capabilities/bcb-group-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/bcb-group/overlays/bcb-group-payments-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bcb-group-payments-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/bcb-group/terms/bcb-group-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bcb-group-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bcb-group/privacy/bcb-group-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bcb-group-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bcb-group/eligibility/bcb-group-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bcb-group-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bcb-group/ai-preferences/bcb-group-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bcb-group-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bcb-group/data-license/bcb-group-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bcb-group-data-license.yml
- group: company
  title: ''
  type: Website
  url: https://bcbgroup.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.bcb.group/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bcb.group/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.bcb.group/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bcb.group/docs/introduction
- group: operate
  title: ''
  type: Support
  url: https://www.bcbgroup.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.bcbgroup.com/insights/
- group: start
  title: ''
  type: Login
  url: https://console.bcb.group/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bcbgroup.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bcbgroup.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.bcbgroup.com/about/our-licences-and-regulations/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.bcb.group/docs/changle-log
- group: agent
  href: https://artifacts.apis.io/bcb-group/llms/bcb-group-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bcb-group-llms.txt
- group: auth
  href: https://artifacts.apis.io/bcb-group/authentication/bcb-group-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bcb-group-authentication.yml
- group: design
  href: https://artifacts.apis.io/bcb-group/conventions/bcb-group-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bcb-group-conventions.yml
- group: design
  href: https://artifacts.apis.io/bcb-group/conventions/bcb-group-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bcb-group-conventions.yml
- group: design
  href: https://artifacts.apis.io/bcb-group/errors/bcb-group-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bcb-group-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bcb-group/lifecycle/bcb-group-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bcb-group-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bcb-group/asyncapi/bcb-group-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bcb-group-webhooks.yml
- group: design
  href: https://artifacts.apis.io/bcb-group/conformance/bcb-group-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bcb-group-conformance.yml
- group: design
  href: https://artifacts.apis.io/bcb-group/data-model/bcb-group-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bcb-group-data-model.yml
- group: start
  href: https://artifacts.apis.io/bcb-group/sandbox/bcb-group-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/bcb-group-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/bcb-group/mcp/bcb-group-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/bcb-group-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bcb-group/agentic-access/bcb-group-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bcb-group-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/bcb-group/well-known/bcb-group-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bcb-group-well-known.yml
- group: auth
  href: https://artifacts.apis.io/bcb-group/well-known/bcb-group-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bcb-group-security.txt
- group: auth
  title: ''
  type: Security
  url: https://bcbgroup.io/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/bcb-group/security/bcb-group-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bcb-group-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bcb-group/security/bcb-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bcb-group-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bcb-group/skills/bcb-group-authenticate-and-check-balances.md
  title: Authenticate and check BCB account balances
  type: AgentSkill
  url: skills/bcb-group-authenticate-and-check-balances.md
- group: agent
  href: https://artifacts.apis.io/bcb-group/skills/bcb-group-authorise-a-payment.md
  title: Authorise a BCB payment with idempotency
  type: AgentSkill
  url: skills/bcb-group-authorise-a-payment.md
- group: agent
  href: https://artifacts.apis.io/bcb-group/skills/bcb-group-manage-virtual-accounts.md
  title: Manage BCB virtual accounts
  type: AgentSkill
  url: skills/bcb-group-manage-virtual-accounts.md
created: '2026-07-17'
description: BCB Group is a regulated, multi-jurisdictional payments infrastructure provider connecting traditional finance with digital assets for financial institutions across global fiat and crypto markets. Its products include multi-currency payment accounts, virtual IBANs, crypto and e-money accounts, trading, stablecoin earn, and the BLINC instant, fee-free 24/7 settlement network linking 100+ ecosystem members. BCB serves 250+ clients (including Bitstamp, Circle, Ripple, Fireblocks and Copper) and exposes a Bearer-token Payments API (OAuth 2.0 client credentials) covering accounts, balances, transactions, beneficiaries, payments, virtual accounts and webhooks. Surfaced as a portfolio company of Pantera Capital and enriched from its public developer documentation.
image: https://www.bcbgroup.com/wp-content/uploads/2026/03/bcb-icons.png
layout: provider
modified: '2026-07-18'
name: BCB Group
nav: Providers
network: true
overview: 'BCB Group publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Accounts API, Authentication API, Beneficiaries API, and 5 more. Tagged areas include Company, Cryptocurrency, Payments, Banking, and Digital Assets.


  The BCB Group catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  BCB Group''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, changelog, authentication, and 32 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: BCB Group API Rules
  rule_count: 51
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 14
  slug: bcb-group-rules
score:
  band: developing
  composite: 50.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.55
      facet: regulatory
      mean: 20.4
      score: 30.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.23
  coverage:
    artifact_dirs: 34
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 55.2
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 50.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 30.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bcb-group/bcb-group-2026-07-25T202502.png
security:
- kind: authentication
  name: BCB Group Authentication
  slug: bcb-group-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: BCB Group Domain Security
  slug: bcb-group-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: BCB Group Vulnerability Disclosure
  slug: bcb-group-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: Authenticate and check BCB account balances
  slug: bcb-group-authenticate-and-check-balances
  url: https://artifacts.apis.io/bcb-group/skills/bcb-group-authenticate-and-check-balances.md
- name: Authorise a BCB payment with idempotency
  slug: bcb-group-authorise-a-payment
  url: https://artifacts.apis.io/bcb-group/skills/bcb-group-authorise-a-payment.md
- name: Manage BCB virtual accounts
  slug: bcb-group-manage-virtual-accounts
  url: https://artifacts.apis.io/bcb-group/skills/bcb-group-manage-virtual-accounts.md
slug: bcb-group
tags:
- Company
- Cryptocurrency
- Payments
- Banking
- Digital Assets
- Stablecoins
- Financial Services
- Fintech
website: https://bcbgroup.io/
---
