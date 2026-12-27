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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Open (open.money) Agentic Access
  operation_count: 36
  slug: open-financial-agentic-access
  summary_line: 36 operations · 18 acting
api_count: 12
apis:
- description: Programmatic creation and management of virtual accounts used as transfer wallets, collection wallets, and collection tools on top of partner-bank infrastructure. Virtual accounts give platforms a uni
  name: Open Zwitch Virtual Accounts API
  slug: virtual-accounts
- description: 'Initiate single or bulk fund transfers from a virtual account to bank beneficiaries over NEFT, IMPS, or RTGS, and inspect transfer status, UTR, and settlement details. Powers vendor payouts, refunds, '
  name: Open Zwitch Transfers API
  slug: transfers
- description: 'Manage the set of bank-account beneficiaries that can be paid from a virtual account. Supports creating beneficiaries, listing, retrieving, updating, and deleting, with optional penny-drop validation '
  name: Open Zwitch Beneficiaries API
  slug: beneficiaries
- description: UPI collect requests, UPI Intent strings, and dynamic UPI QR codes for accepting customer-initiated payments on India's Unified Payments Interface rails. Includes mandate flows and webhook callbacks f
  name: Open Zwitch UPI API
  slug: upi
- description: Layer is Zwitch's hosted payment gateway. A few lines of layer.js render a fully PCI-compliant checkout pop-up that accepts net banking, UPI, credit/debit cards, and wallets. Server-side APIs create p
  name: Open Layer Payment Gateway API
  slug: layer
- description: Identity and account-validation suite used during merchant onboarding, KYB, and pre-payout checks. Endpoints cover PAN verification, name matching, bank-account validation (standard and pennyless), an
  name: Open Zwitch Verification API
  slug: verification
- description: Configure split-settlement rules so that incoming payments are automatically apportioned across multiple beneficiary accounts at settlement time. Used by marketplaces, aggregators, and platforms handl
  name: Open Zwitch Split Settlements API
  slug: settlements
- description: Real-time event delivery for payment, transfer, refund, settlement, virtual-account, and verification lifecycle events, with HMAC signature verification and configurable retry policies.
  name: Open Zwitch Webhooks
  slug: webhooks
- description: 'No-code hosted payment pages and payment links that small businesses can share over email, SMS, or WhatsApp to collect one-time or recurring payments without writing integration code. Server APIs let '
  name: Open Zwitch Payment Pages API
  slug: payment-pages
- description: Open's flagship SMB neobanking application. Connects one or more partner-bank current accounts (ICICI, SBI, Axis Bank, Yes Bank, and others) and layers on bill and invoice management, vendor payments,
  name: Open Connected Banking Platform
  slug: connected-banking
- baseURL: https://api.zwitch.io/v1
  baseurl_source: declared
  description: The Accounts API from Open (open.money) — 8 operation(s) for accounts.
  name: Open (open.money) Accounts API
  phrasing_intents:
  - id: accounts-get-all
    intent: List all my accounts
    question: Which accounts have I created?
  - id: accounts-virtual-transfer-wallet-create
    intent: Create a virtual account as a wallet
    question: How do I create a virtual account to hold funds for transfers?
  - id: beneficiaries-get-by-id
    intent: Get a beneficiary's details
    question: What are the details of a beneficiary I added?
  - id: beneficiaries-update
    intent: Update a beneficiary
    question: How do I correct a beneficiary's email or phone number?
  - id: beneficiaries-delete
    intent: Delete a beneficiary
    question: How do I remove a beneficiary from my account?
  - id: accounts-get-by-id
    intent: Get an account's details
    question: What are the details of a specific account?
  - id: accounts-get-balance
    intent: Get an account's balance
    question: How much money is in an account?
  - id: beneficiaries-bank-account-create
    intent: Add a bank account beneficiary
    question: How do I add a bank account as a beneficiary?
  phrasing_ops: 12
  slug: open-financial-accounts-api
- baseURL: https://api.zwitch.io/v1
  baseurl_source: declared
  description: The Constants API from Open (open.money) — 4 operation(s) for constants.
  name: Open (open.money) Constants API
  phrasing_intents:
  - id: constants-business-categories
    intent: List business categories
    question: What business categories can I use for a ZWITCH account?
  - id: constants-business-types
    intent: List business types
    question: Which business types does ZWITCH accept?
  - id: constants-ifsc
    intent: Look up bank IFSC codes
    question: What IFSC code does a bank branch need for ZWITCH?
  - id: constants-state-codes
    intent: List Indian state codes
    question: Which state codes can I use for Indian addresses?
  phrasing_ops: 4
  slug: open-financial-constants-api
- baseURL: https://api.zwitch.io/v1
  baseurl_source: declared
  description: The Events API from Open (open.money) — 1 operation(s) for events.
  name: Open (open.money) Events API
  phrasing_intents:
  - id: webhooks-get-all-events
    intent: List webhook events
    question: Which of my webhook events failed to deliver?
  phrasing_ops: 1
  slug: open-financial-events-api
- baseURL: https://api.zwitch.io/v1
  baseurl_source: declared
  description: The Icp API from Open (open.money) — 1 operation(s) for icp.
  name: Open (open.money) Icp API
  phrasing_intents:
  - id: upi-qr-intent-string
    intent: Generate a UPI intent link or QR string
    question: How do I generate a UPI intent link for a customer's payment?
  phrasing_ops: 1
  slug: open-financial-icp-api
- baseURL: https://api.zwitch.io/v1
  baseurl_source: declared
  description: The Kycs API from Open (open.money) — 4 operation(s) for kycs.
  name: Open (open.money) Kycs API
  phrasing_intents:
  - id: verifications-name-create
    intent: Compare an Aadhaar name against a PAN name
    question: Can I check whether the name on a person's Aadhaar matches their PAN?
  - id: verifications-pan-create
    intent: Verify an individual's PAN details
    question: How do I verify a person's PAN details?
  - id: bank-account-verification-copy-1
    intent: Verify a bank account without a penny test
    question: Can I verify a bank account without sending a penny?
  - id: verifications-vpa-create
    intent: Verify a UPI ID handle
    question: How do I check that a UPI ID belongs to the right person?
  phrasing_ops: 4
  slug: open-financial-kycs-api
- baseURL: https://api.zwitch.io/v1
  baseurl_source: declared
  description: The Pg API from Open (open.money) — 2 operation(s) for pg.
  name: Open (open.money) Pg API
  phrasing_intents:
  - id: create-payment-token
    intent: Create a payment token for a customer
    question: How do I generate a token to collect a customer's card details?
  - id: status-check-api-with-payment_token
    intent: Check the status of a payment by token
    question: Has the payment been completed for a given token?
  phrasing_ops: 2
  slug: open-financial-pg-api
- baseURL: https://api.zwitch.io/v1
  baseurl_source: declared
  description: The Pg Settlements API from Open (open.money) — 2 operation(s) for pg settlements.
  name: Open (open.money) Pg Settlements API
  phrasing_intents:
  - id: update-sub-account
    intent: Update a sub-account's payout details
    question: How do I change the bank account a sub-account gets paid into?
  - id: get-all-sub-accounts
    intent: List sub-accounts
    question: Which sub-accounts have I onboarded for payouts?
  - id: sub-account-onboarding-api
    intent: Onboard a sub-account
    question: How do I onboard a new sub-merchant for payouts?
  - id: get-sub-account-by-id
    intent: Get a sub-account
    question: What bank details are on file for one sub-account?
  phrasing_ops: 4
  slug: open-financial-pg-settlements-api
- baseURL: https://api.zwitch.io/v1
  baseurl_source: declared
  description: The Refund API from Open (open.money) — 2 operation(s) for refund.
  name: Open (open.money) Refund API
  phrasing_intents:
  - id: batch-refund-api
    intent: Refund several payments in one batch
    question: How do I refund a whole batch of payments at once?
  - id: requery-batch-refund
    intent: Look up refunds in a batch
    question: What happened to each refund in a batch I submitted?
  phrasing_ops: 2
  slug: open-financial-refund-api
- baseURL: https://api.zwitch.io/v1
  baseurl_source: declared
  description: The Transfers API from Open (open.money) — 4 operation(s) for transfers.
  name: Open (open.money) Transfers API
  phrasing_intents:
  - id: transfers-virtual-accounts-create-to-account-beneficiary
    intent: Transfer money from a virtual account to an account number
    question: How do I send money from my virtual account to a beneficiary's bank account?
  - id: transfers-bulk-get-all
    intent: Get all transfers in a bulk request
    question: How do I see every individual transfer that was part of one bulk request?
  - id: transfers-bulk-by-id
    intent: Get a bulk transfer request
    question: What are the details of a bulk transfer I created earlier?
  - id: transfers-get-by-id
    intent: Get one transfer
    question: How do I check the status of a single transfer?
  - id: transfers-bulk-create
    intent: Create a bulk transfer
    question: How do I send many transfers in one request?
  phrasing_ops: 5
  slug: open-financial-transfers-api
- baseURL: https://api.zwitch.io/v1
  baseurl_source: declared
  description: The Verifications API from Open (open.money) — 1 operation(s) for verifications.
  name: Open (open.money) Verifications API
  phrasing_intents:
  - id: verifications-bank-account-create
    intent: Verify a bank account
    question: How do I confirm a customer owns a bank account?
  phrasing_ops: 1
  slug: open-financial-verifications-api
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/open-financial/capabilities/open-financial-capability-edges.yml
  title: Open (open.money) Business Capability Map
  type: CapabilityMap
  url: capabilities/open-financial-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/open-financial/plans/open-financial-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/open-financial-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/open-financial/agentic-access/open-financial-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/open-financial-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/open-financial/rules/open-financial-rules.yml
  title: ''
  type: Spectral
  url: rules/open-financial-rules.yml
- group: design
  href: https://artifacts.apis.io/open-financial/errors/open-financial-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/open-financial-problem-types.yml
- group: design
  href: https://artifacts.apis.io/open-financial/conformance/open-financial-conformance.yml
  title: ''
  type: Conformance
  url: conformance/open-financial-conformance.yml
- group: agent
  href: https://artifacts.apis.io/open-financial/llms/open-financial-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/open-financial-llms.txt
- group: agent
  href: https://artifacts.apis.io/open-financial/well-known/open-financial-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/open-financial-well-known.yml
- group: other
  href: https://artifacts.apis.io/open-financial/hosts/open-financial-hosts.yml
  title: ''
  type: Hosts
  url: hosts/open-financial-hosts.yml
- group: other
  href: https://artifacts.apis.io/open-financial/vendors/open-financial-vendors.yml
  title: ''
  type: Vendors
  url: vendors/open-financial-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.open.money/support/home
- group: company
  title: ''
  type: Newsroom
  url: https://open.money/company/press
- group: start
  title: ''
  type: Login
  url: https://app.open.money/login
- group: other
  title: ''
  type: Leadership
  url: https://open.money/company/leadership
- group: auth
  href: https://artifacts.apis.io/open-financial/authentication/open-financial-authentication.yml
  title: ''
  type: Authentication
  url: authentication/open-financial-authentication.yml
- group: auth
  href: https://artifacts.apis.io/open-financial/security/open-financial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/open-financial-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://open.money/
- group: company
  title: ''
  type: Website
  url: https://www.zwitch.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.zwitch.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bankopen.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.zwitch.io/reference/introduction
- group: auth
  title: ''
  type: Authentication
  url: https://developers.zwitch.io/reference/authorization
- group: start
  title: ''
  type: Console
  url: https://app.zwitch.io/
- group: start
  title: ''
  type: Signup
  url: https://app.zwitch.io/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/bankopen
- group: company
  title: ''
  type: Blog
  url: https://open.money/blog
- group: company
  title: ''
  type: Blog
  url: https://www.zwitch.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://open.money/pricing
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zwitch.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://open.money/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://open.money/privacy
- group: other
  href: https://artifacts.apis.io/open-financial/privacy/open-financial-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/open-financial-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bankopen/finance-skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://open.money/.well-known/agent-skills/index.json
created: '2026-05-24'
description: Open is one of India's leading SMB neobanks, pioneering "connected banking" - a unified business finance platform that layers payments, automated reconciliation, accounting, payroll, expense management, vendor payouts, and GST-compliant invoicing on top of partner-bank current accounts (ICICI, SBI, Axis Bank, Yes Bank and 20+ others). Beyond its SMB application, Open also ships an embedded-finance / Banking-as-a-Service stack branded as Zwitch (zwitch.io), which exposes the same connected-banking primitives - virtual accounts, payouts via NEFT/IMPS/RTGS, UPI collect and intent flows, the Layer hosted payment gateway, beneficiary management, PAN/bank/VPA verification, webhooks, and split settlements - as REST APIs for fintechs and platforms that want to embed account-to-account payments and Indian payment rails into their own products. Open's broader portfolio also includes BankingStack (white-label connected banking for partner banks), the Open Capital lending product, and a
  suite of e-commerce plugins (WooCommerce, Magento, OpenCart, PrestaShop, CS-Cart, WHMCS) plus PHP, Java, Node.js, iOS, and Android SDKs for the Layer payment gateway.
finops:
- has_sources: true
  method: derived
  name: Open (open.money) Finops
  primary_unit: connected bank account
  service_category: ''
  slug: open-financial-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/open-financial.png
layout: provider
modified: '2026-05-24'
name: Open (open.money)
nav: Providers
network: true
overview: 'Open (open.money) publishes 12 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Accounts API, Constants API, Events API, and 17 more. Tagged areas include Connected Banking, Neobank, Small Business, Embedded Finance, and Banking as a Service.


  The Open (open.money) catalog on APIs.io includes 1 Spectral governance ruleset.


  Open (open.money)''s developer surface includes support, authentication, documentation, getting-started guide, developer console, signup flow, GitHub presence, and 27 more developer resources.'
plans:
- name: Open (open.money) Plans Pricing
  plan_count: 5
  slug: open-financial-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Open (open.money) API Rules
  rule_count: 14
  severity_counts:
    error: 9
    hint: 0
    info: 2
    warn: 3
  slug: open-financial-rules
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 20.4
      score: 14.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.23
  coverage:
    artifact_dirs: 27
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 63.6
    developer_ergonomics: 78.4
    discoverability: 87.5
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 54.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/open-financial/open-financial-2026-06-20T190743.png
security:
- kind: authentication
  name: Open (open.money) Authentication
  slug: open-financial-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Open (open.money) Domain Security
  slug: open-financial-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: open-financial
tags:
- Connected Banking
- Neobank
- Small Business
- Embedded Finance
- Banking as a Service
- Payments
- Payouts
- UPI
- Accounting
- Payroll
- Expense Management
- India
- Fintech
website: https://open.money/
---
