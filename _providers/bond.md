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
    agent_skills: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 0
  name: Bond Agentic Access
  operation_count: 71
  slug: bond-agentic-access
  summary_line: 71 operations · 44 acting
api_count: 18
apis:
- description: Create, retrieve, update, and delete individual consumer customer resources for a brand and run Know-Your-Customer (KYC) identity verification against them. Endpoints start and retrieve KYC status, re
  name: Bond Customers & KYC API
  slug: bond-customers-kyc-api
- description: 'Manage commercial customer entities for embedded business banking — create and update businesses, business addresses, and beneficial owners with their addresses, then run Know-Your-Business (KYB) and '
  name: Bond Businesses & KYB API
  slug: bond-businesses-kyb-api
- baseURL: https://api.bond.tech/api/v0.1/
  baseurl_source: declared
  description: Issue and manage physical, virtual, debit, secured charge, and credit-builder cards. Create cards and card accounts, retrieve and update card details, reissue and activate physical cards, close cards,
  name: Bond Cards API
  phrasing_intents:
  - id: post_cards
    intent: Create a card and card account
    question: How do I issue a new card and card account to a customer?
  - id: get_cards
    intent: List cards
    question: Which cards have been issued to a customer?
  - id: get_cards_id
    intent: Get a card
    question: What are the details of a specific card?
  - id: patch_cards
    intent: Update a card
    question: How do I change a card's status?
  - id: post_cards_activate
    intent: Activate a physical card
    question: How do I activate a physical card once it arrives?
  - id: post_cards_close
    intent: Close a card
    question: How do I close a card?
  - id: post_cards_reissue
    intent: Reissue a card
    question: How do I reissue a card that was lost or stolen?
  phrasing_ops: 7
  slug: bond-cards-api
- description: 'Open and manage consumer and commercial deposit accounts, credit accounts, and security-deposit accounts, with documented account types, account states, and account lifecycle management. Generate and '
  name: Bond Accounts & Statements API
  slug: bond-accounts-statements-api
- description: Move money between accounts with ACH transfers and account-to-account fund transfers, and link and manage external bank accounts using Plaid before initiating transfers. Documents the ACH transfer mod
  name: Bond Transfers API
  slug: bond-transfers-api
- description: 'Retrieve all transactions available to a brand with pagination and optional filtering, and fetch details for a single transaction by id. Documents the transaction lifecycle and states, payment types, '
  name: Bond Ledger (Transactions) API
  slug: bond-ledger-transactions-api
- baseURL: https://api.bond.tech/api/v0.1/
  baseurl_source: declared
  description: Open and service credit accounts for credit-builder and secured charge card programs — submit credit applications, surface credit-account data to customers, handle instant funding for credit-builder c
  name: Bond Credit API
  phrasing_intents:
  - id: post-credit-applications
    intent: Start a credit application
    question: How do I start a credit application for a customer?
  - id: get-credit-applications
    intent: List credit applications
    question: Which customers have applied for credit?
  - id: get-credit-applications-id
    intent: Get a credit application
    question: What are the details of a credit application?
  - id: patch-credit-applications
    intent: Update a credit application
    question: Can I update a credit application before it's submitted?
  - id: get-adverse-actions
    intent: List adverse actions on a credit application
    question: Has a credit application been flagged with adverse actions?
  - id: credit-applications-submit
    intent: Submit a credit application
    question: How do I submit a credit application?
  phrasing_ops: 6
  slug: bond-credit-api
- baseURL: https://api.bond.tech/api/v0.1/
  baseurl_source: declared
  description: 'Subscribe to and manage webhook event notifications so applications react in real time to KYC/KYB status changes, card events, transactions, and account activity. Create, retrieve, update, and delete '
  name: Bond Webhooks API
  phrasing_intents:
  - id: post_webhooks
    intent: Subscribe to webhook events
    question: How do I start receiving webhook events for certain events?
  - id: get_webhooks
    intent: List webhook subscriptions
    question: Which webhook subscriptions are configured on my account?
  - id: patch_webhooks
    intent: Update a webhook subscription
    question: Can I change the URL a webhook posts to?
  - id: delete_webhooks
    intent: Remove a webhook subscription
    question: How do I stop a webhook from receiving events?
  phrasing_ops: 4
  slug: bond-webhooks-api
- description: 'Sandbox-only endpoints for deterministically testing banking flows before going live — simulate a card transaction authorization, simulate transaction settlement, and force KYC pass or fail outcomes, '
  name: Bond Simulation (Sandbox) API
  slug: bond-simulation-api
- baseURL: https://api.bond.tech/api/v0.1/
  baseurl_source: declared
  description: The Accounts API from Bond — 4 operation(s) for accounts.
  name: Bond Accounts API
  phrasing_intents:
  - id: get-accounts
    intent: List accounts
    question: Which accounts exist in my program?
  - id: post-accounts
    intent: Create an account
    question: How do I open a new account for a customer?
  - id: post-accounts-ptoken
    intent: Create an account from a processor token
    question: Can I create an account from a processor token?
  - id: get-accounts-by-id
    intent: Get an account
    question: What are the details of a specific account?
  - id: patch-accounts
    intent: Update an account
    question: Can I change an account's status?
  - id: close-accounts
    intent: Close an account
    question: How do I close an account?
  phrasing_ops: 6
  slug: bond-accounts-api
- baseURL: https://api.bond.tech/api/v0.1/
  baseurl_source: declared
  description: The Beneficial owners address API from Bond — 2 operation(s) for beneficial owners address.
  name: Bond Beneficial owners address API
  phrasing_intents:
  - id: get_beneficial_owner_addresses
    intent: List a beneficial owner's addresses
    question: What addresses are on file for a beneficial owner?
  - id: post_beneficial_owner_addresses
    intent: Add an address to a beneficial owner
    question: How do I add a mailing or physical address for a beneficial owner?
  - id: get_beneficial_owner_address
    intent: Get one address of a beneficial owner
    question: What does one address belong to a beneficial owner of a business?
  - id: delete_beneficial_owner_address
    intent: Delete an address on a beneficial owner
    question: How do I remove an address from a beneficial owner?
  - id: patch_beneficial_owner_address
    intent: Update a beneficial owner address
    question: Can I change the zip code on a beneficial owner's address?
  phrasing_ops: 5
  slug: bond-beneficial-owners-address-api
- baseURL: https://api.bond.tech/api/v0.1/
  baseurl_source: declared
  description: The Beneficial owners API from Bond — 3 operation(s) for beneficial owners.
  name: Bond Beneficial owners API
  phrasing_intents:
  - id: get_beneficial_owners
    intent: List a business's beneficial owners
    question: Who are the beneficial owners of a company?
  - id: post_beneficial_owners
    intent: Add a beneficial owner
    question: How do I add an owner with a beneficial stake to a business?
  - id: get_beneficial_owner
    intent: Get one beneficial owner
    question: What are the details of a specific owner of a business?
  - id: delete_beneficial_owner
    intent: Remove a beneficial owner
    question: How do I remove an owner with a beneficial stake?
  - id: patch_beneficial_owner
    intent: Update a beneficial owner
    question: Can I change an owner's name or date of birth?
  - id: get_beneficial_owner_kyc
    intent: Check a beneficial owner's KYC status
    question: Has a beneficial owner passed KYC verification?
  - id: post_beneficial_owner_kyc
    intent: Start KYC verification for an owner
    question: How do I verify an owner's identity for a KYC program?
  phrasing_ops: 7
  slug: bond-beneficial-owners-api
- baseURL: https://api.bond.tech/api/v0.1/
  baseurl_source: declared
  description: The Business address API from Bond — 2 operation(s) for business address.
  name: Bond Business address API
  phrasing_intents:
  - id: get_business_addresses
    intent: List a business's addresses
    question: What addresses are on file for a business?
  - id: post_business_addresses
    intent: Add an address to a business
    question: How do I add a mailing address to a business?
  - id: get_business_address
    intent: Get one address on a business
    question: Can I pull a single registered address for a business?
  - id: delete_business_address
    intent: Delete an address record for a business
    question: How do I remove a registered address from a business?
  - id: patch_business_address
    intent: Update a business address
    question: How do I correct the zip code on a business address?
  phrasing_ops: 5
  slug: bond-business-address-api
- baseURL: https://api.bond.tech/api/v0.1/
  baseurl_source: declared
  description: The Businesses API from Bond — 2 operation(s) for businesses.
  name: Bond Businesses API
  phrasing_intents:
  - id: get_businesses
    intent: List businesses
    question: Which businesses are registered under a brand?
  - id: post_businesses
    intent: Create a business
    question: How do I add a new business to a brand?
  - id: get_business
    intent: Retrieve a business
    question: What are the details of one business?
  - id: delete_business
    intent: Delete a business
    question: How do I remove a business from a brand?
  - id: patch_business
    intent: Update a business
    question: How do I change a business's phone number or email?
  phrasing_ops: 5
  slug: bond-businesses-api
- baseURL: https://api.bond.tech/api/v0.1/
  baseurl_source: declared
  description: The Card restrictions API from Bond — 2 operation(s) for card restrictions.
  name: Bond Card restrictions API
  phrasing_intents:
  - id: get_cards_restrictions
    intent: List restrictions on a card
    question: What restrictions are currently on a card?
  - id: post_cards_restrictions
    intent: Add a restriction to a card
    question: How do I cap a card's purchase amount?
  - id: get_cards_restrictions_id
    intent: Get one restriction on a card
    question: What are the details of a single restriction on a card?
  - id: patch_cards_restrictions
    intent: Change a restriction on a card
    question: Can I raise the purchase limit on an existing card restriction?
  - id: delete_cards_restrictions
    intent: Remove a restriction from a card
    question: How do I lift a restriction from a card?
  phrasing_ops: 5
  slug: bond-card-restrictions-api
- baseURL: https://api.bond.tech/api/v0.1/
  baseurl_source: declared
  description: The Customers API from Bond — 3 operation(s) for customers.
  name: Bond Customers API
  phrasing_intents:
  - id: get_customers
    intent: List customers
    question: Which customers are in my studio?
  - id: post_customers
    intent: Create a customer
    question: How do I add a new customer to the studio?
  - id: get_customers_id
    intent: Retrieve a customer
    question: What are the details of one customer?
  - id: patch_customers
    intent: Update a customer
    question: How do I change a customer's phone number?
  - id: delete_customers
    intent: Delete a customer
    question: How do I remove a customer from the studio?
  phrasing_ops: 5
  slug: bond-customers-api
- baseURL: https://api.bond.tech/api/v0.1/
  baseurl_source: declared
  description: The KYB API from Bond — 3 operation(s) for kyb.
  name: Bond KYB API
  phrasing_intents:
  - id: get_kyb
    intent: Check a business's KYB verification status
    question: Has the business's KYB verification been completed?
  - id: post_kyb
    intent: Start KYB verification for a business
    question: How do I start KYB verification for a company?
  - id: post_kyb_2
    intent: Start v2 KYB verification on a program
    question: How do I start v2 KYB verification for a business on a program?
  - id: post_kyb_resume
    intent: Resume a v2 KYB verification
    question: How do I resume a v2 KYB inquiry that was paused?
  phrasing_ops: 4
  slug: bond-kyb-api
- baseURL: https://api.bond.tech/api/v0.1/
  baseurl_source: declared
  description: The KYC API from Bond — 2 operation(s) for kyc.
  name: Bond KYC API
  phrasing_intents:
  - id: post_resume_payload
    intent: Resume a Persona KYC inquiry
    question: How do I get a new session token for a Persona KYC inquiry that expired?
  - id: post_verification_kyc
    intent: Start KYC verification for a customer
    question: How do I start KYC verification for a customer?
  - id: get_verification_kyc
    intent: Check a customer's KYC status
    question: Has a customer passed KYC yet?
  phrasing_ops: 3
  slug: bond-kyc-api
- baseURL: https://api.bond.tech/api/v0.1/
  baseurl_source: declared
  description: The Simulate API from Bond — 4 operation(s) for simulate.
  name: Bond Simulate API
  phrasing_intents:
  - id: post_authorization
    intent: Simulate a card transaction
    question: How do I simulate a card transaction on a test card?
  - id: post_simulate_kyc_fail
    intent: Simulate a KYC failure
    question: How do I test a card program's handling of a KYC rejection?
  - id: post_simulate_kyc_pass
    intent: Simulate a KYC approval
    question: How do I test a card program's handling of a successful KYC check?
  - id: post_settle
    intent: Simulate transaction settlement
    question: How do I settle a transaction I simulated earlier?
  phrasing_ops: 4
  slug: bond-simulate-api
- baseURL: https://api.bond.tech/api/v0.1/
  baseurl_source: declared
  description: The Statements API from Bond — 2 operation(s) for statements.
  name: Bond Statements API
  phrasing_intents:
  - id: get-statements
    intent: List an account's statements
    question: What statements have been issued for an account?
  - id: get-statements-yyyy-mm
    intent: Get an account statement for a month
    question: Can I fetch one statement by year and month?
  phrasing_ops: 2
  slug: bond-statements-api
- baseURL: https://api.bond.tech/api/v0.1/
  baseurl_source: declared
  description: The Transactions API from Bond — 2 operation(s) for transactions.
  name: Bond Transactions API
  phrasing_intents:
  - id: get_transactions
    intent: List a brand's ledger transactions
    question: What transactions has a customer made on my brand?
  - id: get_transaction_id
    intent: Get a ledger transaction
    question: What are the details of one transaction?
  phrasing_ops: 2
  slug: bond-transactions-api
- baseURL: https://api.bond.tech/api/v0.1/
  baseurl_source: declared
  description: The Transfer API from Bond — 1 operation(s) for transfer.
  name: Bond Transfer API
  phrasing_intents:
  - id: post-transfer
    intent: Transfer money between accounts
    question: How do I move money from one account to another?
  phrasing_ops: 1
  slug: bond-transfer-api
artifact_total: 65
asyncapis:
- description: ''
  name: Bond Webhooks
  slug: bond-webhooks
common:
- group: other
  href: https://artifacts.apis.io/bond/capabilities/bond-capability-edges.yml
  title: Bond Business Capability Map
  type: CapabilityMap
  url: capabilities/bond-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bond/agentic-access/bond-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bond-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/bond/rules/bond-rules.yml
  title: ''
  type: Spectral
  url: rules/bond-rules.yml
- group: design
  href: https://artifacts.apis.io/bond/json-ld/bond-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bond-context.jsonld
- group: design
  href: https://artifacts.apis.io/bond/vocabulary/bond-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bond-vocabulary.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.bond.tech/security
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bond.tech/
- group: design
  href: https://artifacts.apis.io/bond/errors/bond-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bond-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/bond/llms/bond-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bond-llms.txt
- group: other
  href: https://artifacts.apis.io/bond/hosts/bond-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bond-hosts.yml
- group: other
  href: https://artifacts.apis.io/bond/vendors/bond-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bond-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bond/security/bond-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bond-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.bond.tech
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.bond.tech
- group: start
  title: ''
  type: Login
  url: https://portal.bond.tech
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bond.tech/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.bond.tech/reference/intro
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bond.tech/docs/overview
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bond-tech
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bondfintech
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bond.tech/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bond.tech/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/bond-technologies/workspace/bond-api
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.bond.tech/llms.txt
- group: auth
  href: https://artifacts.apis.io/bond/security/bond-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bond-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bond/authentication/bond-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bond-authentication.yml
- group: operate
  href: https://artifacts.apis.io/bond/changelog/bond-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bond-changelog.yml
- group: design
  href: https://artifacts.apis.io/bond/errors/bond-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/bond-error-codes.yml
- group: build
  href: https://artifacts.apis.io/bond/errors/bond-ach-return-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/bond-ach-return-codes.yml
- group: design
  href: https://artifacts.apis.io/bond/conventions/bond-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bond-conventions.yml
- group: design
  href: https://artifacts.apis.io/bond/lifecycle/bond-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bond-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/bond/sandbox/bond-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/bond-sandbox.yml
- group: design
  href: https://artifacts.apis.io/bond/asyncapi/bond-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bond-webhooks.yml
- group: design
  href: https://artifacts.apis.io/bond/components/bond-components.yml
  title: ''
  type: Components
  url: components/bond-components.yml
- group: design
  href: https://artifacts.apis.io/bond/data-model/bond-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bond-data-model.yml
- group: design
  href: https://artifacts.apis.io/bond/conformance/bond-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bond-conformance.yml
- group: company
  title: ''
  type: Website
  url: https://bond.tech/
created: '2026-07-17'
description: Bond Financial Technologies is an enterprise-grade banking-as-a-service (BaaS) and embedded finance platform that lets software companies and fintechs embed financial products directly into their applications through a single REST API. The platform covers consumer and commercial deposit accounts, credit-builder and secured charge cards, debit and virtual card issuing and management, money movement (ACH and account-to-account transfers, external-account linking via Plaid), a transaction ledger, statements, identity verification (KYC, KYB, and beneficial-owner verification powered by Persona), webhook event subscriptions, and a full sandbox with simulation endpoints for authorizations, settlements, and KYC/KYB scenarios. Bond exposes API-key authenticated endpoints under api.bond.tech with pre-integrated bank partnerships. Bond was acquired by FIS in June 2023; its developer documentation remains live at docs.bond.tech. Surfaced originally as a portfolio company of Canaan Partners
  and enriched here from Bond's public developer documentation.
image: https://cdn.prod.website-files.com/5ede8b305ed324245dbaf418/60f9b479c42dd4be9f152c3e_Frame%2018.png
json_schemas:
- name: account
  property_count: 16
  slug: bond-account-docs
- name: account-patch
  property_count: 1
  slug: bond-account-patch
- name: account-write
  property_count: 5
  slug: bond-account-write
- name: Address
  property_count: 8
  slug: bond-address
- name: AdverseActionsGet
  property_count: 6
  slug: bond-adverse-actions-get
- name: all-webhook
  property_count: 9
  slug: bond-all-webhooks
- name: BeneficialOwnerAddressPatchSerializer
  property_count: 8
  slug: bond-beneficial-owner-address-patch-serializer
- name: BeneficialOwnerPostSerializer
  property_count: 5
  slug: bond-beneficial-owner-post-serializer
- name: BusinessesPatchSerializer
  property_count: 11
  slug: bond-businesses-patch-serializer
- name: BusinessesPostSerializer
  property_count: 13
  slug: bond-businesses-post-serializer
- name: card-reissue
  property_count: 2
  slug: bond-card-reissue
- name: card-restriction
  property_count: 6
  slug: bond-card-restriction
- name: card-restriction-write
  property_count: 2
  slug: bond-card-restriction-write
- name: card
  property_count: 13
  slug: bond-card
- name: card-write-patch
  property_count: 1
  slug: bond-card-write-patch
- name: card-write-post
  property_count: 4
  slug: bond-card-write-post
- name: CreditApplicationGetMultiple
  property_count: 2
  slug: bond-credit-application-get-multiple
- name: credit-application-patch
  property_count: 1
  slug: bond-credit-application-patch
- name: credit-application
  property_count: 7
  slug: bond-credit-application
- name: credit-application-write
  property_count: 2
  slug: bond-credit-application-write
- name: customer-patch
  property_count: 9
  slug: bond-customer-patch
- name: Customer
  property_count: 14
  slug: bond-customer
- name: customer-write
  property_count: 11
  slug: bond-customer-write
- name: KYBPostSerializer
  property_count: 2
  slug: bond-kybpost-serializer
- name: kyc
  property_count: 2
  slug: bond-kyc
- name: KYCPostPayload
  property_count: 8
  slug: bond-kycpost-payload
- name: PaginatedTransactions
  property_count: 5
  slug: bond-paginated-transactions
- name: settle
  property_count: 2
  slug: bond-settle
- name: simulate
  property_count: 10
  slug: bond-simulate
- name: statement
  property_count: 8
  slug: bond-statement
- name: TransactionSchema
  property_count: 13
  slug: bond-transaction-schema
- name: transfer
  property_count: 10
  slug: bond-transfer
- name: transfer-write
  property_count: 5
  slug: bond-transfer-write
- name: webhook-patch
  property_count: 5
  slug: bond-webhook-patch
- name: webhook-post
  property_count: 5
  slug: bond-webhook-post
- name: webhook
  property_count: 1
  slug: bond-webhook
jsonld:
- class_count: 46
  name: Bond Context
  property_count: 115
  slug: bond-context
layout: provider
modified: '2026-07-23'
name: Bond
nav: Providers
network: true
overview: 'Bond publishes 18 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Cards API, Credit API, Webhooks API, and 19 more. Tagged areas include Company, United States, Banking as a Service, Embedded Finance, and Fintech.


  The Bond catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Bond''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, sandbox, and 31 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Bond API Rules
  rule_count: 10
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 2
  slug: bond-rules
score:
  band: developing
  composite: 51.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 19.5
      score: 24.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.7
  coverage:
    artifact_dirs: 33
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 28.7
    contract_governance: 35.6
    contract_quality: 76.6
    developer_ergonomics: 51.2
    discoverability: 78.6
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 51.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bond/bond-2026-07-25T203549.png
security:
- kind: authentication
  name: Bond Authentication
  slug: bond-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Bond Domain Security
  slug: bond-domain-security
  summary_line: TLSv1.3
- kind: trust-center
  name: Bond Trust Center
  slug: bond-trust-center
  summary_line: SOC 2, PCI DSS
slug: bond
tags:
- Company
- United States
- Banking as a Service
- Embedded Finance
- Fintech
- Payments
- Card Issuing
- Deposit Accounts
- Money Movement
- ACH
- KYC
- KYB
- Credit
- Open Finance
website: https://www.bond.tech
---
