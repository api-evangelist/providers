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
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 41.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.tabapay.com
  baseurl_source: declared
  description: The 3D Secure API from TabaPay — 3 operation(s) for 3d secure.
  name: TabaPay 3D Secure API
  slug: tabapay-3d-secure-api
- baseURL: https://api.tabapay.com
  baseurl_source: declared
  description: This resource represents a Client's Account.
  name: TabaPay Account API
  phrasing_intents:
  - id: accountCreate
    intent: Create a stored payment account
    question: How do I store a customer's card or bank account for future charges?
  - id: accountDelete
    intent: Mark a stored card account for deletion
    question: What happens to a card account that I mark for deletion?
  - id: accountRetrieve
    intent: Look up a stored card account
    question: Can I find a stored card account by its reference ID?
  - id: updateAccount
    intent: Replace a stored card account's details
    question: Can I replace all details on a stored card account at once?
  - id: updateAccountV2
    intent: Update fields of a stored account
    question: How do I change an account holder's address or phone without replacing the card number?
  phrasing_ops: 5
  slug: tabapay-account-api
- baseURL: https://api.tabapay.com
  baseurl_source: declared
  description: This resource represents a Bank.
  name: TabaPay Bank API
  phrasing_intents:
  - id: bankQuery
    intent: Look up a bank by routing number
    question: What are the details of a bank with a given routing number?
  phrasing_ops: 1
  slug: tabapay-bank-api
- baseURL: https://api.tabapay.com
  baseurl_source: declared
  description: This resource represents a Payment Card (Debit Card, PrePaid Card, or Credit Card).
  name: TabaPay Card API
  phrasing_intents:
  - id: cardQuery
    intent: Get a stored card's attributes
    question: What details are stored for a card on file?
  phrasing_ops: 1
  slug: tabapay-card-api
- baseURL: https://api.tabapay.com
  baseurl_source: declared
  description: This resource represents a Client.
  name: TabaPay Client API
  phrasing_intents:
  - id: clientRetrieve
    intent: Get a TabaPay client
    question: What is the status of a client?
  phrasing_ops: 1
  slug: tabapay-client-api
- baseURL: https://api.tabapay.com
  baseurl_source: declared
  description: This resource represents an FX Rate.
  name: TabaPay FXRate API
  phrasing_intents:
  - id: queryfx
    intent: Get a real-time FX rate for a payment
    question: What is the real-time exchange rate from USD to CAD for a given amount?
  phrasing_ops: 1
  slug: tabapay-fxrate-api
- baseURL: https://api.tabapay.com
  baseurl_source: declared
  description: The Health API from TabaPay — 2 operation(s) for health.
  name: TabaPay Health API
  phrasing_intents:
  - id: HealthController_check
    intent: Check the service is up
    question: Is the TabaPay service up right now?
  - id: HealthController_live
    intent: Check liveness of the service
    question: Is the service alive and responding?
  phrasing_ops: 2
  slug: tabapay-health-api
- baseURL: https://api.tabapay.com
  baseurl_source: declared
  description: This resource represents an RSA Encryption Key.
  name: TabaPay Key API
  phrasing_intents:
  - id: keyCreate
    intent: Create a public key for a client
    question: How do I generate a public key for my client?
  - id: keyDelete
    intent: Delete a client's public key
    question: How do I remove a public key from a client?
  - id: keyRetrieve
    intent: Retrieve a client's public key
    question: How do I fetch a public key I already created?
  phrasing_ops: 3
  slug: tabapay-key-api
- baseURL: https://api.tabapay.com
  baseurl_source: declared
  description: This resource represents a Client's Ledger.
  name: TabaPay Ledger API
  phrasing_intents:
  - id: createledger
    intent: Create a client ledger
    question: How do I open a new ledger for a client?
  - id: deleteledger
    intent: Delete a client ledger
    question: How do I close a ledger I no longer need?
  - id: retrieveledger
    intent: Get a client ledger
    question: What bank and currency is a client's ledger on?
  phrasing_ops: 3
  slug: tabapay-ledger-api
- baseURL: https://api.tabapay.com
  baseurl_source: declared
  description: This resource represents a Name on the OFAC Sanctions List.
  name: TabaPay OFAC API
  phrasing_intents:
  - id: ofacQuery
    intent: Check a name against OFAC sanctions
    question: Is this person on the OFAC sanctions list?
  phrasing_ops: 1
  slug: tabapay-ofac-api
- baseURL: https://api.tabapay.com
  baseurl_source: declared
  description: This resource represents a Client's SubClient.
  name: TabaPay SubClient API
  phrasing_intents:
  - id: createsubclient
    intent: Create a subclient on the v4 API
    question: How do I add a new subclient under my client on the v4 API?
  - id: deletesubclient
    intent: Delete a subclient on the v4 API
    question: How do I remove a subclient from my client on the v4 API?
  - id: retrievesubclient
    intent: Get a v4 subclient registration
    question: How do I look up a subclient's registration on the v4 API?
  - id: updatesubclient
    intent: Update a v4 subclient registration
    question: How do I change a subclient's MCC or fees on the v4 API?
  - id: createsubclient2
    intent: Register an independent sales organization
    question: How do I register a new sub-merchant under my client?
  - id: deletesubclient2
    intent: Delete a sub-merchant registration
    question: How do I remove a sub-merchant from my client?
  - id: retrievesubclient2
    intent: Get one sub-merchant's registration
    question: How can I look up a single independent sales organization's registration?
  - id: updatesubclient2
    intent: Update a v2 subclient registration
    question: How do I change a subclient's use case or card types on the v2 API?
  phrasing_ops: 8
  slug: tabapay-subclient-api
- baseURL: https://api.tabapay.com
  baseurl_source: declared
  description: The Tag API from TabaPay — 1 operation(s) for tag.
  name: TabaPay Tag API
  phrasing_intents:
  - id: tagQuery
    intent: Check if a phone number matches a tag
    question: Does the last four digits of this phone number match the tag on file?
  phrasing_ops: 1
  slug: tabapay-tag-api
- baseURL: https://api.tabapay.com
  baseurl_source: declared
  description: This resource represents a Client's Transaction.
  name: TabaPay Transaction API
  phrasing_intents:
  - id: transactionCapture
    intent: Capture an authorized transaction
    question: How do I capture an authorized transaction?
  - id: transactionDelete
    intent: Reverse or void a transaction
    question: How do I reverse a pull transaction that already settled?
  - id: transactionRetrieve
    intent: Retrieve a transaction
    question: Can I look up a transaction by its ID?
  - id: transactionCreate
    intent: Create a payment transaction
    question: How do I push an amount from my account to a customer's account?
  - id: transactionRTPDelete
    intent: Return funds on an RTP push transaction
    question: How do I request a return of funds on an RTP push transaction?
  phrasing_ops: 5
  slug: tabapay-transaction-api
- baseURL: https://api.tabapay.com
  baseurl_source: declared
  description: This resource represents a Client's User.
  name: TabaPay User API
  phrasing_intents:
  - id: createuser
    intent: Create a user for a client
    question: How do I add a new user to a TabaPay client?
  - id: deleteuser
    intent: Delete a user (soft delete)
    question: How do I remove a user from a client?
  - id: retrieveuser
    intent: Get a user's details
    question: Can I look up a user by their reference ID?
  - id: updateuser
    intent: Update an existing user
    question: Can I change an existing user's email or phone?
  phrasing_ops: 4
  slug: tabapay-user-api
- baseURL: https://api.tabapay.com
  baseurl_source: declared
  description: This resource represents a Client's Verification.
  name: TabaPay Verification API
  phrasing_intents:
  - id: createverification
    intent: Start a KYC or KYB verification
    question: How do I start a Know Your Business verification for a client?
  - id: retrieveverification
    intent: Get a verification case
    question: What is the status of a verification I started?
  phrasing_ops: 2
  slug: tabapay-verification-api
- baseURL: https://api.tabapay.com
  baseurl_source: declared
  description: This resource represents a TransactionRequest One-time Payment Portal (>)
  name: TabaPay Transaction Request API
  phrasing_intents:
  - id: createTransactionRequest
    intent: Request a one-time payment
    question: How do I request a one-time payment for a customer?
  phrasing_ops: 1
  slug: tabapay-transaction-request-api
artifact_total: 40
collections:
- collection_type: open
  name: TabaPay APIs 3D Secure API
  slug: open-tabapay-3d-secure-api
- collection_type: open
  name: TabaPay APIs 3D Secure Account API
  slug: open-tabapay-account-api
- collection_type: open
  name: TabaPay APIs 3D Secure Bank API
  slug: open-tabapay-bank-api
- collection_type: open
  name: TabaPay APIs 3D Secure Card API
  slug: open-tabapay-card-api
- collection_type: open
  name: TabaPay APIs 3D Secure Client API
  slug: open-tabapay-client-api
- collection_type: open
  name: TabaPay APIs 3D Secure FXRate API
  slug: open-tabapay-fxrate-api
- collection_type: open
  name: TabaPay APIs 3D Secure Health API
  slug: open-tabapay-health-api
- collection_type: open
  name: TabaPay APIs 3D Secure Key API
  slug: open-tabapay-key-api
- collection_type: open
  name: TabaPay APIs 3D Secure Ledger API
  slug: open-tabapay-ledger-api
- collection_type: open
  name: TabaPay APIs 3D Secure OFAC API
  slug: open-tabapay-ofac-api
- collection_type: open
  name: TabaPay APIs 3D Secure SubClient API
  slug: open-tabapay-subclient-api
- collection_type: open
  name: TabaPay APIs 3D Secure Tag API
  slug: open-tabapay-tag-api
- collection_type: open
  name: TabaPay APIs 3D Secure Transaction API
  slug: open-tabapay-transaction-api
- collection_type: open
  name: TabaPay APIs 3D Secure TransactionRequest API
  slug: open-tabapay-transactionrequest-api
- collection_type: open
  name: TabaPay APIs 3D Secure User API
  slug: open-tabapay-user-api
- collection_type: open
  name: TabaPay APIs 3D Secure Verification API
  slug: open-tabapay-verification-api
common:
- group: other
  href: https://artifacts.apis.io/tabapay/capabilities/tabapay-capability-edges.yml
  title: TabaPay Business Capability Map
  type: CapabilityMap
  url: capabilities/tabapay-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tabapay/skills/tabapay-3ds-transaction.md
  title: ''
  type: AgentSkill
  url: skills/tabapay-3ds-transaction.md
- group: other
  href: https://artifacts.apis.io/tabapay/overlays/tabapay-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tabapay-openapi-overlay.yaml
- group: build
  title: ''
  type: SDKs
  url: https://developers.tabapay.com/reference/client
- group: auth
  href: https://artifacts.apis.io/tabapay/security/tabapay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tabapay-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tabapay/authentication/tabapay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tabapay-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://tabapay.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.tabapay.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.tabapay.com/docs/learn-more
- group: docs
  title: ''
  type: APIReference
  url: https://developers.tabapay.com/reference/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.tabapay.com/docs/starter-guide
- group: operate
  title: ''
  type: Support
  url: https://tabapay.zendesk.com/hc/en-us/requests/new
- group: company
  title: ''
  type: Blog
  url: https://tabapay.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tabapay.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tabapay.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tabapay.com/privacy
- group: start
  title: ''
  type: Login
  url: https://clientcentral.tabapay.net/dashboard/authentication/
- group: build
  title: ''
  type: PostmanCollection
  url: https://www.postman.com/tabapaydevs/workspace/tabapay-developers
- group: operate
  href: https://artifacts.apis.io/tabapay/changelog/tabapay-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tabapay-changelog.yml
- group: agent
  href: https://artifacts.apis.io/tabapay/llms/tabapay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tabapay-llms.txt
- group: agent
  href: https://artifacts.apis.io/tabapay/mcp/tabapay-mcp.yml
  title: TabaPay Developers MCP Server
  type: MCPServer
  url: mcp/tabapay-mcp.yml
- group: build
  href: https://artifacts.apis.io/tabapay/packages/tabapay-packages.yml
  title: ''
  type: Packages
  url: packages/tabapay-packages.yml
- group: build
  href: https://artifacts.apis.io/tabapay/packages/tabapay-packages.yml
  title: ''
  type: SDKs
  url: packages/tabapay-packages.yml
- group: agent
  href: https://artifacts.apis.io/tabapay/well-known/tabapay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tabapay-well-known.yml
- group: design
  href: https://artifacts.apis.io/tabapay/conformance/tabapay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tabapay-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://developers.tabapay.com/reference/pcisoc
- group: design
  href: https://artifacts.apis.io/tabapay/errors/tabapay-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tabapay-problem-types.yml
- group: build
  href: https://artifacts.apis.io/tabapay/errors/tabapay-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/tabapay-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/tabapay/lifecycle/tabapay-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tabapay-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/tabapay/sandbox/tabapay-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tabapay-sandbox.yml
- group: design
  href: https://artifacts.apis.io/tabapay/conventions/tabapay-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tabapay-conventions.yml
- group: design
  href: https://artifacts.apis.io/tabapay/conventions/tabapay-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tabapay-conventions.yml
- group: operate
  href: https://artifacts.apis.io/tabapay/rate-limits/tabapay-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tabapay-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/tabapay/components/tabapay-components.yml
  title: ''
  type: Components
  url: components/tabapay-components.yml
- group: design
  href: https://artifacts.apis.io/tabapay/data-model/tabapay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tabapay-data-model.yml
- group: agent
  href: https://artifacts.apis.io/tabapay/skills/_index.yml
  title: ''
  type: AgentSkills
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/tabapay/privacy/tabapay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tabapay-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tabapay/compliance/tabapay-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tabapay-compliance.yml
created: '2026-07-17'
description: 'TabaPay is an instant money movement platform for fintechs, banks, and payment companies. One Unified API accepts payments (pull) and sends payouts (push) across debit and credit card networks (Visa, Mastercard, Discover, American Express, Accel, STAR), RTP by The Clearing House, and ACH, with cross-border push-to-card, 3D Secure, account verification (AVS, ANI, OFAC), tokenized card storage, KYB/KYC verifications, ledgers, and real-time transaction monitoring. TabaPay is a PCI DSS Level 1 service provider, SOC 1 and SOC 2 Type II certified, and backed by SoftBank Vision Fund. APIs are not publicly self-serve: clients board through TabaPay and receive a dedicated FQDN plus bearer credentials for sandbox and production.'
image: https://cdn.prod.website-files.com/69d506915e199fb590336928/69efd4e2e784c73028ca53f7_Website.svg
layout: provider
mcp_servers:
- description: Official hosted MCP server at https://developers.tabapay.com/mcp (Streamable HTTP) — list/search/get endpoints from the API reference and execute live requests.
  name: TabaPay Developers MCP Server
  slug: tabapay-developers
modified: '2026-07-21'
name: TabaPay
nav: Providers
network: true
overview: 'TabaPay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including 3D Secure API, Account API, Bank API, and 13 more. Tagged areas include Company, Fintech, Payments, Instant Payments, and Money Movement.


  The TabaPay catalog on APIs.io includes 1 Spectral governance ruleset.


  TabaPay''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, changelog, and 31 more developer resources.'
random_paper: 18
rate_limits:
- limit_count: 2
  name: TabaPay Rate Limits
  slug: tabapay-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: TabaPay API Rules
  rule_count: 61
  severity_counts:
    error: 48
    hint: 0
    info: 4
    warn: 9
  slug: tabapay-rules
score:
  band: developing
  composite: 53.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.86
      facet: regulatory
      mean: 19.5
      score: 31.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.57
  coverage:
    artifact_dirs: 33
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 31.8
    contract_quality: 51.5
    developer_ergonomics: 76.2
    discoverability: 75.0
    operational_transparency: 47.6
  previous_composite: 53.6
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tabapay/tabapay-2026-08-17T082233.png
security:
- kind: authentication
  name: TabaPay Authentication
  slug: tabapay-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: TabaPay Domain Security
  slug: tabapay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Run a 3D Secure card transaction with TabaPay
  slug: tabapay-3ds-transaction
  url: https://artifacts.apis.io/tabapay/skills/tabapay-3ds-transaction.md
- name: Accept a pull payment with TabaPay
  slug: tabapay-pull-payment
  url: https://artifacts.apis.io/tabapay/skills/tabapay-pull-payment.md
- name: Send an instant payout (push to card) with TabaPay
  slug: tabapay-push-to-card
  url: https://artifacts.apis.io/tabapay/skills/tabapay-push-to-card.md
slug: tabapay
tags:
- Company
- Fintech
- Payments
- Instant Payments
- Money Movement
- Payouts
- Cards
- Real-Time Payments
- ACH
website: https://tabapay.com
---
