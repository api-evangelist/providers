---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 1
  name: Montran Agentic Access
  operation_count: 71
  slug: montran-agentic-access
  summary_line: 71 operations · 30 acting · 1 human-in-the-loop
api_count: 6
apis:
- description: A robust 24/7, high-capacity, retail-focused payment solution that processes individual payments in real-time with guaranteed end-to-end payment processing latency of a few seconds. Designed for centr
  name: Montran Instant Payments System
  slug: montran-instant-payments-system
- description: Provides secure, real-time settlement of high-value interbank payments. Holds a perfect security track record with no successful attacks on any Montran RTGS customer over the past decade.
  name: Montran Real-Time Gross Settlement
  slug: montran-real-time-gross-settlement
- description: An electronic clearing system that enables the full spectrum of payment instructions to be exchanged among financial institutions. Powers some of the largest clearing houses worldwide with support for
  name: Montran Automated Clearing House
  slug: montran-automated-clearing-house
- description: Handles very high volumes of both high-value and low-value payments such as credit transfers, direct debits, and cheques. Provides a unified clearing and settlement platform for diverse payment types.
  name: Montran Automated Transfer System
  slug: montran-automated-transfer-system
- description: A 24/7, ISO 20022 compliant platform that facilitates safekeeping of dematerialized financial instruments, settlement of trades free or against payment, and calculation and distribution of corporate a
  name: Montran Central Securities Depository
  slug: montran-central-securities-depository
- description: Provides a fast, secure, and innovative platform that facilitates the multi-currency trading of financial instruments including debt instruments and equities.
  name: Montran Trading System
  slug: montran-trading-system
- description: An enterprise-level system delivering real-time liquidity management with live monitoring, an intuitive user interface for granular insight into cash positions, and complete control over cash movement
  name: Montran Intraday Liquidity Management
  slug: montran-intraday-liquidity-management
- description: Provides multi-currency cash concentration and notional pooling, generating end-of-day or real-time sweeps from accounts held within the bank, its branches, or third-party banks. Supports ZBA, target,
  name: Montran Cash Pool Engine
  slug: montran-cash-pool-engine
- description: A multi-bank POBO/COBO platform using Virtual Account Management to allow corporations to centralize collection and payment-on-behalf-of operations regionally or globally. Available as SaaS or on-prem
  name: Montran Payments and Collections Factory
  slug: montran-payments-and-collections-factory
- description: Enables banks to offer in-house banking capability to global corporate customers, providing centralization of operations and controls, bank account rationalization, liquidity optimization, and automat
  name: Montran In-House Bank
  slug: montran-in-house-bank
- description: A 24/7, ISO 20022 based, paperless centralized platform for electronic mandates for direct debits and credit transfers. Stores and validates mandates to decrease risks associated with direct debit pay
  name: Montran Mandate Management
  slug: montran-mandate-management
- description: An online system for the automatic processing of all inquiries related to payments, both foreign and domestic. Provides investigation and compensation capabilities for payment exceptions and disputes.
  name: Montran Case Management
  slug: montran-case-management
- description: Provides comprehensive dispute resolution capabilities for payment transactions, enabling financial institutions to manage and resolve payment disputes efficiently.
  name: Montran Dispute Management
  slug: montran-dispute-management
- description: A backup real-time gross settlement solution providing business continuity for critical payment infrastructure, ensuring settlement operations continue even during primary system outages.
  name: Montran Backup RTGS
  slug: montran-backup-rtgs
- baseURL: https://api.montran.com/ipg/v1
  baseurl_source: spec
  description: PSD2-compliant account information operations for AISP integration. Provides account details, balances, and transaction history.
  name: Montran Account Information API
  slug: montran-account-information-api
- baseURL: https://api.montran.com/vam/v1
  baseurl_source: spec
  description: Virtual account hierarchy and structure management
  name: Montran Account Structures API
  slug: montran-account-structures-api
- baseURL: https://api.montran.com/corporate/v1
  baseurl_source: spec
  description: Multi-bank account visibility and management
  name: Montran Accounts API
  slug: montran-accounts-api
- baseURL: https://api.montran.com/efs/v1
  baseurl_source: spec
  description: Screening alert management and resolution
  name: Montran Alerts API
  slug: montran-alerts-api
- baseURL: https://api.montran.com/corporate/v1
  baseurl_source: spec
  description: Payment approval workflow management
  name: Montran Approvals API
  slug: montran-approvals-api
- baseURL: https://api.montran.com/vam/v1
  baseurl_source: spec
  description: Balance inquiry and reconciliation operations
  name: Montran Balances API
  slug: montran-balances-api
- baseURL: https://api.montran.com/corporate/v1
  baseurl_source: spec
  description: Beneficiary management for recurring payments
  name: Montran Beneficiaries API
  slug: montran-beneficiaries-api
- baseURL: https://api.montran.com/connectivity/v1
  baseurl_source: spec
  description: Communication channel management and monitoring
  name: Montran Channels API
  slug: montran-channels-api
- baseURL: https://api.montran.com/gph/v1
  baseurl_source: spec
  description: Clearing and settlement operations across multiple CSMs
  name: Montran Clearing API
  slug: montran-clearing-api
- baseURL: https://api.montran.com/connectivity/v1
  baseurl_source: spec
  description: Clearing and settlement system connectivity
  name: Montran Clearing Systems API
  slug: montran-clearing-systems-api
- baseURL: https://api.montran.com/efs/v1
  baseurl_source: spec
  description: Screening rules and channel configuration
  name: Montran Configuration API
  slug: montran-configuration-api
- baseURL: https://api.montran.com/ipg/v1
  baseurl_source: spec
  description: PSD2 consent management for AISP and PISP access
  name: Montran Consent API
  slug: montran-consent-api
- baseURL: https://api.montran.com/gph/v1
  baseurl_source: spec
  description: Credit transfer payment operations including SEPA and cross-border
  name: Montran Credit Transfers API
  slug: montran-credit-transfers-api
- baseURL: https://api.montran.com/gph/v1
  baseurl_source: spec
  description: Direct debit payment operations
  name: Montran Direct Debits API
  slug: montran-direct-debits-api
- baseURL: https://api.montran.com/corporate/v1
  baseurl_source: spec
  description: File upload and processing for batch payments
  name: Montran Files API
  slug: montran-files-api
- baseURL: https://api.montran.com/ipg/v1
  baseurl_source: spec
  description: Real-time instant payment processing with guaranteed end-to-end latency of a few seconds
  name: Montran Instant Payments API
  slug: montran-instant-payments-api
- baseURL: https://api.montran.com/efs/v1
  baseurl_source: spec
  description: Sanctions and compliance list management
  name: Montran Lists API
  slug: montran-lists-api
- baseURL: https://api.montran.com/connectivity/v1
  baseurl_source: spec
  description: Message format conversion and validation
  name: Montran Message Formats API
  slug: montran-message-formats-api
- baseURL: https://api.montran.com/connectivity/v1
  baseurl_source: spec
  description: Message routing and transformation between systems
  name: Montran Message Routing API
  slug: montran-message-routing-api
- baseURL: https://api.montran.com/ipg/v1
  baseurl_source: spec
  description: PSD2-compliant payment initiation operations for PISP integration. Supports instant credit transfers and request-to-pay flows.
  name: Montran Payment Initiation API
  slug: montran-payment-initiation-api
- baseURL: https://api.montran.com/gph/v1
  baseurl_source: spec
  description: Payment status inquiry and tracking operations
  name: Montran Payment Status API
  slug: montran-payment-status-api
- baseURL: https://api.montran.com/corporate/v1
  baseurl_source: spec
  description: Corporate payment initiation and management
  name: Montran Payments API
  slug: montran-payments-api
- baseURL: https://api.montran.com/ipg/v1
  baseurl_source: spec
  description: Request-to-pay initiation and management operations
  name: Montran Request to Pay API
  slug: montran-request-to-pay-api
- baseURL: https://api.montran.com/efs/v1
  baseurl_source: spec
  description: Transaction and entity screening operations
  name: Montran Screening API
  slug: montran-screening-api
- baseURL: https://api.montran.com/gph/v1
  baseurl_source: spec
  description: Account statement and reporting operations
  name: Montran Statements API
  slug: montran-statements-api
- baseURL: https://api.montran.com/connectivity/v1
  baseurl_source: spec
  description: SWIFT network connectivity and message management
  name: Montran SWIFT API
  slug: montran-swift-api
- baseURL: https://api.montran.com/vam/v1
  baseurl_source: spec
  description: Transaction processing and allocation
  name: Montran Transactions API
  slug: montran-transactions-api
- baseURL: https://api.montran.com/vam/v1
  baseurl_source: spec
  description: Virtual account creation, management, and lifecycle operations
  name: Montran Virtual Accounts API
  slug: montran-virtual-accounts-api
- baseURL: https://api.montran.com/vam/v1
  baseurl_source: spec
  description: Virtual IBAN issuance and management
  name: Montran Virtual IBANs API
  slug: montran-virtual-ibans-api
artifact_total: 184
collections:
- collection_type: open
  name: Montran Corporate Payments Portal Account Information API
  slug: open-montran-account-information-api
- collection_type: open
  name: Montran Corporate Payments Portal Account Information Account Structures API
  slug: open-montran-account-structures-api
- collection_type: open
  name: Montran Corporate Payments Portal Account Information Accounts API
  slug: open-montran-accounts-api
- collection_type: open
  name: Montran Corporate Payments Portal Account Information Alerts API
  slug: open-montran-alerts-api
- collection_type: open
  name: Montran Corporate Payments Portal Account Information Approvals API
  slug: open-montran-approvals-api
- collection_type: open
  name: Montran Corporate Payments Portal Account Information Balances API
  slug: open-montran-balances-api
- collection_type: open
  name: Montran Corporate Payments Portal Account Information Beneficiaries API
  slug: open-montran-beneficiaries-api
- collection_type: open
  name: Montran Corporate Payments Portal Account Information Channels API
  slug: open-montran-channels-api
- collection_type: open
  name: Montran Corporate Payments Portal Account Information Clearing API
  slug: open-montran-clearing-api
- collection_type: open
  name: Montran Corporate Payments Portal Account Information Clearing Systems API
  slug: open-montran-clearing-systems-api
- collection_type: open
  name: Montran Corporate Payments Portal Account Information Configuration API
  slug: open-montran-configuration-api
- collection_type: open
  name: Montran Corporate Payments Portal Account Information Consent API
  slug: open-montran-consent-api
- collection_type: open
  name: Montran Corporate Payments Portal API
  slug: open-montran-corporate-payments-portal
- collection_type: open
  name: Montran Corporate Payments Portal Account Information Credit Transfers API
  slug: open-montran-credit-transfers-api
- collection_type: open
  name: Montran Corporate Payments Portal Account Information Direct Debits API
  slug: open-montran-direct-debits-api
- collection_type: open
  name: Montran Corporate Payments Portal Account Information Files API
  slug: open-montran-files-api
- collection_type: open
  name: Montran Global Payments Hub API
  slug: open-montran-global-payments-hub
- collection_type: open
  name: Montran Corporate Payments Portal Account Information Instant Payments API
  slug: open-montran-instant-payments-api
- collection_type: open
  name: Montran Instant Payments Gateway API
  slug: open-montran-instant-payments-gateway
- collection_type: open
  name: Montran Corporate Payments Portal Account Information Lists API
  slug: open-montran-lists-api
- collection_type: open
  name: Montran Corporate Payments Portal Account Information Message Formats API
  slug: open-montran-message-formats-api
- collection_type: open
  name: Montran Corporate Payments Portal Account Information Message Routing API
  slug: open-montran-message-routing-api
- collection_type: open
  name: Montran Corporate Payments Portal Account Information Payment Initiation API
  slug: open-montran-payment-initiation-api
- collection_type: open
  name: Montran Corporate Payments Portal Account Information Payment Status API
  slug: open-montran-payment-status-api
- collection_type: open
  name: Montran Corporate Portal Account Information Payments API
  slug: open-montran-payments-api
- collection_type: open
  name: Montran Payments Connectivity API
  slug: open-montran-payments-connectivity
- collection_type: open
  name: Montran Corporate Payments Portal Account Information Request to Pay API
  slug: open-montran-request-to-pay-api
- collection_type: open
  name: Montran Sanctions Screening API
  slug: open-montran-sanctions-screening
- collection_type: open
  name: Montran Corporate Payments Portal Account Information Screening API
  slug: open-montran-screening-api
- collection_type: open
  name: Montran Corporate Payments Portal Account Information Statements API
  slug: open-montran-statements-api
- collection_type: open
  name: Montran Corporate Payments Portal Account Information SWIFT API
  slug: open-montran-swift-api
- collection_type: open
  name: Montran Corporate Payments Portal Account Information Transactions API
  slug: open-montran-transactions-api
- collection_type: open
  name: Montran Corporate Payments Portal Account Information Virtual Accounts API
  slug: open-montran-virtual-accounts-api
- collection_type: open
  name: Montran Virtual Accounts API
  slug: open-montran-virtual-accounts
- collection_type: open
  name: Montran Corporate Payments Portal Account Information Virtual IBANs API
  slug: open-montran-virtual-ibans-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/montran/overview
- group: commercial
  href: https://artifacts.apis.io/montran/plans/montran-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/montran-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/montran/rate-limits/montran-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/montran-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/montran/finops/montran-finops.yml
  title: ''
  type: FinOps
  url: finops/montran-finops.yml
- group: other
  href: https://artifacts.apis.io/montran/capabilities/montran-capability-edges.yml
  title: Montran Business Capability Map
  type: CapabilityMap
  url: capabilities/montran-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/montran/agentic-access/montran-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/montran-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/montran/security/montran-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/montran-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/montran/authentication/montran-authentication.yml
  title: ''
  type: Authentication
  url: authentication/montran-authentication.yml
- group: auth
  href: https://artifacts.apis.io/montran/scopes/montran-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/montran-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://www.montran.com/solutions/
- group: docs
  title: ''
  type: Documentation
  url: https://www.montran.com/solutions/
- group: company
  title: ''
  type: Blog
  url: https://www.montran.com/news-and-insights/
- group: operate
  title: ''
  type: Support
  url: https://www.montran.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.montran.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.montran.com/privacy-policy/
- group: operate
  title: ''
  type: Contact
  url: https://www.montran.com/contact-us/
- group: company
  title: ''
  type: Website
  url: https://www.montran.com/
- group: company
  title: ''
  type: About
  url: https://www.montran.com/company/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/montran
- group: other
  title: ''
  type: X
  url: https://x.com/montrancorp
- group: commercial
  href: https://artifacts.apis.io/montran/terms/montran-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/montran-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/montran/privacy/montran-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/montran-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/montran/eligibility/montran-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/montran-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/montran/ai-preferences/montran-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/montran-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/montran/data-license/montran-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/montran-data-license.yml
created: '2025'
description: Montran Corporation provides technologically advanced critical payments, cash management, and securities solutions to commercial banks, corporates, central banks, and clearing institutions in over 90 countries. With more than 45 years of innovation, Montran offers market infrastructure solutions including RTGS, ACH, instant payments, and central securities depository systems.
finops:
- has_sources: true
  method: generated
  name: Montran Finops
  primary_unit: ''
  service_category: Payments / Capital Markets Software
  slug: montran-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/montran.png
json_schemas:
- name: Montran Account
  property_count: 13
  slug: montran-account
- name: AccountBalance
  property_count: 3
  slug: montran-accountbalance
- name: AccountBalances
  property_count: 2
  slug: montran-accountbalances
- name: AccountDetail
  property_count: 7
  slug: montran-accountdetail
- name: AccountIdentification
  property_count: 3
  slug: montran-accountidentification
- name: AccountList
  property_count: 1
  slug: montran-accountlist
- name: AccountStatementList
  property_count: 2
  slug: montran-accountstatementlist
- name: AccountStructure
  property_count: 6
  slug: montran-accountstructure
- name: AccountStructureCreate
  property_count: 4
  slug: montran-accountstructurecreate
- name: AccountStructureList
  property_count: 1
  slug: montran-accountstructurelist
- name: AlertDetail
  property_count: 10
  slug: montran-alertdetail
- name: AlertList
  property_count: 2
  slug: montran-alertlist
- name: AlertResolution
  property_count: 3
  slug: montran-alertresolution
- name: BalanceVerificationRequest
  property_count: 2
  slug: montran-balanceverificationrequest
- name: BalanceVerificationResponse
  property_count: 2
  slug: montran-balanceverificationresponse
- name: BankAccount
  property_count: 11
  slug: montran-bankaccount
- name: BankAccountList
  property_count: 1
  slug: montran-bankaccountlist
- name: BatchScreeningRequest
  property_count: 2
  slug: montran-batchscreeningrequest
- name: BatchScreeningResult
  property_count: 6
  slug: montran-batchscreeningresult
- name: Beneficiary
  property_count: 9
  slug: montran-beneficiary
- name: BeneficiaryCreate
  property_count: 7
  slug: montran-beneficiarycreate
- name: BeneficiaryList
  property_count: 2
  slug: montran-beneficiarylist
- name: BulkPaymentRequest
  property_count: 4
  slug: montran-bulkpaymentrequest
- name: BulkPaymentResponse
  property_count: 6
  slug: montran-bulkpaymentresponse
- name: ChannelDetail
  property_count: 7
  slug: montran-channeldetail
- name: ChannelHealth
  property_count: 7
  slug: montran-channelhealth
- name: ChannelList
  property_count: 1
  slug: montran-channellist
- name: ClearingBatch
  property_count: 10
  slug: montran-clearingbatch
- name: ClearingBatchList
  property_count: 2
  slug: montran-clearingbatchlist
- name: ClearingSystemDetail
  property_count: 8
  slug: montran-clearingsystemdetail
- name: ClearingSystemList
  property_count: 1
  slug: montran-clearingsystemlist
- name: ComplianceListDetail
  property_count: 7
  slug: montran-compliancelistdetail
- name: ComplianceListSummary
  property_count: 1
  slug: montran-compliancelistsummary
- name: ConsentRequest
  property_count: 6
  slug: montran-consentrequest
- name: ConsentResponse
  property_count: 6
  slug: montran-consentresponse
- name: CorporatePayment
  property_count: 14
  slug: montran-corporatepayment
- name: CorporatePaymentCreate
  property_count: 12
  slug: montran-corporatepaymentcreate
- name: CorporatePaymentList
  property_count: 2
  slug: montran-corporatepaymentlist
- name: CreditTransferInitiation
  property_count: 18
  slug: montran-credittransferinitiation
- name: CreditTransferRequest
  property_count: 9
  slug: montran-credittransferrequest
- name: DirectDebitInitiation
  property_count: 16
  slug: montran-directdebitinitiation
- name: EntityScreeningRequest
  property_count: 8
  slug: montran-entityscreeningrequest
- name: EntityScreeningResult
  property_count: 5
  slug: montran-entityscreeningresult
- name: Error
  property_count: 3
  slug: montran-error
- name: FileStatus
  property_count: 10
  slug: montran-filestatus
- name: FileUploadResponse
  property_count: 4
  slug: montran-fileuploadresponse
- name: Montran Financial Institution
  property_count: 9
  slug: montran-financial-institution
- name: FinancialInstitution
  property_count: 3
  slug: montran-financialinstitution
- name: InstantPaymentDetail
  property_count: 18
  slug: montran-instantpaymentdetail
- name: InstantPaymentRequest
  property_count: 14
  slug: montran-instantpaymentrequest
- name: InstantPaymentResponse
  property_count: 8
  slug: montran-instantpaymentresponse
- name: InternalTransfer
  property_count: 5
  slug: montran-internaltransfer
- name: InternalTransferResponse
  property_count: 7
  slug: montran-internaltransferresponse
- name: MessageDetail
  property_count: 13
  slug: montran-messagedetail
- name: MessageList
  property_count: 2
  slug: montran-messagelist
- name: MessageResponse
  property_count: 5
  slug: montran-messageresponse
- name: MessageSubmission
  property_count: 7
  slug: montran-messagesubmission
- name: Pagination
  property_count: 4
  slug: montran-pagination
- name: Montran Payment
  property_count: 25
  slug: montran-payment
- name: PaymentCancellationRequest
  property_count: 2
  slug: montran-paymentcancellationrequest
- name: PaymentCancellationResponse
  property_count: 4
  slug: montran-paymentcancellationresponse
- name: PaymentDetail
  property_count: 18
  slug: montran-paymentdetail
- name: PaymentInitiation
  property_count: 15
  slug: montran-paymentinitiation
- name: PaymentInitiationResponse
  property_count: 4
  slug: montran-paymentinitiationresponse
- name: PaymentList
  property_count: 2
  slug: montran-paymentlist
- name: PaymentResponse
  property_count: 6
  slug: montran-paymentresponse
- name: PaymentReturnRequest
  property_count: 2
  slug: montran-paymentreturnrequest
- name: PaymentReturnResponse
  property_count: 4
  slug: montran-paymentreturnresponse
- name: PaymentStatus
  property_count: 7
  slug: montran-paymentstatus
- name: PaymentStatusResponse
  property_count: 6
  slug: montran-paymentstatusresponse
- name: RequestToPayDetail
  property_count: 13
  slug: montran-requesttopaydetail
- name: RequestToPayRequest
  property_count: 10
  slug: montran-requesttopayrequest
- name: RequestToPayResponse
  property_count: 3
  slug: montran-requesttopayresponse
- name: Montran Screening Result
  property_count: 10
  slug: montran-screening-result
- name: ScreeningChannelList
  property_count: 1
  slug: montran-screeningchannellist
- name: ScreeningMatch
  property_count: 9
  slug: montran-screeningmatch
- name: ScreeningRequest
  property_count: 5
  slug: montran-screeningrequest
- name: ScreeningResult
  property_count: 6
  slug: montran-screeningresult
- name: StatusHistoryEntry
  property_count: 4
  slug: montran-statushistoryentry
- name: SwiftMessageList
  property_count: 2
  slug: montran-swiftmessagelist
- name: Montran Transaction
  property_count: 16
  slug: montran-transaction
- name: TransactionData
  property_count: 14
  slug: montran-transactiondata
- name: TransactionList
  property_count: 2
  slug: montran-transactionlist
- name: TransformRequest
  property_count: 5
  slug: montran-transformrequest
- name: TransformResponse
  property_count: 6
  slug: montran-transformresponse
- name: ValidateRequest
  property_count: 3
  slug: montran-validaterequest
- name: ValidationResult
  property_count: 2
  slug: montran-validationresult
- name: VirtualAccount
  property_count: 14
  slug: montran-virtualaccount
- name: VirtualAccountBalance
  property_count: 7
  slug: montran-virtualaccountbalance
- name: VirtualAccountCreate
  property_count: 9
  slug: montran-virtualaccountcreate
- name: VirtualAccountList
  property_count: 2
  slug: montran-virtualaccountlist
- name: VirtualAccountUpdate
  property_count: 4
  slug: montran-virtualaccountupdate
- name: VirtualIban
  property_count: 6
  slug: montran-virtualiban
- name: VirtualIbanCreate
  property_count: 3
  slug: montran-virtualibancreate
- name: VirtualIbanList
  property_count: 2
  slug: montran-virtualibanlist
- name: VirtualTransactionList
  property_count: 2
  slug: montran-virtualtransactionlist
json_structures:
- name: Montran Structure
  property_count: 0
  slug: montran-structure
jsonld:
- class_count: 1
  name: Montran Context
  property_count: 8
  slug: montran-context
layout: provider
modified: '2026-05-19'
name: Montran
nav: Providers
network: true
overview: 'Montran publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 43 APIs, including Account Information API, Account Structures API, Accounts API, and 40 more. Tagged areas include Banking, Central Banking, Financial Services, ISO 20022, and Market Infrastructure.


  The Montran catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Montran''s developer surface includes authentication, developer portal, documentation, engineering blog, support, and 20 more developer resources.'
plans:
- name: Montran Plans Pricing
  plan_count: 1
  slug: montran-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: Montran Rate Limits
  slug: montran-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Montran — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: montran-jsonschema-spectral-rules
scopes:
- name: Montran Scopes
  scope_count: 2
  slug: montran-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 20.4
      score: 28.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.04
  coverage:
    artifact_dirs: 27
    catalog_earned: 56.3
    catalog_earned_first_party: 0.0
    catalog_gap: 58.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 9.8
    contract_quality: 66.3
    developer_ergonomics: 38.4
    discoverability: 62.5
    operational_transparency: 4.8
  previous_composite: 40.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 29
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 28.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/montran/montran-2026-06-20T185750.png
security:
- kind: authentication
  name: Montran Authentication
  slug: montran-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Montran Domain Security
  slug: montran-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: montran
tags:
- Banking
- Central Banking
- Financial Services
- ISO 20022
- Market Infrastructure
- Messaging
- Payments
- Real-Time Payments
- SWIFT
website: https://www.montran.com/
---
