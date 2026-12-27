---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://openapi.n3xt.io
  baseurl_source: declared
  description: The Approvals API from N3XT — 2 operation(s) for approvals.
  name: N3XT Approvals API
  phrasing_intents:
  - id: GetById
    intent: Get an approval request
    question: What is the status of a specific approval request?
  - id: UpdateStatus
    intent: Approve or decline an approval request
    question: How do I approve a payment approval request?
  - id: List
    intent: List approval requests
    question: Which approval requests do I need to review?
  phrasing_ops: 3
  slug: n3xt-approvals-api
- baseURL: https://openapi.n3xt.io
  baseurl_source: declared
  description: The Businesses API from N3XT — 2 operation(s) for businesses.
  name: N3XT Businesses API
  phrasing_intents:
  - id: GetBusinesses
    intent: Find businesses
    question: How do I find a business by name?
  - id: GetBusinessByID
    intent: Get a business
    question: How do I look up one business by ID?
  phrasing_ops: 2
  slug: n3xt-businesses-api
- baseURL: https://openapi.n3xt.io
  baseurl_source: declared
  description: The Contacts API from N3XT — 2 operation(s) for contacts.
  name: N3XT Contacts API
  phrasing_intents:
  - id: ListContacts
    intent: List my contacts
    question: Which contacts do I have saved for my bank account?
  - id: CreateContact
    intent: Create a contact
    question: How do I add a new contact to my account?
  - id: DeleteContact
    intent: Delete a contact
    question: How do I remove a contact from my account?
  phrasing_ops: 3
  slug: n3xt-contacts-api
- baseURL: https://openapi.n3xt.io
  baseurl_source: declared
  description: The Ndd Routes API from N3XT — 2 operation(s) for ndd routes.
  name: N3XT Ndd Routes API
  phrasing_intents:
  - id: NDDMint
    intent: Mint NDD tokens into a wallet
    question: How do I mint NDD tokens into a recipient's wallet?
  - id: NDDBurn
    intent: Burn NDD tokens from a wallet
    question: How do I redeem NDD tokens from a wallet?
  phrasing_ops: 2
  slug: n3xt-ndd-routes-api
- baseURL: https://openapi.n3xt.io
  baseurl_source: declared
  description: The Payments API from N3XT — 5 operation(s) for payments.
  name: N3XT Payments API
  phrasing_intents:
  - id: InstantPayment
    intent: Send an instant payment to a business
    question: How do I send an instant payment to another business?
  - id: CreatePaymentRequest
    intent: Request a payment from another business
    question: How do I ask another business to pay me?
  - id: ListPaymentRequests
    intent: List incoming and outgoing payment requests
    question: Which payment requests have I sent or received?
  - id: UpdatePaymentRequestStatus
    intent: Update a payment request's status
    question: How do I accept or decline a payment request?
  - id: GetPaymentRequestById
    intent: Get a payment request by ID
    question: What are the details of a specific payment request?
  - id: ListPayments
    intent: List my payments
    question: What payments have I made?
  - id: GetPaymentById
    intent: Get a payment by ID
    question: What are the details of one payment?
  phrasing_ops: 7
  slug: n3xt-payments-api
- baseURL: https://openapi.n3xt.io
  baseurl_source: declared
  description: The Programmable API from N3XT — 5 operation(s) for programmable.
  name: N3XT Programmable API
  phrasing_intents:
  - id: GetProgrammablePayment
    intent: Get a programmable payment
    question: How do I look up one programmable payment by its ID?
  - id: ListProgrammablePayments
    intent: List programmable payments
    question: Which programmable payments has my business sent or received?
  - id: CreateProgrammablePaymentRequest
    intent: Request a programmable payment
    question: How do I send a programmable payment from my wallet to a counterparty?
  - id: FulfillProgrammablePayment
    intent: Fulfill a programmable payment
    question: How do I mark a programmable payment fulfilled?
  - id: CancelProgrammablePayment
    intent: Cancel a programmable payment
    question: How do I cancel a programmable payment before it is fulfilled?
  - id: UpdatePaymentRequestStatus
    intent: Update a payment request status
    question: How do I change the status of a payment, fulfillment or cancellation request?
  phrasing_ops: 6
  slug: n3xt-programmable-api
- baseURL: https://openapi.n3xt.io
  baseurl_source: declared
  conformant_ops: 2
  description: The System API from N3XT — 2 operation(s) for system.
  name: N3XT System API
  phrasing_intents:
  - id: Status
    intent: Check the API server status
    question: Is the n3xt API server up and responding?
  - id: FullStatus
    intent: Get the full server status
    question: What is the full server status including dependencies?
  phrasing_ops: 2
  slug: n3xt-system-api
- baseURL: https://openapi.n3xt.io
  baseurl_source: declared
  description: The Transfers API from N3XT — 1 operation(s) for transfers.
  name: N3XT Transfers API
  phrasing_intents:
  - id: InternalTransfer
    intent: Transfer money between wallets in my business
    question: How do I move money from one of my business wallets to another?
  phrasing_ops: 1
  slug: n3xt-transfers-api
- baseURL: https://openapi.n3xt.io
  baseurl_source: declared
  description: The Users API from N3XT — 2 operation(s) for users.
  name: N3XT Users API
  phrasing_intents:
  - id: Me
    intent: Get the current user
    question: How do I see the details of the user I'm logged in as?
  - id: User
    intent: Get a user by ID
    question: How do I fetch a user's details when I know their ID?
  phrasing_ops: 2
  slug: n3xt-users-api
- baseURL: https://openapi.n3xt.io
  baseurl_source: declared
  description: The Wallets API from N3XT — 6 operation(s) for wallets.
  name: N3XT Wallets API
  phrasing_intents:
  - id: Wallets
    intent: List my wallets
    question: Which wallets are linked to my account?
  - id: WalletById
    intent: Get a wallet's details
    question: What are the details of one specific wallet?
  - id: GenerateWalletRegistrationMessage
    intent: Generate a registration message for a public wallet
    question: How do I get a registration message for a public wallet?
  - id: RegisterPublicWallet
    intent: Register a public wallet
    question: How do I register a public wallet with a signature?
  - id: ListPublicWalletOnboardingRequests
    intent: List onboarding requests for a public wallet
    question: Which onboarding requests exist for a public wallet address?
  - id: CancelPublicWalletOnboardingRequest
    intent: Cancel a public wallet onboarding request
    question: How do I cancel a public wallet onboarding request?
  phrasing_ops: 6
  slug: n3xt-wallets-api
- baseURL: https://openapi.n3xt.io
  baseurl_source: declared
  description: The Audit Trail API from N3XT — 1 operation(s) for audit trail.
  name: N3XT Audit Trail API
  phrasing_intents:
  - id: List
    intent: List audit trail records
    question: Who changed what in my business wallet recently?
  phrasing_ops: 1
  slug: n3xt-audit-trail-api
artifact_total: 42
collections:
- collection_type: postman
  name: N3XT API Documentation Approvals API
  slug: postman-n3xt-approvals-api
- collection_type: postman
  name: N3XT API Documentation Approvals AuditTrail API
  slug: postman-n3xt-audittrail-api
- collection_type: postman
  name: N3XT API Documentation Approvals Businesses API
  slug: postman-n3xt-businesses-api
- collection_type: postman
  name: N3XT API Documentation Approvals Contacts API
  slug: postman-n3xt-contacts-api
- collection_type: postman
  name: N3XT API Documentation Approvals Ndd Routes API
  slug: postman-n3xt-ndd-routes-api
- collection_type: postman
  name: N3XT API Documentation Approvals Payments API
  slug: postman-n3xt-payments-api
- collection_type: postman
  name: N3XT API Documentation Approvals Programmable API
  slug: postman-n3xt-programmable-api
- collection_type: postman
  name: N3XT API Documentation Approvals System API
  slug: postman-n3xt-system-api
- collection_type: postman
  name: N3XT API Documentation Approvals Transfers API
  slug: postman-n3xt-transfers-api
- collection_type: postman
  name: N3XT API Documentation Approvals Users API
  slug: postman-n3xt-users-api
- collection_type: postman
  name: N3XT API Documentation Approvals Wallets API
  slug: postman-n3xt-wallets-api
- collection_type: open
  name: N3XT API Documentation Approvals API
  slug: open-n3xt-approvals-api
- collection_type: open
  name: N3XT API Documentation Approvals AuditTrail API
  slug: open-n3xt-audittrail-api
- collection_type: open
  name: N3XT API Documentation Approvals Businesses API
  slug: open-n3xt-businesses-api
- collection_type: open
  name: N3XT API Documentation Approvals Contacts API
  slug: open-n3xt-contacts-api
- collection_type: open
  name: N3XT API Documentation Approvals Ndd Routes API
  slug: open-n3xt-ndd-routes-api
- collection_type: open
  name: N3XT API Documentation Approvals Payments API
  slug: open-n3xt-payments-api
- collection_type: open
  name: N3XT API Documentation Approvals Programmable API
  slug: open-n3xt-programmable-api
- collection_type: open
  name: N3XT API Documentation Approvals System API
  slug: open-n3xt-system-api
- collection_type: open
  name: N3XT API Documentation Approvals Transfers API
  slug: open-n3xt-transfers-api
- collection_type: open
  name: N3XT API Documentation Approvals Users API
  slug: open-n3xt-users-api
- collection_type: open
  name: N3XT API Documentation Approvals Wallets API
  slug: open-n3xt-wallets-api
common:
- group: other
  href: https://artifacts.apis.io/n3xt/capabilities/n3xt-capability-edges.yml
  title: N3XT Business Capability Map
  type: CapabilityMap
  url: capabilities/n3xt-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/n3xt/overview
- group: other
  href: https://artifacts.apis.io/n3xt/compliance/n3xt-compliance.yml
  title: ''
  type: Attestations
  url: compliance/n3xt-compliance.yml
- group: company
  title: ''
  type: Website
  url: https://n3xt.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://helpcenter.n3xt.io/
- group: docs
  title: ''
  type: Documentation
  url: https://helpcenter.n3xt.io/
- group: docs
  title: ''
  type: APIReference
  url: https://openapi.n3xt.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://helpcenter.n3xt.io/en/articles/12118191-api-getting-started
- group: operate
  title: ''
  type: Support
  url: https://helpcenter.n3xt.io/en/
- group: company
  title: ''
  type: Blog
  url: https://n3xt.io/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.n3xt.io/application
- group: start
  title: ''
  type: Login
  url: https://app.n3xt.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://n3xt.io/legal/website-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trust.n3xt.io/resources?s=igp2bvcb2ox3cjeerru9qs&name=privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.n3xt.io/
- group: auth
  href: https://artifacts.apis.io/n3xt/security/n3xt-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/n3xt-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://n3xt.io/security
- group: auth
  title: ''
  type: Security
  url: https://trust.n3xt.io/resources?s=a3mbqw7jbnczlhbn9hfm16&name=vulnerability-disclosure-program
- group: auth
  href: https://artifacts.apis.io/n3xt/security/n3xt-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/n3xt-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/n3xt/security/n3xt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/n3xt-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/n3xt/well-known/n3xt-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/n3xt-security.txt
- group: auth
  href: https://artifacts.apis.io/n3xt/authentication/n3xt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/n3xt-authentication.yml
- group: auth
  href: https://artifacts.apis.io/n3xt/scopes/n3xt-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/n3xt-scopes.yml
- group: agent
  href: https://artifacts.apis.io/n3xt/mcp/n3xt-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/n3xt-mcp.yml
- group: agent
  href: https://artifacts.apis.io/n3xt/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/n3xt/well-known/n3xt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/n3xt-well-known.yml
- group: agent
  href: https://artifacts.apis.io/n3xt/llms/n3xt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/n3xt-llms.txt
- group: other
  href: https://artifacts.apis.io/n3xt/overlays/n3xt-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/n3xt-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/n3xt/conformance/n3xt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/n3xt-conformance.yml
- group: design
  href: https://artifacts.apis.io/n3xt/errors/n3xt-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/n3xt-problem-types.yml
- group: design
  href: https://artifacts.apis.io/n3xt/lifecycle/n3xt-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/n3xt-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/n3xt/sandbox/n3xt-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/n3xt-sandbox.yml
- group: design
  href: https://artifacts.apis.io/n3xt/conventions/n3xt-conventions.yml
  title: ''
  type: Conventions
  url: conventions/n3xt-conventions.yml
- group: design
  href: https://artifacts.apis.io/n3xt/data-model/n3xt-data-model.yml
  title: ''
  type: DataModel
  url: data-model/n3xt-data-model.yml
created: '2026-07-17'
description: N3XT is a Wyoming state-chartered Special Purpose Depository Institution (SPDI) offering instant, 24/7/365 USD payment settlement for business-to-business transactions on blockchain rails. Its full-reserve narrow-bank model backs every deposit 1:1 with cash and short-term U.S. Treasuries (no lending), and it issues the N3XT Digital Dollar (NDD) — a bank-regulated tokenized deposit with an on-chain KYC/KYB Identity Passport (NDDID). The N3XT API is a holistic banking API for businesses covering wallets and public-wallet onboarding, instant and programmable payments, payment requests, internal transfers, NDD mint/redeem, contacts, approvals and audit trail. It ships OAuth 2.0 authentication, Beta/Omega test environments, and a first-party hosted MCP server for AI/agent access.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/n3xt.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.n3xt.io over HTTP; 14 tools listed.
  name: N3XT MCP Server
  slug: n3xt
modified: '2026-07-20'
name: N3XT
nav: Providers
network: true
overview: 'N3XT publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Approvals API, Businesses API, Contacts API, and 8 more. Tagged areas include Company, Cryptocurrency, Banking, Payments, and Stablecoins.


  The N3XT catalog on APIs.io includes 1 Spectral governance ruleset.


  N3XT''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 27 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 117
  extends:
  - spectral:oas
  name: N3XT API Rules
  rule_count: 76
  severity_counts:
    error: 59
    hint: 0
    info: 5
    warn: 12
  slug: n3xt-rules
scopes:
- name: N3XT Scopes
  scope_count: 8
  slug: n3xt-scopes
  summary_line: 8 scopes
score:
  band: developing
  composite: 47.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.22
      facet: regulatory
      mean: 20.4
      score: 35.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.54
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 31.8
    contract_quality: 56.0
    developer_ergonomics: 65.7
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 47.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 35.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/n3xt/n3xt-2026-08-07T184554.png
security:
- kind: authentication
  name: N3XT Authentication
  slug: n3xt-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: N3XT Domain Security
  slug: n3xt-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: N3XT Vulnerability Disclosure
  slug: n3xt-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: N3XT Trust Center
  slug: n3xt-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 2
skills:
- name: Create and fulfill a programmable payment with N3XT
  slug: n3xt-request-and-fulfill-programmable-payment
  url: https://artifacts.apis.io/n3xt/skills/n3xt-request-and-fulfill-programmable-payment.md
- name: Send an instant USD payment with N3XT
  slug: n3xt-send-instant-payment
  url: https://artifacts.apis.io/n3xt/skills/n3xt-send-instant-payment.md
slug: n3xt
tags:
- Company
- Cryptocurrency
- Banking
- Payments
- Stablecoins
- Fintech
- Blockchain
- MCP
website: https://n3xt.io
---
