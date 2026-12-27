---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    agentic_access: false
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
    mcp_server: documented
    mcp_tool_quality: three_quarters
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Afriex publishes a hosted, remote Model Context Protocol server at https://mcp.afriex.com/mcp that exposes 26 tools covering the Business API surface — customers, transactions, payment methods, instit
  name: Afriex MCP Server
  slug: afriex-mcp-server
- baseURL: https://api.afriex.com
  baseurl_source: declared
  description: View and top up your business wallet balances.
  name: Afriex Balance API
  phrasing_intents:
  - id: getBalance
    intent: Get the payout wallet balance
    question: How much money is in my payout wallet?
  - id: topupBalance
    intent: Top up the sandbox wallet balance
    question: How do I add test money to my wallet for sandbox testing?
  phrasing_ops: 2
  slug: afriex-balance-api
- baseURL: https://api.afriex.com
  baseurl_source: declared
  description: Create hosted checkout sessions.
  name: Afriex Checkout Sessions API
  phrasing_intents:
  - id: createCheckoutSession
    intent: Create a hosted checkout session
    question: How do I send a customer a hosted link to pay a merchant?
  phrasing_ops: 1
  slug: afriex-checkout-sessions-api
- baseURL: https://api.afriex.com
  baseurl_source: declared
  description: Create and manage your customers.
  name: Afriex Customers API
  phrasing_intents:
  - id: createCustomer
    intent: Create a business customer
    question: How do I add a new business customer?
  - id: listCustomers
    intent: List business customers
    question: Which customers have I added to Afriex?
  - id: getCustomer
    intent: Get a business customer
    question: What reference does a customer need for a payment proof?
  - id: updateCustomer
    intent: Update a customer's profile
    question: How do I correct a customer's email or phone number?
  - id: deleteCustomer
    intent: Delete a business customer
    question: Can I remove a customer I no longer work with?
  - id: updateCustomerKyc
    intent: Update a customer's KYC
    question: How do I update the KYC information on a customer?
  - id: verifyCustomer
    intent: Verify a customer's identity document
    question: How do I verify a Nigerian BVN against a customer?
  phrasing_ops: 7
  slug: afriex-customers-api
- baseURL: https://api.afriex.com
  baseurl_source: declared
  description: Generate presigned URLs for secure file uploads.
  name: Afriex Media API
  phrasing_intents:
  - id: generatePresignedURL
    intent: Get a link to upload a file
    question: How do I upload a KYC document for a customer?
  phrasing_ops: 1
  slug: afriex-media-api
- baseURL: https://api.afriex.com
  baseurl_source: declared
  description: Register and resolve customer payout and collection methods.
  name: Afriex Payment Methods API
  phrasing_intents:
  - id: createPaymentMethod
    intent: Add a bank or mobile money account
    question: How do I add a customer's bank account for payouts?
  - id: listPaymentMethods
    intent: List payment methods
    question: Which bank accounts and mobile money accounts can I pay out to?
  - id: getPaymentMethod
    intent: Get a payment method
    question: What are the details of one payment method?
  - id: deletePaymentMethod
    intent: Remove a payment method
    question: How do I stop paying out to an account I added by mistake?
  - id: listInstitutions
    intent: List banks or mobile money providers
    question: Which banks can I pay out to in a given country?
  - id: resolveInstitutionCode
    intent: Look up a bank by SWIFT or routing number
    question: How do I find the bank name from a SWIFT code?
  - id: resolveRecipient
    intent: Look up a recipient by account number
    question: How do I check who a bank account number belongs to before paying it?
  - id: getCryptoWallet
    intent: Get or create a crypto wallet
    question: How do I get a USDT wallet address for my business?
  phrasing_ops: 11
  slug: afriex-payment-methods-api
- baseURL: https://api.afriex.com
  baseurl_source: declared
  description: Fetch real-time exchange rates.
  name: Afriex Rates API
  phrasing_intents:
  - id: getRates
    intent: Get real-time exchange rates
    question: What is the current exchange rate from USD to NGN?
  phrasing_ops: 1
  slug: afriex-rates-api
- baseURL: https://api.afriex.com
  baseurl_source: declared
  description: The SME Registration API from Afriex — 2 operation(s) for sme registration.
  name: Afriex SME Registration API
  phrasing_intents:
  - id: smeRegistration
    intent: Register a business as an SME
    question: How do I register my company as its own SME with its own virtual accounts?
  - id: smeRegistrationStatus
    intent: Check SME registration status
    question: Has my SME registration been approved yet?
  phrasing_ops: 2
  slug: afriex-sme-registration-api
- baseURL: https://api.afriex.com
  baseurl_source: declared
  description: Create and track deposits, withdrawals, and swaps.
  name: Afriex Transactions API
  phrasing_intents:
  - id: createTransaction
    intent: Process a payment for a customer
    question: How do I pay a customer from my wallet?
  - id: listTransactions
    intent: List my business transactions
    question: What transactions have been processed for my business?
  - id: getTransaction
    intent: Get a transaction
    question: What is the status of a specific transaction?
  - id: authorizeTransaction
    intent: Authorize a pending transaction
    question: How do I complete a transaction that needs an extra authorization step?
  - id: getTransactionAdvice
    intent: Download a USD withdrawal advice
    question: Where do I get the settlement and remittance advice for a USD withdrawal?
  - id: submitPoolAccountPaymentProof
    intent: Submit proof of a deposit to the pool account
    question: How do I record a deposit made to my business pool account?
  phrasing_ops: 6
  slug: afriex-transactions-api
- baseURL: https://api.afriex.com
  baseurl_source: declared
  description: Webhook event payloads and sandbox webhook testing.
  name: Afriex Webhooks API
  phrasing_intents:
  - id: triggerWebhook
    intent: Fire a test webhook
    question: How do I test my webhook handler without creating a real transaction?
  phrasing_ops: 1
  slug: afriex-webhooks-api
artifact_total: 19
asyncapis:
- description: ''
  name: Afriex Business Webhooks
  slug: afriex-business-webhooks
common:
- group: other
  href: https://artifacts.apis.io/afriex/capabilities/afriex-capability-edges.yml
  title: Afriex Business Capability Map
  type: CapabilityMap
  url: capabilities/afriex-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/afriex/security/afriex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/afriex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.afriex.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.afriex.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.afriex.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.afriex.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.afriex.com/quickstart
- group: start
  title: ''
  type: SignUp
  url: https://business.afriex.com/
- group: company
  title: ''
  type: Blog
  url: https://dev.to/afriex
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Afri-exchange
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.afriex.com/terms-and-condition
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.afriex.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://afriexinc.statuspage.io
- group: agent
  href: https://artifacts.apis.io/afriex/llms/afriex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/afriex-llms.txt
- group: other
  href: https://artifacts.apis.io/afriex/a2a/afriex-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/afriex-a2a.yml
- group: agent
  href: https://artifacts.apis.io/afriex/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/afriex/packages/afriex-packages.yml
  title: ''
  type: Packages
  url: packages/afriex-packages.yml
- group: build
  href: https://artifacts.apis.io/afriex/packages/afriex-packages.yml
  title: ''
  type: SDKs
  url: packages/afriex-packages.yml
- group: auth
  href: https://artifacts.apis.io/afriex/authentication/afriex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/afriex-authentication.yml
- group: design
  href: https://artifacts.apis.io/afriex/conventions/afriex-conventions.yml
  title: ''
  type: Conventions
  url: conventions/afriex-conventions.yml
- group: design
  href: https://artifacts.apis.io/afriex/conventions/afriex-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/afriex-conventions.yml
- group: design
  href: https://artifacts.apis.io/afriex/errors/afriex-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/afriex-problem-types.yml
- group: design
  href: https://artifacts.apis.io/afriex/lifecycle/afriex-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/afriex-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/afriex/conformance/afriex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/afriex-conformance.yml
- group: design
  href: https://artifacts.apis.io/afriex/data-model/afriex-data-model.yml
  title: ''
  type: DataModel
  url: data-model/afriex-data-model.yml
- group: start
  href: https://artifacts.apis.io/afriex/sandbox/afriex-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/afriex-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/afriex/rate-limits/afriex-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/afriex-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/afriex/plans/afriex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/afriex-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/afriex/well-known/afriex-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/afriex-well-known.yml
- group: other
  href: https://artifacts.apis.io/afriex/overlays/afriex-business-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/afriex-business-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/afriex/terms/afriex-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/afriex-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/afriex/privacy/afriex-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/afriex-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/afriex/eligibility/afriex-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/afriex-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/afriex/ai-preferences/afriex-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/afriex-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/afriex/data-license/afriex-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/afriex-data-license.yml
created: '2026-09-12'
description: 'Afriex is a cross-border payments and remittance company that moves money between Africa, North America, Europe and Asia. Its consumer app handles person-to-person remittances, while the Afriex Business API gives companies programmatic access to the same rails: customer onboarding and KYC, payment methods across bank accounts, mobile money, SWIFT, UPI, Interac and USDC/USDT crypto wallets, multi-currency wallet balances and real-time FX rates, deposits, withdrawals and in-wallet currency swaps, hosted checkout sessions, virtual and pool collection accounts, and RSA-signed webhooks for transaction lifecycle events. The API is documented with an OpenAPI 3.1 contract, a first-party TypeScript SDK, and a hosted remote MCP server that exposes the same surface to AI agents.'
finops:
- has_sources: true
  method: derived
  name: Afriex Finops
  primary_unit: ''
  service_category: ''
  slug: afriex-finops
  template: true
image: https://cdn.prod.website-files.com/62ce94ab2b9c3a3597a7acd4/62f26e44523cfa8d7d76823e_Website%20Open%20Graph.webp
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.afriex.com over HTTP requiring an API key; 26 tools listed.
  name: Afriex MCP Server
  slug: afriex-api
modified: '2026-09-12'
name: Afriex
nav: Providers
network: true
overview: 'Afriex publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Balance API, Checkout Sessions API, Customers API, and 7 more. Tagged areas include Payments, Remittances, Cross-Border Payments, Fintech, and Financial Services.


  The Afriex catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Afriex''s developer surface includes documentation, API reference, getting-started guide, signup flow, engineering blog, authentication, sandbox, and 28 more developer resources.'
plans:
- name: Afriex Plans Pricing
  plan_count: 0
  slug: afriex-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Afriex Rate Limits
  slug: afriex-rate-limits
rules:
- authorship: generated
  effective_rule_count: 118
  extends:
  - spectral:oas
  name: Afriex API Rules
  rule_count: 77
  severity_counts:
    error: 68
    hint: 0
    info: 1
    warn: 8
  slug: afriex-rules
score:
  band: developing
  composite: 51.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 19.5
      score: 17.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.06
  coverage:
    artifact_dirs: 38
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 64.4
    developer_ergonomics: 72.1
    discoverability: 75.0
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 51.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/afriex/afriex-2026-10-11T093034.png
security:
- kind: authentication
  name: Afriex Authentication
  slug: afriex-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Afriex Domain Security
  slug: afriex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Afriex
  slug: afriex-business-api-skill
  url: https://artifacts.apis.io/afriex/skills/afriex-business-api-skill.md
slug: afriex
tags:
- Payments
- Remittances
- Cross-Border Payments
- Fintech
- Financial Services
- Foreign Exchange
- Mobile Money
- Money Transfer
- Africa
- Stablecoins
- Virtual Accounts
- Webhook
- A2A
website: https://www.afriex.com/
---
