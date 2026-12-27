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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 61.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 1
  name: SumUp Agentic Access
  operation_count: 39
  slug: sumup-agentic-access
  summary_line: 39 operations · 19 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.sumup.com
  baseurl_source: declared
  description: Checkouts represent online payment sessions that you create before attempting to charge a payer. A checkout captures the payment intent, such as the amount, currency, merchant, and optional customer o
  name: SumUp Checkouts API
  phrasing_intents:
  - id: GetPaymentMethods
    intent: List payment methods available for a checkout
    question: Which card and digital wallet payment methods can I offer a customer?
  - id: CreateCheckout
    intent: Create a payment checkout
    question: How do I create a checkout for a customer to pay me?
  - id: ListCheckouts
    intent: List checkouts
    question: Which checkouts have I created?
  - id: GetCheckout
    intent: Retrieve a checkout
    question: Has a customer paid the checkout I sent them?
  - id: ProcessCheckout
    intent: Charge a customer's payment method
    question: How do I charge a customer's card after they pay a checkout?
  - id: DeactivateCheckout
    intent: Deactivate a checkout
    question: Can I cancel a checkout before it is paid?
  - id: CreateApplePaySession
    intent: Create an Apple Pay session for a checkout
    question: How do I start Apple Pay for a checkout in a browser?
  phrasing_ops: 7
  slug: sumup-checkouts-api
- baseURL: https://api.sumup.com
  baseurl_source: declared
  description: 'Allow your regular customers to save their information with the Customers model. This will prevent re-entering payment instrument information for recurring payments on your platform. Depending on the '
  name: SumUp Customers API
  phrasing_intents:
  - id: CreateCustomer
    intent: Save a customer
    question: How do I save a customer's details so I can charge them later?
  - id: GetCustomer
    intent: Look up a saved customer
    question: How do I retrieve a customer I already saved?
  - id: UpdateCustomer
    intent: Update a saved customer
    question: Can I change a saved customer's name or email?
  - id: ListPaymentInstruments
    intent: List a customer's saved cards
    question: Which cards are saved for a customer?
  - id: DeactivatePaymentInstrument
    intent: Remove a saved card
    question: How do I remove a card from a customer's saved instruments?
  phrasing_ops: 5
  slug: sumup-customers-api
- baseURL: https://api.sumup.com
  baseurl_source: declared
  description: Endpoints to manage account members. Members are users that have membership within merchant accounts.
  name: SumUp Members API
  phrasing_intents:
  - id: ListMerchantMembers
    intent: List members of a merchant
    question: Who are the members of my merchant?
  - id: CreateMerchantMember
    intent: Add a member to a merchant
    question: How do I add a new person to my merchant?
  - id: GetMerchantMember
    intent: Get a merchant member
    question: What roles does a specific member have?
  - id: UpdateMerchantMember
    intent: Update a merchant member
    question: How do I change a member's roles?
  - id: DeleteMerchantMember
    intent: Remove a member from a merchant
    question: How do I remove someone from my merchant?
  phrasing_ops: 5
  slug: sumup-members-api
- baseURL: https://api.sumup.com
  baseurl_source: declared
  description: Endpoints to manage user's memberships. Memberships are used to connect the user to merchant accounts and to grant them access to the merchant's resources via roles.
  name: SumUp Memberships API
  phrasing_intents:
  - id: ListMemberships
    intent: List memberships
    question: Which memberships do I have access to?
  phrasing_ops: 1
  slug: sumup-memberships-api
- baseURL: https://api.sumup.com
  baseurl_source: declared
  description: Merchant account represents a single business entity at SumUp.
  name: SumUp Merchants API
  phrasing_intents:
  - id: GetMerchant
    intent: Look up a merchant
    question: How do I look up a merchant's details by its code?
  - id: ListPersons
    intent: List a merchant's persons
    question: Who are the persons linked to a merchant?
  - id: GetPerson
    intent: Look up one person on a merchant
    question: How do I fetch a single person on a merchant account?
  phrasing_ops: 3
  slug: sumup-merchants-api
- baseURL: https://api.sumup.com
  baseurl_source: declared
  description: The Payouts model will allow you to track funds you’ve received from SumUp. You can receive a detailed payouts list with information like dates, fees, references and statuses, using the `List payouts`
  name: SumUp Payouts API
  phrasing_intents:
  - id: ListPayoutsV1
    intent: List payouts and deductions
    question: How much has been paid out to me and what was deducted?
  phrasing_ops: 1
  slug: sumup-payouts-api
- baseURL: https://api.sumup.com
  baseurl_source: declared
  description: A reader represents a device that accepts payments. You can use the SumUp Solo to accept in-person payments.
  name: SumUp Readers API
  phrasing_intents:
  - id: ListReaders
    intent: List card readers on a merchant account
    question: Which card readers are registered to my merchant account?
  - id: CreateReader
    intent: Pair a new card reader to a merchant
    question: How do I pair a new card reader to my account?
  - id: GetReader
    intent: Retrieve a card reader
    question: What is the current status and battery level of one of my readers?
  - id: DeleteReader
    intent: Remove a card reader from a merchant
    question: How do I unpair a card reader I no longer use?
  - id: UpdateReader
    intent: Rename or update a reader
    question: Can I rename a card reader to make it easier to identify?
  - id: CreateReaderCheckout
    intent: Start a payment on a card reader
    question: How do I start a card payment on a reader?
  - id: GetReaderStatus
    intent: Check a reader's status and screen
    question: What screen is my card reader currently showing?
  - id: CreateReaderTerminate
    intent: Cancel a payment on a card reader
    question: How do I cancel a payment that is still waiting on a reader?
  phrasing_ops: 8
  slug: sumup-readers-api
- baseURL: https://api.sumup.com
  baseurl_source: declared
  description: The Receipts model obtains receipt-like details for specific transactions.
  name: SumUp Receipts API
  phrasing_intents:
  - id: GetReceipt
    intent: Get a receipt for a transaction
    question: Can I pull the receipt details for a transaction?
  phrasing_ops: 1
  slug: sumup-receipts-api
- baseURL: https://api.sumup.com
  baseurl_source: declared
  description: Endpoints to manage custom roles. Custom roles allow you to tailor roles from individual permissions to match your needs. Once created, you can assign your custom roles to your merchant account member
  name: SumUp Roles API
  phrasing_intents:
  - id: ListMerchantRoles
    intent: List a merchant's custom roles
    question: Which custom roles have been defined for my merchant?
  - id: CreateMerchantRole
    intent: Create a custom role
    question: How do I create a custom role with specific permissions for my staff?
  - id: GetMerchantRole
    intent: Retrieve a custom role
    question: What permissions does a particular role grant?
  - id: DeleteMerchantRole
    intent: Delete a custom role
    question: Can I remove a custom role I no longer use?
  - id: UpdateMerchantRole
    intent: Update a custom role
    question: Can I change the permissions on an existing role?
  phrasing_ops: 5
  slug: sumup-roles-api
- baseURL: https://api.sumup.com
  baseurl_source: declared
  description: Transactions represent completed or attempted payment operations processed for a merchant account. A transaction contains the core payment result, such as the amount, currency, payment method, creatio
  name: SumUp Transactions API
  phrasing_intents:
  - id: RefundTransaction
    intent: Refund a transaction
    question: How do I refund a customer's card payment?
  - id: GetTransactionV2.1
    intent: Get a transaction
    question: What are the full details of one transaction?
  - id: ListTransactionsV2.1
    intent: List a merchant's transaction history
    question: What transactions have been processed on my account?
  phrasing_ops: 3
  slug: sumup-transactions-api
artifact_total: 143
collections:
- collection_type: open
  name: SumUp REST Checkouts API
  slug: open-sumup-checkouts-api
- collection_type: open
  name: SumUp REST Checkouts Customers API
  slug: open-sumup-customers-api
- collection_type: open
  name: SumUp REST Checkouts Members API
  slug: open-sumup-members-api
- collection_type: open
  name: SumUp REST Checkouts Memberships API
  slug: open-sumup-memberships-api
- collection_type: open
  name: SumUp REST Checkouts Merchants API
  slug: open-sumup-merchants-api
- collection_type: open
  name: SumUp REST Checkouts Payouts API
  slug: open-sumup-payouts-api
- collection_type: open
  name: SumUp REST Checkouts Readers API
  slug: open-sumup-readers-api
- collection_type: open
  name: SumUp REST Checkouts Receipts API
  slug: open-sumup-receipts-api
- collection_type: open
  name: SumUp REST Checkouts Roles API
  slug: open-sumup-roles-api
- collection_type: open
  name: SumUp REST Checkouts Transactions API
  slug: open-sumup-transactions-api
common:
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fivestars
- group: other
  href: https://artifacts.apis.io/sumup/capabilities/sumup-capability-edges.yml
  title: SumUp Business Capability Map
  type: CapabilityMap
  url: capabilities/sumup-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/sumup/sumup-openapi/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/sumup/sumup-openapi/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/sumup/sumup-openapi/blob/main/CODE_OF_CONDUCT.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/sumup/sumup-openapi/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/sumup/agentic-access/sumup-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sumup-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sumup/security/sumup-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sumup-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sumup/security/sumup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sumup-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sumup/authentication/sumup-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sumup-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sumup/scopes/sumup-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sumup-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://sumup.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.sumup.com
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/sumup
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sumup
- group: company
  title: ''
  type: Blog
  url: https://medium.com/sumup-engineering
- group: commercial
  title: ''
  type: Pricing
  url: https://sumup.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sumup.com/
- group: other
  title: ''
  type: X
  url: https://x.com/SumUp
- group: commercial
  href: https://artifacts.apis.io/sumup/plans/sumup-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sumup-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sumup/rate-limits/sumup-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sumup-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sumup/finops/sumup-finops.yml
  title: ''
  type: FinOps
  url: finops/sumup-finops.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.sumup.com/changelog
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/sumup/sumup-openapi
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sumup/sumup-ai
created: '2026-06-13'
description: European mobile payment and POS platform with REST APIs for creating checkout links, managing card readers, processing payments, tracking transactions, and accessing payout data. SumUp serves over 4 million merchants in 37 markets with built-in fraud protection, sandbox environments for testing, and SDKs for multiple programming languages.
examples:
- key_count: 11
  name: Createapplepaysession Response 200
  slug: createapplepaysession-response-200
- key_count: 7
  name: Createcheckout Request
  slug: createcheckout-request
- key_count: 14
  name: Createcheckout Response 201
  slug: createcheckout-response-201
- key_count: 6
  name: Createreader Response 201
  slug: createreader-response-201
- key_count: 12
  name: Deactivatecheckout Response 200
  slug: deactivatecheckout-response-200
- key_count: 10
  name: Getcheckout Response 200
  slug: getcheckout-response-200
- key_count: 1
  name: Getpaymentmethods Response 200
  slug: getpaymentmethods-response-200
- key_count: 3
  name: Getreceipt Response 200
  slug: getreceipt-response-200
- key_count: 13
  name: Gettransactionv2.1 Response 200
  slug: gettransactionv2.1-response-200
- key_count: 2
  name: Listtransactionsv2.1 Response 200
  slug: listtransactionsv2.1-response-200
- key_count: 4
  name: Processcheckout Request
  slug: processcheckout-request
- key_count: 15
  name: Processcheckout Response 200
  slug: processcheckout-response-200
- key_count: 1
  name: Refundtransaction Request
  slug: refundtransaction-request
finops:
- has_sources: true
  method: derived
  name: SumUp Finops
  primary_unit: in-person transaction
  service_category: ''
  slug: sumup-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sumup.png
json_schemas:
- name: Address
  property_count: 17
  slug: address
- name: Address Legacy
  property_count: 6
  slug: addresslegacy
- name: Attributes
  property_count: 0
  slug: attributes
- name: BadRequest
  property_count: 1
  slug: badrequest
- name: BasePerson
  property_count: 16
  slug: baseperson
- name: Branding
  property_count: 8
  slug: branding
- name: BusinessProfile
  property_count: 7
  slug: businessprofile
- name: Card
  property_count: 7
  slug: card
- name: Card Response
  property_count: 2
  slug: cardresponse
- name: Card Type
  property_count: 0
  slug: cardtype
- name: ChangeStatus
  property_count: 0
  slug: changestatus
- name: Checkout
  property_count: 14
  slug: checkout
- name: Checkout Accepted
  property_count: 1
  slug: checkoutaccepted
- name: Checkout Create Request
  property_count: 11
  slug: checkoutcreaterequest
- name: Checkout Success
  property_count: 5
  slug: checkoutsuccess
- name: ClassicMerchantIdentifiers
  property_count: 1
  slug: classicmerchantidentifiers
- name: Company
  property_count: 9
  slug: company
- name: CompanyIdentifier
  property_count: 2
  slug: companyidentifier
- name: CompanyIdentifiers
  property_count: 0
  slug: companyidentifiers
- name: CountryCode
  property_count: 0
  slug: countrycode
- name: CreateReaderCheckoutError
  property_count: 1
  slug: createreadercheckouterror
- name: CreateReaderCheckoutRequest
  property_count: 9
  slug: createreadercheckoutrequest
- name: CreateReaderCheckoutResponse
  property_count: 1
  slug: createreadercheckoutresponse
- name: CreateReaderCheckoutUnprocessableEntity
  property_count: 1
  slug: createreadercheckoutunprocessableentity
- name: CreateReaderTerminateError
  property_count: 1
  slug: createreaderterminateerror
- name: CreateReaderTerminateUnprocessableEntity
  property_count: 1
  slug: createreaderterminateunprocessableentity
- name: Currency
  property_count: 0
  slug: currency
- name: Customer
  property_count: 2
  slug: customer
- name: Details Error
  property_count: 4
  slug: detailserror
- name: Device
  property_count: 5
  slug: device
- name: ELV Card Account
  property_count: 4
  slug: elvcardaccount
- name: Entry Mode
  property_count: 0
  slug: entrymode
- name: Error
  property_count: 2
  slug: error
- name: Error Extended
  property_count: 1
  slug: errorextended
- name: Error Forbidden
  property_count: 3
  slug: errorforbidden
- name: Event
  property_count: 10
  slug: event
- name: Event ID
  property_count: 0
  slug: eventid
- name: Event Status
  property_count: 0
  slug: eventstatus
- name: Event Type
  property_count: 0
  slug: eventtype
- name: Financial Payout
  property_count: 9
  slug: financialpayout
- name: Financial Payouts
  property_count: 0
  slug: financialpayouts
- name: Horizontal Accuracy
  property_count: 0
  slug: horizontalaccuracy
- name: Hosted Checkout
  property_count: 1
  slug: hostedcheckout
- name: Invite
  property_count: 2
  slug: invite
- name: Latitude
  property_count: 0
  slug: lat
- name: LegalType
  property_count: 0
  slug: legaltype
- name: Link
  property_count: 5
  slug: link
- name: ListPersonsResponseBody
  property_count: 1
  slug: listpersonsresponsebody
- name: Longitude
  property_count: 0
  slug: lon
- name: Mandate Payload
  property_count: 3
  slug: mandatepayload
- name: Mandate Response
  property_count: 3
  slug: mandateresponse
- name: Member
  property_count: 10
  slug: member
- name: Membership
  property_count: 12
  slug: membership
- name: Resource
  property_count: 7
  slug: membershipresource
- name: MembershipStatus
  property_count: 0
  slug: membershipstatus
- name: MembershipUser
  property_count: 9
  slug: membershipuser
- name: MembershipUserClassic
  property_count: 1
  slug: membershipuserclassic
- name: Merchant
  property_count: 15
  slug: merchant
- name: Meta
  property_count: 0
  slug: meta
- name: Metadata
  property_count: 0
  slug: metadata
- name: NotFound
  property_count: 1
  slug: notfound
- name: Ownership
  property_count: 1
  slug: ownership
- name: Payment Instrument Response
  property_count: 6
  slug: paymentinstrumentresponse
- name: Payment Type
  property_count: 0
  slug: paymenttype
- name: Person
  property_count: 0
  slug: person
- name: Personal Details
  property_count: 7
  slug: personaldetails
- name: PersonalIdentifier
  property_count: 2
  slug: personalidentifier
- name: PhoneNumber
  property_count: 0
  slug: phonenumber
- name: Problem
  property_count: 5
  slug: problem
- name: Process Checkout
  property_count: 9
  slug: processcheckout
- name: Product
  property_count: 10
  slug: product
- name: Reader
  property_count: 8
  slug: reader
- name: ReaderCheckoutStatusChange
  property_count: 4
  slug: readercheckoutstatuschange
- name: ReaderDevice
  property_count: 2
  slug: readerdevice
- name: ReaderID
  property_count: 0
  slug: readerid
- name: ReaderName
  property_count: 0
  slug: readername
- name: ReaderPairingCode
  property_count: 0
  slug: readerpairingcode
- name: ReaderStatus
  property_count: 0
  slug: readerstatus
- name: Receipt
  property_count: 4
  slug: receipt
- name: Receipt Card
  property_count: 2
  slug: receiptcard
- name: Receipt Event
  property_count: 7
  slug: receiptevent
- name: Receipt Merchant Data
  property_count: 2
  slug: receiptmerchantdata
- name: Receipt Reader
  property_count: 2
  slug: receiptreader
- name: Receipt Transaction
  property_count: 20
  slug: receipttransaction
- name: ResourceType
  property_count: 0
  slug: resourcetype
- name: Role
  property_count: 8
  slug: role
- name: StatusResponse
  property_count: 1
  slug: statusresponse
- name: Timestamps
  property_count: 2
  slug: timestamps
- name: Transaction Base
  property_count: 8
  slug: transactionbase
- name: Transaction Checkout Info
  property_count: 5
  slug: transactioncheckoutinfo
- name: Transaction Event
  property_count: 8
  slug: transactionevent
- name: Transaction Full
  property_count: 25
  slug: transactionfull
- name: Transaction History
  property_count: 8
  slug: transactionhistory
- name: Transaction ID
  property_count: 0
  slug: transactionid
- name: Transaction Mixin History
  property_count: 4
  slug: transactionmixinhistory
- name: Transactions History Link
  property_count: 2
  slug: transactionshistorylink
- name: Transaction Status
  property_count: 0
  slug: transactionstatus
- name: Unauthorized
  property_count: 1
  slug: unauthorized
- name: Version
  property_count: 0
  slug: version
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.sumup.com over HTTP.
  name: SumUp MCP Server
  slug: sumup
modified: '2026-06-13'
name: SumUp
nav: Providers
network: true
overview: 'SumUp publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Checkouts API, Customers API, Members API, and 7 more. Tagged areas include Payments, Point-of-Sale, Card Reader, Checkout, and Fintech.


  The SumUp catalog on APIs.io includes 1 Spectral governance ruleset.


  SumUp''s developer surface includes authentication, documentation, engineering blog, pricing, changelog, and 20 more developer resources.'
plans:
- name: SumUp Plans Pricing
  plan_count: 7
  slug: sumup-plans-pricing
- name: SumUp Price Estimates
  plan_count: 0
  slug: sumup-price-estimates
random_paper: 10
rate_limits:
- limit_count: 1
  name: SumUp Rate Limits
  slug: sumup-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SumUp — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: sumup-jsonschema-spectral-rules
scopes:
- name: SumUp Scopes
  scope_count: 10
  slug: sumup-scopes
  summary_line: 10 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 48.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.95
      facet: regulatory
      mean: 19.5
      score: 25.8
      weight: 0.15
    - against: base
      contribution: 2.25
      facet: open_source
      score: 68.3
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.26
  coverage:
    artifact_dirs: 29
    catalog_earned: 57.3
    catalog_earned_first_party: 12.0
    catalog_gap: 57.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 40.4
    contract_governance: 9.8
    contract_quality: 66.6
    developer_ergonomics: 34.2
    discoverability: 68.3
    operational_transparency: 47.6
  open_source:
    applies: true
    score: 68.3
  previous_composite: 47.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sumup/sumup-2026-06-20T194647.png
security:
- kind: authentication
  name: SumUp Authentication
  slug: sumup-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: SumUp Domain Security
  slug: sumup-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: SumUp Vulnerability Disclosure
  slug: sumup-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: sumup
tags:
- Payments
- Point-of-Sale
- Card Reader
- Checkout
- Fintech
- Mobile Payments
- Online Payments
- Loyalty
- Rewards
- Customer Engagement
- Marketing
- Small Business
- Loyalty & Incentives
website: https://sumup.com
---
