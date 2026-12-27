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
  band: agent-aware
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://revamp-api.edfapay.com
  baseurl_source: declared
  description: Branch Management APIs
  name: EdfaPay, Inc. Branch Management API
  phrasing_intents:
  - id: editBranch
    intent: Update an existing branch
    question: How do I rename an existing branch or change its address?
  - id: createBranch
    intent: Create a new branch
    question: How do I open a new branch for my business?
  - id: batchDeleteBranches_1
    intent: Delete several branches at once
    question: Can I remove multiple branches in one request?
  - id: getBranchById
    intent: Get a branch's details
    question: What are the details of one branch?
  - id: deleteBranch
    intent: Delete a branch
    question: How do I permanently remove a branch?
  - id: searchBranches_1
    intent: Search branches
    question: How do I find branches by name or city?
  phrasing_ops: 6
  slug: edfapay-inc-branch-management-api
- baseURL: https://revamp-api.edfapay.com
  baseurl_source: declared
  description: Merchant Management APIs
  name: EdfaPay, Inc. Merchant Management API
  phrasing_intents:
  - id: editMerchant
    intent: Update a merchant's profile
    question: How do I change a merchant's name or country?
  - id: createMerchant
    intent: Create a new merchant
    question: How do I onboard a new merchant?
  - id: batchDeleteMerchants
    intent: Delete several merchants at once
    question: Can I remove many merchants in one request?
  - id: getMerchantById
    intent: Get a merchant's details
    question: What are the details of a specific merchant?
  - id: deleteMerchant
    intent: Delete a merchant
    question: How do I permanently remove a merchant?
  - id: searchMerchants
    intent: Search merchants
    question: Which merchants match a search?
  phrasing_ops: 6
  slug: edfapay-inc-merchant-management-api
- baseURL: https://revamp-api.edfapay.com
  baseurl_source: declared
  description: Partner Management APIs
  name: EdfaPay, Inc. Partner Management API
  phrasing_intents:
  - id: editPartner
    intent: Update a partner's details
    question: Can I change a partner's name, email or address?
  - id: createPartner
    intent: Create a partner
    question: How do I add a new partner to the platform?
  - id: batchDeletePartners
    intent: Delete several partners at once
    question: Can I remove multiple partners in one request?
  - id: getPartnerById
    intent: Get a partner's details
    question: What are the details of a specific partner?
  - id: deletePartner
    intent: Delete a partner
    question: How do I remove a partner from the platform?
  - id: searchPartners
    intent: Search partners
    question: Which partners match a name or email?
  phrasing_ops: 6
  slug: edfapay-inc-partner-management-api
- baseURL: https://revamp-api.edfapay.com
  baseurl_source: declared
  description: The Payment API from EdfaPay, Inc. — 1 operation(s) for payment.
  name: EdfaPay, Inc. Payment API
  phrasing_intents:
  - id: postPaymentInitiate
    intent: Start a payment transaction
    question: How do I start a payment for a customer through Edfapay?
  phrasing_ops: 1
  slug: edfapay-inc-payment-api
- baseURL: https://revamp-api.edfapay.com
  baseurl_source: declared
  description: Role Management APIs
  name: EdfaPay, Inc. Role Management API
  phrasing_intents:
  - id: getRoleById
    intent: Get a role by ID
    question: What permissions does a given role grant?
  - id: editRole
    intent: Update a role
    question: Can I rename a role or change its permissions?
  - id: deleteRole
    intent: Delete a role
    question: Can I delete a role I no longer use?
  - id: createRole
    intent: Create a role
    question: How do I create a new role with specific permissions?
  - id: batchDeleteBranches
    intent: Delete several branches at once
    question: Can I remove multiple branches in one request?
  - id: searchRoless
    intent: Search roles
    question: Which roles match a search criteria?
  phrasing_ops: 6
  slug: edfapay-inc-role-management-api
- baseURL: https://revamp-api.edfapay.com
  baseurl_source: declared
  description: Transaction Management APIs
  name: EdfaPay, Inc. Transaction Management API
  phrasing_intents:
  - id: getTransactionDetailsById
    intent: Get full details of a transaction
    question: What are the full details of a transaction by its ID?
  - id: getTransactionReceiptById
    intent: Get a transaction receipt
    question: Can I retrieve the receipt for a transaction by its ID?
  - id: getAllCoding
    intent: List transaction coding
    question: What transaction codes are available?
  - id: searchBranches
    intent: Search transactions
    question: How do I search transactions by criteria?
  - id: getTransaction
    intent: Check if a transaction exists
    question: Has a transaction with a given request ID already been processed?
  - id: getSoftPosSummary
    intent: Summarize SoftPOS transactions
    question: How many SoftPOS transactions were processed in the last few days?
  - id: getSoftPosSummaryByTerminalId
    intent: Summarize SoftPOS transactions by terminal
    question: Can I see SoftPOS transaction totals for one terminal?
  - id: getPaymentGatewaySummary
    intent: Summarize payment gateway transactions
    question: How do I get a payment gateway transaction summary?
  phrasing_ops: 8
  slug: edfapay-inc-transaction-management-api
- baseURL: https://revamp-api.edfapay.com
  baseurl_source: declared
  description: User Management APIs
  name: EdfaPay, Inc. User Management API
  phrasing_intents:
  - id: editUser
    intent: Update a user's details
    question: How do I change a user's phone number or roles?
  - id: batchDeleteUsers
    intent: Delete several users at once
    question: Can I remove many users in one request?
  - id: getUserById
    intent: Get a user's details
    question: What are the details of a specific user?
  - id: deleteUser
    intent: Delete a user
    question: How do I remove a single user?
  - id: searchUsers
    intent: Search users
    question: How do I find users matching a search criteria?
  phrasing_ops: 5
  slug: edfapay-inc-user-management-api
artifact_total: 22
asyncapis:
- description: ''
  name: Edfapay Inc Webhooks
  slug: edfapay-inc-webhooks
collections:
- collection_type: open
  name: Edfapay Payment Gateway Branch Management API
  slug: open-edfapay-inc-branch-management-api
- collection_type: open
  name: Edfapay Payment Gateway Branch Management Merchant Management API
  slug: open-edfapay-inc-merchant-management-api
- collection_type: open
  name: Edfapay Payment Gateway Branch Management Partner Management API
  slug: open-edfapay-inc-partner-management-api
- collection_type: open
  name: Edfapay Gateway Branch Management Payment API
  slug: open-edfapay-inc-payment-api
- collection_type: open
  name: Edfapay Payment Gateway Branch Management Role Management API
  slug: open-edfapay-inc-role-management-api
- collection_type: open
  name: Edfapay Payment Gateway Branch Management Transaction Management API
  slug: open-edfapay-inc-transaction-management-api
- collection_type: open
  name: Edfapay Payment Gateway Branch Management User Management API
  slug: open-edfapay-inc-user-management-api
common:
- group: other
  href: https://artifacts.apis.io/edfapay-inc/capabilities/edfapay-inc-capability-edges.yml
  title: EdfaPay Business Capability Map
  type: CapabilityMap
  url: capabilities/edfapay-inc-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/edfapay-inc/overlays/edfapay-inc-revamp-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/edfapay-inc-revamp-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://edfapay.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://edfapay.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.edfapay.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.edfapay.com/v2.0/reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.edfapay.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://edfapay.com/new-technical/
- group: company
  title: ''
  type: Blog
  url: https://edfapay.com/our-blog/
- group: start
  title: ''
  type: SignUp
  url: https://app.edfapay.com/sign-up/
- group: start
  title: ''
  type: Login
  url: https://app.edfapay.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://edfapay.com/terms_conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://edfapay.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/edfapay
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/21813149/2s9Y5SX6Xs
- group: build
  href: https://artifacts.apis.io/edfapay-inc/packages/edfapay-inc-packages.yml
  title: ''
  type: SDKs
  url: packages/edfapay-inc-packages.yml
- group: build
  href: https://artifacts.apis.io/edfapay-inc/packages/edfapay-inc-packages.yml
  title: ''
  type: Packages
  url: packages/edfapay-inc-packages.yml
- group: agent
  href: https://artifacts.apis.io/edfapay-inc/llms/edfapay-inc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/edfapay-inc-llms.txt
- group: agent
  href: https://artifacts.apis.io/edfapay-inc/mcp/edfapay-inc-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/edfapay-inc-mcp.yml
- group: auth
  href: https://artifacts.apis.io/edfapay-inc/authentication/edfapay-inc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/edfapay-inc-authentication.yml
- group: design
  href: https://artifacts.apis.io/edfapay-inc/conventions/edfapay-inc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/edfapay-inc-conventions.yml
- group: design
  href: https://artifacts.apis.io/edfapay-inc/conformance/edfapay-inc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/edfapay-inc-conformance.yml
- group: auth
  href: https://artifacts.apis.io/edfapay-inc/conformance/edfapay-inc-conformance.yml
  title: ''
  type: Compliance
  url: conformance/edfapay-inc-conformance.yml
- group: auth
  href: https://artifacts.apis.io/edfapay-inc/security/edfapay-inc-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/edfapay-inc-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/edfapay-inc/security/edfapay-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edfapay-inc-domain-security.yml
- group: design
  href: https://artifacts.apis.io/edfapay-inc/lifecycle/edfapay-inc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/edfapay-inc-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/edfapay-inc/sandbox/edfapay-inc-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/edfapay-inc-sandbox.yml
- group: design
  href: https://artifacts.apis.io/edfapay-inc/components/edfapay-inc-components.yml
  title: ''
  type: Components
  url: components/edfapay-inc-components.yml
- group: design
  href: https://artifacts.apis.io/edfapay-inc/data-model/edfapay-inc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/edfapay-inc-data-model.yml
- group: design
  href: https://artifacts.apis.io/edfapay-inc/asyncapi/edfapay-inc-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/edfapay-inc-webhooks.yml
- group: design
  href: https://artifacts.apis.io/edfapay-inc/errors/edfapay-inc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/edfapay-inc-problem-types.yml
- group: build
  href: https://artifacts.apis.io/edfapay-inc/errors/edfapay-inc-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/edfapay-inc-decline-codes.yml
- group: agent
  href: https://artifacts.apis.io/edfapay-inc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/edfapay-inc/privacy/edfapay-inc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/edfapay-inc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/edfapay-inc/compliance/edfapay-inc-compliance.yml
  title: ''
  type: Attestations
  url: compliance/edfapay-inc-compliance.yml
created: '2026-07-17'
description: EdfaPay is a Saudi fintech and payment-technology company offering a developer-friendly payment platform across the GCC region. Its products include a hosted Checkout and Server-to-Server (S2S) payment gateway, SoftPOS tap-to-pay technology that turns mobile devices into card readers, merchant onboarding, payouts, e-invoicing, and white-label solutions for banks and partners. The gateway supports Visa, Mastercard, MADA, Apple Pay and STC Pay with 3D Secure, webhooks, refunds and recurring payments, on PCI-DSS certified infrastructure. EdfaPay was added to the API Evangelist network as a portfolio company of 500 Global and enriched from its public developer documentation, OpenAPI definitions and SDKs.
image: https://files.readme.io/89700fae642aef272b5162ed82daf2f2ececcb418693c2307830e1a0e3f7fa2e-EdfaPay-Logo.svg
layout: provider
modified: '2026-07-19'
name: EdfaPay
nav: Providers
network: true
overview: 'EdfaPay publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including EdfaPay, Inc. Branch Management API, EdfaPay, Inc. Merchant Management API, EdfaPay, Inc. Partner Management API, and 4 more. Tagged areas include Company, Payments, Payment Gateway, Fintech, and SoftPOS.


  The EdfaPay catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  EdfaPay''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 28 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: EdfaPay API Rules
  rule_count: 57
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 7
  slug: edfapay-inc-rules
score:
  band: developing
  composite: 50.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 19.5
      score: 34.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.79
  coverage:
    artifact_dirs: 32
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 31.8
    contract_quality: 58.6
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 50.8
  provenance:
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
    score: 34.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/edfapay-inc/edfapay-inc-2026-07-25T212824.png
security:
- kind: authentication
  name: EdfaPay Authentication
  slug: edfapay-inc-authentication
  summary_line: apiKey/signature · 2 schemes
- kind: domain-security
  name: EdfaPay Domain Security
  slug: edfapay-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: EdfaPay Trust Center
  slug: edfapay-inc-trust-center
  summary_line: PCI DSS
skill_count: 3
skills:
- name: Accept an EdfaPay payment
  slug: edfapay-inc-accept-a-payment
  url: https://artifacts.apis.io/edfapay-inc/skills/edfapay-inc-accept-a-payment.md
- name: Onboard an EdfaPay merchant
  slug: edfapay-inc-onboard-merchant
  url: https://artifacts.apis.io/edfapay-inc/skills/edfapay-inc-onboard-merchant.md
- name: Reconcile EdfaPay transactions
  slug: edfapay-inc-reconcile-transactions
  url: https://artifacts.apis.io/edfapay-inc/skills/edfapay-inc-reconcile-transactions.md
slug: edfapay-inc
tags:
- Company
- Payments
- Payment Gateway
- Fintech
- SoftPOS
- Apple Pay
- Saudi Arabia
- Merchant Onboarding
- MENA
website: https://edfapay.com
---
