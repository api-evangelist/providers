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
    error_semantics: documented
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
  score: 37.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 0
  name: Ansa Agentic Access
  operation_count: 53
  slug: ansa-agentic-access
  summary_line: 53 operations · 33 acting
api_count: 1
apis:
- baseURL: https://api.getansa.com
  baseurl_source: declared
  description: The Add Incentive API from Ansa — 1 operation(s) for add incentive.
  name: Ansa Add Incentive API
  phrasing_intents:
  - id: post_v1fund-customer-balance-1
    intent: Add incentive funds to a customer balance
    question: How do I top up a customer's wallet with incentive funds?
  phrasing_ops: 1
  slug: ansa-add-incentive-api
- baseURL: https://api.getansa.com
  baseurl_source: declared
  description: The Customer Segments API from Ansa — 3 operation(s) for customer segments.
  name: Ansa Customer Segments API
  phrasing_intents:
  - id: add-customers-to-segment
    intent: Add customers to a segment
    question: How do I add several customers to a segment at once?
  - id: remove-user-from-segment
    intent: Remove customers from a segment
    question: How do I take users out of a segment?
  - id: create-customer-segment
    intent: Create a customer segment
    question: How do I create a new segment for customers?
  - id: list-segments
    intent: List customer segments
    question: What customer segments exist?
  - id: delete-customer-segments
    intent: Delete a customer segment
    question: How do I delete a segment?
  - id: list-customers-in-segment
    intent: List customers in a segment
    question: Which customers belong to a segment?
  - id: update-segment
    intent: Rename a customer segment
    question: How do I rename an existing segment?
  phrasing_ops: 7
  slug: ansa-customer-segments-api
- baseURL: https://api.getansa.com
  baseurl_source: declared
  description: The Customers API from Ansa — 19 operation(s) for customers.
  name: Ansa Customers API
  phrasing_intents:
  - id: add-balance
    intent: Add balance to a customer's wallet
    question: How do I top up a customer's wallet balance with a card?
  - id: claim-user-referral
    intent: Claim a customer referral code
    question: How do I claim a friend's referral code?
  - id: get-user-referrals
    intent: List a customer's referrals
    question: Which customers has a user referred?
  - id: configure-auto-reload
    intent: Turn on auto reload for a customer's wallet
    question: Can a customer's wallet top up automatically when the balance gets low?
  - id: get-auto-reload-configuration
    intent: Get a customer's auto reload settings
    question: What auto reload threshold and amount are set for a customer?
  - id: create-customer
    intent: Create a customer
    question: How do I create a new customer with a billing address?
  - id: create-payment-method
    intent: Add a payment method to a customer
    question: How do I save a card token to a customer?
  - id: list-payment-methods
    intent: List a customer's payment methods
    question: Which cards are on a customer's wallet?
  phrasing_ops: 25
  slug: ansa-customers-api
- baseURL: https://api.getansa.com
  baseurl_source: declared
  description: The Initialize Payment Session API from Ansa — 1 operation(s) for initialize payment session.
  name: Ansa Initialize Payment Session API
  phrasing_intents:
  - id: initialize-payment-session
    intent: Start a payment session for a customer
    question: How do I start a payment session so a customer can pay?
  phrasing_ops: 1
  slug: ansa-initialize-payment-session-api
- baseURL: https://api.getansa.com
  baseurl_source: declared
  description: The Merchants API from Ansa — 10 operation(s) for merchants.
  name: Ansa Merchants API
  phrasing_intents:
  - id: calculate-settlement
    intent: Calculate a merchant's settlement
    question: How much will a merchant settle out to in a given currency?
  - id: create-incentive
    intent: Create an incentive campaign
    question: How do I launch a cashback campaign for my customers?
  - id: list-incentive-campaigns
    intent: List a merchant's incentive campaigns
    question: Which loyalty campaigns are running for my merchant?
  - id: create-promotional-account
    intent: Create a promotional account
    question: How do I create a promotional account for a gift card program?
  - id: get-promotional-accounts
    intent: List a merchant's promotional accounts
    question: What promotional accounts does my merchant have?
  - id: fund-promotional-account
    intent: Fund a promotional account
    question: How do I load money into a promotional account?
  - id: fund-wallet-hold-account
    intent: Fund the wallet funding hold account
    question: How do I move money from my reserve into the wallet funding hold account?
  - id: get-campaign
    intent: Get an incentive campaign
    question: What are the settings of a specific campaign?
  phrasing_ops: 13
  slug: ansa-merchants-api
- baseURL: https://api.getansa.com
  baseurl_source: declared
  description: The Refunds API from Ansa — 3 operation(s) for refunds.
  name: Ansa Refunds API
  phrasing_intents:
  - id: get-refund
    intent: Get a refund
    question: What is the status of a refund I issued?
  - id: refund-to-balance
    intent: Refund a transaction to the customer's balance
    question: How do I put a refunded amount back onto a customer's wallet balance?
  - id: refund-to-payment-method
    intent: Refund a transaction to the customer's payment method
    question: How do I send a refund back to the card a customer used to add balance?
  phrasing_ops: 3
  slug: ansa-refunds-api
- baseURL: https://api.getansa.com
  baseurl_source: declared
  description: The Transactions API from Ansa — 3 operation(s) for transactions.
  name: Ansa Transactions API
  phrasing_intents:
  - id: get_v1-transactions-transactionid-refunds
    intent: List refunds on a transaction
    question: Which refunds were issued against a particular transaction?
  - id: list-transactions-1
    intent: List transactions
    question: What transactions have been made on my wallet?
  - id: update-transaction-metadata
    intent: Update a transaction's label and metadata
    question: Can I change the label on a transaction?
  phrasing_ops: 3
  slug: ansa-transactions-api
artifact_total: 24
asyncapis:
- description: ''
  name: Ansa Webhooks
  slug: ansa-webhooks
collections:
- collection_type: open
  name: Ansa Add Incentive API
  slug: open-ansa-add-incentive-api
- collection_type: open
  name: Ansa Add Incentive Customer Segments API
  slug: open-ansa-customer-segments-api
- collection_type: open
  name: Ansa Add Incentive Customers API
  slug: open-ansa-customers-api
- collection_type: open
  name: Ansa Add Incentive Initialize Payment Session API
  slug: open-ansa-initialize-payment-session-api
- collection_type: open
  name: Ansa Add Incentive Merchants API
  slug: open-ansa-merchants-api
- collection_type: open
  name: Ansa Add Incentive Refunds API
  slug: open-ansa-refunds-api
- collection_type: open
  name: Ansa Add Incentive Transactions API
  slug: open-ansa-transactions-api
common:
- group: other
  href: https://artifacts.apis.io/ansa/capabilities/ansa-capability-edges.yml
  title: Ansa Business Capability Map
  type: CapabilityMap
  url: capabilities/ansa-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.ansa.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ansa.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ansa.dev/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ansa.dev/docs/get-started-with-ansa
- group: company
  title: ''
  type: Blog
  url: https://www.ansa.dev/blog
- group: operate
  title: ''
  type: Support
  url: mailto:support@getansa.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GetAnsa
- group: start
  title: ''
  type: Login
  url: https://portal.getansa.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ansa.dev/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ansa.dev/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getansa.com/
- group: auth
  href: https://artifacts.apis.io/ansa/authentication/ansa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ansa-authentication.yml
- group: design
  href: https://artifacts.apis.io/ansa/conventions/ansa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ansa-conventions.yml
- group: design
  href: https://artifacts.apis.io/ansa/conventions/ansa-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ansa-conventions.yml
- group: design
  href: https://artifacts.apis.io/ansa/errors/ansa-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ansa-problem-types.yml
- group: build
  href: https://artifacts.apis.io/ansa/errors/ansa-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/ansa-decline-codes.yml
- group: start
  href: https://artifacts.apis.io/ansa/sandbox/ansa-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ansa-sandbox.yml
- group: design
  href: https://artifacts.apis.io/ansa/lifecycle/ansa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ansa-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/ansa/packages/ansa-packages.yml
  title: ''
  type: Packages
  url: packages/ansa-packages.yml
- group: build
  href: https://artifacts.apis.io/ansa/packages/ansa-packages.yml
  title: ''
  type: SDKs
  url: packages/ansa-packages.yml
- group: agent
  href: https://artifacts.apis.io/ansa/mcp/ansa-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ansa-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ansa/llms/ansa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ansa-llms.txt
- group: other
  href: https://artifacts.apis.io/ansa/overlays/ansa-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ansa-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/ansa/conformance/ansa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ansa-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ansa/security/ansa-trust-center.yml
  title: ''
  type: Compliance
  url: security/ansa-trust-center.yml
- group: design
  href: https://artifacts.apis.io/ansa/asyncapi/ansa-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ansa-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/ansa/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ansa/data-model/ansa-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ansa-data-model.yml
- group: agent
  href: https://artifacts.apis.io/ansa/agentic-access/ansa-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ansa-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ansa/security/ansa-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ansa-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ansa/security/ansa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ansa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ansa.dev/
- group: commercial
  href: https://artifacts.apis.io/ansa/terms/ansa-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ansa-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ansa/privacy/ansa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ansa-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ansa/eligibility/ansa-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ansa-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ansa/data-license/ansa-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ansa-data-license.yml
created: '2026-07-17'
description: Ansa is a stored-value platform that lets businesses launch branded digital wallets — closed-loop balances, incentives, and loyalty — to turn payments into a revenue and retention driver. Its REST API and mobile SDKs (AnsaCore and AnsaUI for iOS, Android, and React Native) cover customers, payment methods, wallet funding, transactions, refunds, customer segments, incentive campaigns, promotional accounts, virtual cards, settlements, and webhooks. Authentication is via environment-scoped API keys with idempotency and cursor pagination. Ansa is backed by Bain Capital Ventures and targets marketplaces, platform businesses, and quick-service restaurants.
image: https://cdn.prod.website-files.com/64de31babb6dd82d228e90ab/66281fc1b9e68f64aa95a0e3_meta_image_ansa_home.png
layout: provider
modified: '2026-07-17'
name: Ansa
nav: Providers
network: true
overview: 'Ansa publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Add Incentive API, Customer Segments API, Customers API, and 4 more. Tagged areas include Company, Fintech, Payments, Stored Value, and Digital Wallet.


  The Ansa catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Ansa''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, authentication, sandbox, and 30 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Ansa API Rules
  rule_count: 52
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 10
  slug: ansa-rules
score:
  band: strong
  composite: 54.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.45
      facet: regulatory
      mean: 19.5
      score: 29.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.53
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 57.2
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 54.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ansa/ansa-2026-07-25T200309.png
security:
- kind: authentication
  name: Ansa Authentication
  slug: ansa-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Ansa Domain Security
  slug: ansa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Ansa Trust Center
  slug: ansa-trust-center
  summary_line: SOC 2
skill_count: 4
skills:
- name: Accept a wallet payment
  slug: ansa-accept-payment
  url: https://artifacts.apis.io/ansa/skills/ansa-accept-payment.md
- name: Onboard a customer and fund their wallet
  slug: ansa-onboard-and-fund-wallet
  url: https://artifacts.apis.io/ansa/skills/ansa-onboard-and-fund-wallet.md
- name: Refund a transaction
  slug: ansa-refund-transaction
  url: https://artifacts.apis.io/ansa/skills/ansa-refund-transaction.md
- name: Run an incentive campaign
  slug: ansa-run-incentive-campaign
  url: https://artifacts.apis.io/ansa/skills/ansa-run-incentive-campaign.md
slug: ansa
tags:
- Company
- Fintech
- Payments
- Stored Value
- Digital Wallet
- Loyalty
- Incentives
- Loyalty & Incentives
website: https://www.ansa.dev/
---
