---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 104
  human_in_the_loop: 1
  name: Lead Bank Agentic Access
  operation_count: 157
  slug: lead-bank-agentic-access
  summary_line: 157 operations · 104 acting · 1 human-in-the-loop
api_count: 3
apis:
- description: Embedded-credit API supporting term loans, revolving lines of credit, in-app financing, and buy-now-pay-later products. Covers origination, underwriting, servicing, and disbursement.
  name: Lead Bank Lend API
  slug: lend
- description: Money-movement API spanning ACH, instant payments (RTP / FedNow), domestic and international wires, stablecoin transfers, and partner-configurable payment controls.
  name: Lead Bank Move API
  slug: move
- description: Card-issuing API for physical and virtual credit and debit cards plus custom-generated account numbers used in card-program back-ends.
  name: Lead Bank Issue API
  slug: issue
- description: Deposit-account API for opening and managing FDIC-insured accounts on behalf of partner-program end users, including multi-currency balances and flexible account structures.
  name: Lead Bank Store API
  slug: store
- description: File-based integration channel over SFTP for partners that ingest or emit batch files (NACHA, reconciliation, settlement reports).
  name: Lead Bank File Integrations (SFTP)
  slug: file-integrations
- description: Outbound webhook events covering account, payment, card, and lending lifecycle changes. Endpoints configured per partner program.
  name: Lead Bank Webhooks
  slug: webhooks
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Account Number API from Lead Bank — 7 operation(s) for account number.
  name: Lead Bank Account Number API
  slug: lead-bank-account-number-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The ACH API from Lead Bank — 5 operation(s) for ach.
  name: Lead Bank ACH API
  slug: lead-bank-ach-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Blockchain Payment API from Lead Bank — 2 operation(s) for blockchain payment.
  name: Lead Bank Blockchain Payment API
  slug: lead-bank-blockchain-payment-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Compliance API from Lead Bank — 11 operation(s) for compliance.
  name: Lead Bank Compliance API
  slug: lead-bank-compliance-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Entity API from Lead Bank — 2 operation(s) for entity.
  name: Lead Bank Entity API
  slug: lead-bank-entity-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Events API from Lead Bank — 2 operation(s) for events.
  name: Lead Bank Events API
  slug: lead-bank-events-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Funding API from Lead Bank — 3 operation(s) for funding.
  name: Lead Bank Funding API
  slug: lead-bank-funding-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Instant Payments API from Lead Bank — 7 operation(s) for instant payments.
  name: Lead Bank Instant Payments API
  slug: lead-bank-instant-payments-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Internal Transfer API from Lead Bank — 2 operation(s) for internal transfer.
  name: Lead Bank Internal Transfer API
  slug: lead-bank-internal-transfer-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Lending API from Lead Bank — 3 operation(s) for lending.
  name: Lead Bank Lending API
  slug: lead-bank-lending-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Lending Simulation API from Lead Bank — 1 operation(s) for lending simulation.
  name: Lead Bank Lending Simulation API
  slug: lead-bank-lending-simulation-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Originator API from Lead Bank — 5 operation(s) for originator.
  name: Lead Bank Originator API
  slug: lead-bank-originator-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Simulation API from Lead Bank — 11 operation(s) for simulation.
  name: Lead Bank Simulation API
  slug: lead-bank-simulation-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Subledger Balances API from Lead Bank — 2 operation(s) for subledger balances.
  name: Lead Bank Subledger Balances API
  slug: lead-bank-subledger-balances-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Wire API from Lead Bank — 4 operation(s) for wire.
  name: Lead Bank Wire API
  slug: lead-bank-wire-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The OAuth API from Lead Bank — 1 operation(s) for oauth.
  name: Lead Bank O Auth API
  slug: lead-bank-oauth-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Application API from Lead Bank — 3 operation(s) for application.
  name: Lead Bank Application API
  slug: lead-bank-application-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Core Account API from Lead Bank — 2 operation(s) for core account.
  name: Lead Bank Core Account API
  slug: lead-bank-core-account-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Core Balance API from Lead Bank — 2 operation(s) for core balance.
  name: Lead Bank Core Balance API
  slug: lead-bank-core-balance-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Core Transaction API from Lead Bank — 2 operation(s) for core transaction.
  name: Lead Bank Core Transaction API
  slug: lead-bank-core-transaction-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Files API from Lead Bank — 2 operation(s) for files.
  name: Lead Bank Files API
  slug: lead-bank-files-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Receivable API from Lead Bank — 2 operation(s) for receivable.
  name: Lead Bank Receivable API
  slug: lead-bank-receivable-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The Receivable Sale API from Lead Bank — 2 operation(s) for receivable sale.
  name: Lead Bank Receivable Sale API
  slug: lead-bank-receivable-sale-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The User Account API from Lead Bank — 8 operation(s) for user account.
  name: Lead Bank User Account API
  slug: lead-bank-user-account-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The User Credit Balance API from Lead Bank — 6 operation(s) for user credit balance.
  name: Lead Bank User Credit Balance API
  slug: lead-bank-user-credit-balance-api
- baseURL: gated-partner-access
  baseurl_source: declared
  description: The User Credit Transaction API from Lead Bank — 3 operation(s) for user credit transaction.
  name: Lead Bank User Credit Transaction API
  slug: lead-bank-user-credit-transaction-api
- baseURL: https://api.lead.bank
  baseurl_source: declared
  description: The ACHv2 API from Lead Bank, for achv2.
  name: Lead Bank AC Hv2 API
  slug: lead-bank-achv2-api
- baseURL: https://api.lead.bank
  baseurl_source: declared
  description: The Blockchain Deposit Address Beta API from Lead Bank, for blockchain deposit address beta.
  name: Lead Bank Blockchain Deposit Address Beta API
  slug: lead-bank-blockchain-deposit-address-beta-api
- baseURL: https://api.lead.bank
  baseurl_source: declared
  description: The Blockchain Payment Beta API from Lead Bank, for blockchain payment beta.
  name: Lead Bank Blockchain Payment Beta API
  slug: lead-bank-blockchain-payment-beta-api
- baseURL: https://api.lead.bank
  baseurl_source: declared
  description: The Sandbox API from Lead Bank, for sandbox.
  name: Lead Bank Sandbox API
  slug: lead-bank-sandbox-api
- baseURL: https://api.lead.bank
  baseurl_source: declared
  description: The User Deposit Balance API from Lead Bank, for user deposit balance.
  name: Lead Bank User Deposit Balance API
  slug: lead-bank-user-deposit-balance-api
- baseURL: https://api.lead.bank
  baseurl_source: declared
  description: The User Deposit Transaction API from Lead Bank, for user deposit transaction.
  name: Lead Bank User Deposit Transaction API
  slug: lead-bank-user-deposit-transaction-api
artifact_total: 175
asyncapis:
- description: ''
  name: Lead Bank Webhooks
  slug: lead-bank-webhooks
collections:
- collection_type: open
  name: Lead Bank Account Number API
  slug: open-lead-bank-account-number-api
- collection_type: open
  name: Lead Bank Account Number ACH API
  slug: open-lead-bank-ach-api
- collection_type: open
  name: Lead Bank Account Number Blockchain Payment API
  slug: open-lead-bank-blockchain-payment-api
- collection_type: open
  name: Lead Bank Account Number Compliance API
  slug: open-lead-bank-compliance-api
- collection_type: open
  name: Lead Bank Account Number Entity API
  slug: open-lead-bank-entity-api
- collection_type: open
  name: Lead Bank Account Number Events API
  slug: open-lead-bank-events-api
- collection_type: open
  name: Lead Bank Account Number Funding API
  slug: open-lead-bank-funding-api
- collection_type: open
  name: Lead Bank Account Number Instant Payments API
  slug: open-lead-bank-instant-payments-api
- collection_type: open
  name: Lead Bank Account Number Internal Transfer API
  slug: open-lead-bank-internal-transfer-api
- collection_type: open
  name: Lead Bank Account Number Lending API
  slug: open-lead-bank-lending-api
- collection_type: open
  name: Lead Bank Account Number Lending Simulation API
  slug: open-lead-bank-lending-simulation-api
- collection_type: open
  name: Lead Bank Account Number OAuth API
  slug: open-lead-bank-oauth-api
- collection_type: open
  name: Lead Bank Account Number Originator API
  slug: open-lead-bank-originator-api
- collection_type: open
  name: Lead Bank Account Number Simulation API
  slug: open-lead-bank-simulation-api
- collection_type: open
  name: Lead Bank Account Number Subledger Balances API
  slug: open-lead-bank-subledger-balances-api
- collection_type: open
  name: Lead Bank Account Number Wire API
  slug: open-lead-bank-wire-api
- collection_type: open
  name: Lead Bank
  slug: open-lead-bank
common:
- group: design
  href: https://artifacts.apis.io/lead-bank/rules/lead-bank-rules.yml
  title: ''
  type: Spectral
  url: rules/lead-bank-rules.yml
- group: design
  href: https://artifacts.apis.io/lead-bank/json-ld/lead-bank-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lead-bank-context.jsonld
- group: design
  href: https://artifacts.apis.io/lead-bank/vocabulary/lead-bank-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lead-bank-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lead-bank/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lead-bank/asyncapi/lead-bank-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/lead-bank-webhooks.yml
- group: design
  href: https://artifacts.apis.io/lead-bank/data-model/lead-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lead-bank-data-model.yml
- group: operate
  href: https://artifacts.apis.io/lead-bank/changelog/lead-bank-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lead-bank-changelog.yml
- group: design
  href: https://artifacts.apis.io/lead-bank/conventions/lead-bank-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lead-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/lead-bank/conventions/lead-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lead-bank-conventions.yml
- group: start
  href: https://artifacts.apis.io/lead-bank/sandbox/lead-bank-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/lead-bank-sandbox.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.lead.bank/core-concepts/platform/versioning-and-backwards-compatibility.md
- group: design
  href: https://artifacts.apis.io/lead-bank/lifecycle/lead-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lead-bank-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lead-bank/errors/lead-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lead-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lead-bank/conformance/lead-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lead-bank-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lead-bank/llms/lead-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lead-bank-llms.txt
- group: other
  href: https://artifacts.apis.io/lead-bank/a2a/lead-bank-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/lead-bank-a2a.yml
- group: agent
  href: https://artifacts.apis.io/lead-bank/mcp/lead-bank-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lead-bank-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lead-bank/well-known/lead-bank-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lead-bank-well-known.yml
- group: other
  href: https://artifacts.apis.io/lead-bank/hosts/lead-bank-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lead-bank-hosts.yml
- group: build
  href: https://artifacts.apis.io/lead-bank/integrations/lead-bank-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/lead-bank-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/lead-bank/vendors/lead-bank-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lead-bank-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lead.bank/legal/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lead.bank/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lead.bank/legal/privacy
- group: other
  title: ''
  type: Leadership
  url: https://www.lead.bank/company/team
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.lead.bank/get-started/quickstart/make-your-first-payment-api-call
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.sandbox.lead.bank`
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lead.bank/api-reference/using-the-api/authentication
- group: commercial
  href: https://artifacts.apis.io/lead-bank/plans/lead-bank-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lead-bank-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lead-bank/rate-limits/lead-bank-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lead-bank-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lead-bank/finops/lead-bank-finops.yml
  title: ''
  type: FinOps
  url: finops/lead-bank-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.lead.bank/blog
- group: other
  href: https://artifacts.apis.io/lead-bank/capabilities/lead-bank-capability-edges.yml
  title: Lead Bank Business Capability Map
  type: CapabilityMap
  url: capabilities/lead-bank-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lead-bank/agentic-access/lead-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lead-bank-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lead-bank/security/lead-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lead-bank-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lead-bank/authentication/lead-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lead-bank-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://lead.bank/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lead.bank/
- group: start
  title: ''
  type: PartnerPortal
  url: https://partners.lead.bank/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.lead.bank/changelog
- group: operate
  title: ''
  type: ContactSales
  url: https://lead.bank/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lead-bank
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.lead.bank/llms.txt
created: '2026-05-23'
description: Lead Bank is a Kansas City-chartered FDIC-insured bank operating as a sponsor bank and embedded-finance infrastructure provider for fintech partners. The platform is organized around four product pillars - Lend (term loans, lines of credit, BNPL, in-app financing), Move (ACH, instant payments, wires, international wires, stablecoin transfers, payment controls), Issue (physical and virtual credit / debit cards, custom account numbers), and Store (FDIC-insured multi-currency deposit accounts). APIs and file integrations (SFTP) are documented at docs.lead.bank but access is gated through Lead Bank's partner-onboarding process. Recognized on the Forbes Next Billion-Dollar Startups and CNBC Disruptor 50 lists.
finops:
- has_sources: false
  method: generated
  name: Lead Bank Finops
  primary_unit: ''
  service_category: API
  slug: lead-bank-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lead-bank.png
json_schemas:
- name: AccountNumberID
  property_count: 0
  slug: lead-bank-account-number-id
- name: AccountNumber
  property_count: 14
  slug: lead-bank-account-number
- name: Account
  property_count: 12
  slug: lead-bank-account
- name: AchControls
  property_count: 3
  slug: lead-bank-ach-controls
- name: AchOriginatorParameters
  property_count: 3
  slug: lead-bank-ach-originator-parameters
- name: AchOriginatorUpdateParameters
  property_count: 3
  slug: lead-bank-ach-originator-update-parameters
- name: Ach
  property_count: 21
  slug: lead-bank-ach
- name: AchV2Metadata
  property_count: 0
  slug: lead-bank-ach-v2-metadata
- name: AchV2
  property_count: 30
  slug: lead-bank-ach-v2
- name: Application
  property_count: 10
  slug: lead-bank-application
- name: ApplicationV2
  property_count: 12
  slug: lead-bank-application-v2
- name: BatchCreateEntityRelationshipsRequest
  property_count: 2
  slug: lead-bank-batch-create-entity-relationships-request
- name: BlockchainDepositAddressBeta
  property_count: 9
  slug: lead-bank-blockchain-deposit-address-beta
- name: BlockchainPaymentBeta
  property_count: 0
  slug: lead-bank-blockchain-payment-beta
- name: BlockchainPayment
  property_count: 14
  slug: lead-bank-blockchain-payment
- name: Card
  property_count: 10
  slug: lead-bank-card
- name: ClientLoanID
  property_count: 0
  slug: lead-bank-client-loan-id
- name: CloseUserCreditBalanceRequest
  property_count: 1
  slug: lead-bank-close-user-credit-balance-request
- name: CloseUserDepositBalanceRequest
  property_count: 1
  slug: lead-bank-close-user-deposit-balance-request
- name: CoreAccountBalance
  property_count: 11
  slug: lead-bank-core-account-balance
- name: CoreAccount
  property_count: 8
  slug: lead-bank-core-account
- name: CoreTransaction
  property_count: 8
  slug: lead-bank-core-transaction
- name: Counterparty
  property_count: 4
  slug: lead-bank-counterparty
- name: CreateAccountRequest
  property_count: 6
  slug: lead-bank-create-account-request
- name: CreateAnEntityRequestBody
  property_count: 0
  slug: lead-bank-create-an-entity-request-body
- name: CreateAnEntityRequestBodyV2
  property_count: 0
  slug: lead-bank-create-an-entity-request-body-v2
- name: CreateAnEntitySuccessResponse
  property_count: 0
  slug: lead-bank-create-an-entity-success-response
- name: CreateApplicationRequestBodyV2
  property_count: 7
  slug: lead-bank-create-application-request-body-v2
- name: CreateApplicationRequest
  property_count: 6
  slug: lead-bank-create-application-request
- name: Create a wire
  property_count: 11
  slug: lead-bank-create-awire-request-body-v2
- name: CreateBlockchainDepositAddressRequestBeta
  property_count: 4
  slug: lead-bank-create-blockchain-deposit-address-request-beta
- name: CreateBlockchainPaymentRequestBeta
  property_count: 6
  slug: lead-bank-create-blockchain-payment-request-beta
- name: CreateBlockchainPaymentRequest
  property_count: 6
  slug: lead-bank-create-blockchain-payment-request
- name: CreateDisbursementPaymentDetails
  property_count: 3
  slug: lead-bank-create-disbursement-payment-details
- name: CreateSubledgerBalanceRequest
  property_count: 7
  slug: lead-bank-create-subledger-balance-request
- name: CreateUserAccountRequestV2
  property_count: 9
  slug: lead-bank-create-user-account-request-v2
- name: CreateUserCreditBalanceRequest
  property_count: 6
  slug: lead-bank-create-user-credit-balance-request
- name: CreateUserCreditTransactionRequest
  property_count: 9
  slug: lead-bank-create-user-credit-transaction-request
- name: CreateUserDepositBalanceRequest
  property_count: 7
  slug: lead-bank-create-user-deposit-balance-request
- name: CreateUserDepositTransactionRequest
  property_count: 13
  slug: lead-bank-create-user-deposit-transaction-request
- name: CurrencyCode
  property_count: 0
  slug: lead-bank-currency-code
- name: DeactivateRequest
  property_count: 1
  slug: lead-bank-deactivate-request
- name: DeactivateUserCreditBalanceRequest
  property_count: 1
  slug: lead-bank-deactivate-user-credit-balance-request
- name: DeliveryType
  property_count: 0
  slug: lead-bank-delivery-type
- name: Disbursement
  property_count: 9
  slug: lead-bank-disbursement
- name: EntityID
  property_count: 0
  slug: lead-bank-entity-id
- name: EntityRelationship
  property_count: 2
  slug: lead-bank-entity-relationship
- name: Event
  property_count: 5
  slug: lead-bank-event
- name: File
  property_count: 10
  slug: lead-bank-file
- name: FileType
  property_count: 0
  slug: lead-bank-file-type
- name: FundingCurrencyCode
  property_count: 0
  slug: lead-bank-funding-currency-code
- name: FundingV0
  property_count: 10
  slug: lead-bank-funding-v0
- name: FundingV2
  property_count: 11
  slug: lead-bank-funding-v2
- name: IndividualId
  property_count: 0
  slug: lead-bank-individual-id
- name: InstantPaymentAvailability
  property_count: 2
  slug: lead-bank-instant-payment-availability
- name: InstantPaymentControls
  property_count: 2
  slug: lead-bank-instant-payment-controls
- name: InstantPaymentParty
  property_count: 2
  slug: lead-bank-instant-payment-party
- name: InstantPayment
  property_count: 20
  slug: lead-bank-instant-payment
- name: InternalTransferAmount
  property_count: 0
  slug: lead-bank-internal-transfer-amount
- name: InternalTransferControls
  property_count: 2
  slug: lead-bank-internal-transfer-controls
- name: InternalTransferV1
  property_count: 13
  slug: lead-bank-internal-transfer-v1
- name: ListAccountNumber
  property_count: 2
  slug: lead-bank-list-account-number
- name: ListApplicationEntityRelationshipsSuccessResponseV2
  property_count: 3
  slug: lead-bank-list-application-entity-relationships-success-response-v2
- name: ListApplicationsSuccessResponseV2
  property_count: 2
  slug: lead-bank-list-applications-success-response-v2
- name: ListOriginator
  property_count: 2
  slug: lead-bank-list-originator
- name: Metadata
  property_count: 0
  slug: lead-bank-metadata
- name: Originator
  property_count: 10
  slug: lead-bank-originator
- name: OutgoingInstantPaymentReturnReason
  property_count: 0
  slug: lead-bank-outgoing-instant-payment-return-reason
- name: OutgoingInstantPaymentReturnRequestReason
  property_count: 0
  slug: lead-bank-outgoing-instant-payment-return-request-reason
- name: OutgoingInstantPaymentReturnRequestRejectionReason
  property_count: 0
  slug: lead-bank-outgoing-instant-payment-return-request-rejection-reason
- name: OutgoingReturnCode
  property_count: 0
  slug: lead-bank-outgoing-return-code
- name: OutgoingSecCode
  property_count: 0
  slug: lead-bank-outgoing-sec-code
- name: PatchAccountRequest
  property_count: 5
  slug: lead-bank-patch-account-request
- name: PatchBlockchainDepositAddressRequestBeta
  property_count: 1
  slug: lead-bank-patch-blockchain-deposit-address-request-beta
- name: PatchUserAccountRequestV2
  property_count: 7
  slug: lead-bank-patch-user-account-request-v2
- name: PatchUserCreditBalanceRequest
  property_count: 5
  slug: lead-bank-patch-user-credit-balance-request
- name: PatchUserDepositBalanceRequest
  property_count: 5
  slug: lead-bank-patch-user-deposit-balance-request
- name: PaymentMethod
  property_count: 0
  slug: lead-bank-payment-method
- name: ReceivableSale
  property_count: 12
  slug: lead-bank-receivable-sale
- name: Receivable
  property_count: 12
  slug: lead-bank-receivable
- name: RetrieveAnEntitySuccessResponseV2
  property_count: 0
  slug: lead-bank-retrieve-an-entity-success-response-v2
- name: SimulateIncomingWireRequest
  property_count: 6
  slug: lead-bank-simulate-incoming-wire-request
- name: SimulateIncomingWireRequestV2
  property_count: 7
  slug: lead-bank-simulate-incoming-wire-request-v2
- name: SimulateResponse
  property_count: 0
  slug: lead-bank-simulate-response
- name: SimulateWireRequestV2
  property_count: 0
  slug: lead-bank-simulate-wire-request-v2
- name: SimulatedNetworkSettlement
  property_count: 5
  slug: lead-bank-simulated-network-settlement
- name: StatementDescriptor
  property_count: 0
  slug: lead-bank-statement-descriptor
- name: StopReportingUserCreditBalanceRequest
  property_count: 1
  slug: lead-bank-stop-reporting-user-credit-balance-request
- name: SubledgerBalanceResponse
  property_count: 12
  slug: lead-bank-subledger-balance-response
- name: UpdateAnEntityRequestBody
  property_count: 0
  slug: lead-bank-update-an-entity-request-body
- name: UpdateAnEntityRequestBodyV2
  property_count: 0
  slug: lead-bank-update-an-entity-request-body-v2
- name: UpdateApplicationRequestBodyV2
  property_count: 6
  slug: lead-bank-update-application-request-body-v2
- name: UpdateUserCreditTransactionRequest
  property_count: 3
  slug: lead-bank-update-user-credit-transaction-request
- name: UpdateUserDepositTransactionRequest
  property_count: 4
  slug: lead-bank-update-user-deposit-transaction-request
- name: UserAccountDeactivateRequestV2
  property_count: 1
  slug: lead-bank-user-account-deactivate-request-v2
- name: UserAccountV2
  property_count: 17
  slug: lead-bank-user-account-v2
- name: UserCreditBalance
  property_count: 21
  slug: lead-bank-user-credit-balance
- name: UserCreditTransaction
  property_count: 17
  slug: lead-bank-user-credit-transaction
- name: UserDepositBalance
  property_count: 18
  slug: lead-bank-user-deposit-balance
- name: UserDepositTransaction
  property_count: 19
  slug: lead-bank-user-deposit-transaction
- name: WireControls
  property_count: 3
  slug: lead-bank-wire-controls
- name: WireReturnRequestReason
  property_count: 0
  slug: lead-bank-wire-return-request-reason
- name: WireTransferPurposeV1
  property_count: 2
  slug: lead-bank-wire-transfer-purpose-v1
- name: WireV1
  property_count: 28
  slug: lead-bank-wire-v1
- name: WireV2
  property_count: 29
  slug: lead-bank-wire-v2
jsonld:
- class_count: 120
  name: Lead Bank Context
  property_count: 175
  slug: lead-bank-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.lead.bank over HTTP; 3 tools listed.
  name: Lead Bank MCP Server
  slug: lead-bank
modified: '2026-10-06'
name: Lead Bank
nav: Providers
network: true
overview: 'Lead Bank publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 38 APIs, including Account Number API, ACH API, Blockchain Payment API, and 35 more. Tagged areas include Banking, Sponsor Bank, Embedded Finance, Banking as a Service, and Payments.


  The Lead Bank catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Lead Bank''s developer surface includes changelog, sandbox, getting-started guide, API reference, engineering blog, authentication, documentation, and 36 more developer resources.'
plans:
- name: Lead Bank Plans Pricing
  plan_count: 1
  slug: lead-bank-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 2
  name: Lead Bank Rate Limits
  slug: lead-bank-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Lead Bank API Rules
  rule_count: 58
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 17
  slug: lead-bank-rules
score:
  band: developing
  composite: 51.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 19.5
      score: 19.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.29
  coverage:
    artifact_dirs: 37
    catalog_earned: 69.8
    catalog_earned_first_party: 0.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 22.0
    contract_quality: 75.2
    developer_ergonomics: 59.9
    discoverability: 81.7
    operational_transparency: 47.6
  previous_composite: 51.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 50.0
      total: 32
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lead-bank/lead-bank-2026-06-20T184345.png
security:
- kind: authentication
  name: Lead Bank Authentication
  slug: lead-bank-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Lead Bank Domain Security
  slug: lead-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: lead-bank-ach-create-and-retrieve
  slug: lead-bank-ach-create-and-retrieve
  url: https://artifacts.apis.io/lead-bank/skills/lead-bank-ach-create-and-retrieve.md
- name: lead-bank-create-and-activate-account-number
  slug: lead-bank-create-and-activate-account-number
  url: https://artifacts.apis.io/lead-bank/skills/lead-bank-create-and-activate-account-number.md
- name: lead-bank-create-and-retrieve-instant-payment
  slug: lead-bank-create-and-retrieve-instant-payment
  url: https://artifacts.apis.io/lead-bank/skills/lead-bank-create-and-retrieve-instant-payment.md
- name: lead-bank-create-and-retrieve-wire
  slug: lead-bank-create-and-retrieve-wire
  url: https://artifacts.apis.io/lead-bank/skills/lead-bank-create-and-retrieve-wire.md
- name: lead-bank-funding-create-advance-retrieve
  slug: lead-bank-funding-create-advance-retrieve
  url: https://artifacts.apis.io/lead-bank/skills/lead-bank-funding-create-advance-retrieve.md
slug: lead-bank
tags:
- Banking
- Sponsor Bank
- Embedded Finance
- Banking as a Service
- Payments
- Lending
- Cards
- Deposits
website: https://lead.bank/
---
