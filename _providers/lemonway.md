---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 60
  human_in_the_loop: 3
  name: Lemonway Agentic Access
  operation_count: 88
  slug: lemonway-agentic-access
  summary_line: 88 operations · 60 acting · 3 human-in-the-loop
api_count: 3
apis:
- baseURL: https://api.lemonway.com
  baseurl_source: declared
  description: The Accounts | Admin API from Lemonway — 9 operation(s) for accounts | admin.
  name: Lemonway Accounts | Admin API
  phrasing_intents:
  - id: Accounts_BalancesGet
    intent: List balances of payment accounts
    question: How do I see the balance of every payment account?
  - id: Accounts_RetrievePost
    intent: Get detailed data for several payment accounts
    question: How do I fetch the balance, type and email of several payment accounts at once?
  - id: Accounts_BalancesHistoryGet
    intent: Get a payment account's balance history
    question: How do I see a payment account's balance at a past date?
  - id: Accounts_TransactionsGet
    intent: List a payment account's transactions
    question: How do I see all the money-in, money-out and P2P transactions for a payment account?
  - id: Accounts_AccountSingleGet
    intent: Get detailed data for one payment account
    question: How do I get the balance, type and email of a single payment account?
  - id: Accounts_BlockedPut
    intent: Block or unblock a payment account
    question: How do I freeze a payment account?
  - id: Accounts_DocumentGet
    intent: List documents on a payment account
    question: Which documents are on file for a payment account?
  - id: Accounts_DocumentsSignInitPost
    intent: Start an electronic signature for an account document
    question: How do I generate an e-signature for a document on a payment account?
  phrasing_ops: 9
  slug: lemonway-accounts-admin-api
- baseURL: https://api.lemonway.com
  baseurl_source: declared
  description: The accounts API from Lemonway — 9 operation(s) for accounts.
  name: Lemonway Accounts API
  phrasing_intents:
  - id: AccountsController_get
    intent: List individual and corporate accounts
    question: Which individual and corporate accounts exist in Lemonway?
  - id: AccountsController_createIndividual
    intent: Create an individual account for onboarding
    question: How do I create an individual Lemonway account for a new user?
  - id: AccountsController_createIndividualProfile
    intent: Add a profile to an accepted individual account
    question: How do I add a profile to an individual account that has already been accepted?
  - id: AccountsController_createIndividualWallet
    intent: Add a wallet to an accepted individual profile
    question: How do I add a wallet to an individual profile that has already been accepted?
  - id: AccountsController_createLegalEntity
    intent: Create a legal entity account
    question: How do I register a company as a Lemon Way account?
  - id: AccountsController_createLegalEntityProfile
    intent: Add a profile to an accepted corporate account
    question: How do I add a profile to a corporate account that has already been accepted?
  - id: AccountsController_createLegalEntityWallet
    intent: Add a wallet to an accepted corporate profile
    question: How do I add a wallet to a corporate profile that has already been accepted?
  - id: AccountsController_getFile
    intent: Download an uploaded document for an account
    question: How do I download an application form or articles of association for an account?
  phrasing_ops: 9
  slug: lemonway-accounts-api
- baseURL: https://api.lemonway.com
  baseurl_source: declared
  description: The Accounts | Create & KYC API from Lemonway — 7 operation(s) for accounts | create & kyc.
  name: Lemonway Accounts | Create & KYC API
  phrasing_intents:
  - id: Accounts_IndividualPost
    intent: Create an individual payment account
    question: How do I create a personal Lemonway payment account for a customer?
  - id: Accounts_KycStatusGet
    intent: Find KYC changes since a date
    question: Which users, documents or IBANs changed KYC status since a given date?
  - id: Accounts_LegalPost
    intent: Create a legal payment account
    question: How do I create a company payment account for a business?
  - id: Accounts_AddUltimateBeneficialOwner
    intent: Add an ultimate beneficial owner to a legal account
    question: How do I link a beneficial owner to a company account?
  - id: Accounts_UpdateUltimateBeneficialOwner
    intent: Update an ultimate beneficial owner
    question: Can I change the details of an existing beneficial owner?
  - id: Accounts_GetUltimateBeneficialOwner
    intent: List beneficial owners of a legal account
    question: Who are the ultimate beneficial owners of a company account?
  - id: Accounts_DocumentsUploadPost
    intent: Upload KYC documents for an account
    question: How do I upload a customer's ID document for KYC?
  phrasing_ops: 7
  slug: lemonway-accounts-create-kyc-api
- baseURL: https://api.lemonway.com
  baseurl_source: declared
  description: The Accounts | Update API from Lemonway — 3 operation(s) for accounts | update.
  name: Lemonway Accounts | Update API
  phrasing_intents:
  - id: Accounts_IndividualPut
    intent: Update an individual client's payment account
    question: How do I change an individual client's email or phone number?
  - id: Accounts_KycstatusPut
    intent: Update a payment account's KYC status
    question: Can I close an account that still has a balance?
  - id: Accounts_LegalSinglePut
    intent: Update a legal client's payment account
    question: How do I update a company's details on its payment account?
  phrasing_ops: 3
  slug: lemonway-accounts-update-api
- baseURL: https://api.lemonway.com
  baseurl_source: declared
  description: The Disputes API from Lemonway — 1 operation(s) for disputes.
  name: Lemonway Disputes API
  phrasing_intents:
  - id: Disputes_DisputesGet
    intent: List card disputes opened since a date
    question: Which card disputes were opened since a given date?
  phrasing_ops: 1
  slug: lemonway-disputes-api
- baseURL: https://api.lemonway.com
  baseurl_source: declared
  description: The legal-entity-onboarding API from Lemonway — 1 operation(s) for legal-entity-onboarding.
  name: Lemonway Legal Entity Onboarding API
  phrasing_intents:
  - id: LegalEntityOnboardingsController_uploadOnboardingDocument
    intent: Upload a document for a legal entity onboarding
    question: How do I upload an ID or bank statement for a company onboarding?
  phrasing_ops: 1
  slug: lemonway-legal-entity-onboarding-api
- baseURL: https://api.lemonway.com
  baseurl_source: declared
  description: The MoneyIns | APM API from Lemonway — 1 operation(s) for moneyins | apm.
  name: Lemonway MoneyIns | APM API
  phrasing_intents:
  - id: MoneyIns_MoneyInApmInitAsync
    intent: Start a payment through an APM
    question: How do I start a payment through an APM?
  phrasing_ops: 1
  slug: lemonway-moneyins-apm-api
- baseURL: https://api.lemonway.com
  baseurl_source: declared
  description: The MoneyIns | BNPL API from Lemonway — 2 operation(s) for moneyins | bnpl.
  name: Lemonway MoneyIns | BNPL API
  phrasing_intents:
  - id: MoneyIns_CreateBnplPayment
    intent: Start a buy-now-pay-later payment
    question: How do I set up a deferred payment plan for a customer?
  - id: MoneyIns_GetBnplPaymentPlans
    intent: List activated buy-now-pay-later plans
    question: Which deferred payment plans can I offer to my customers?
  phrasing_ops: 2
  slug: lemonway-moneyins-bnpl-api
- baseURL: https://api.lemonway.com
  baseurl_source: declared
  description: The MoneyIns | Cards API from Lemonway — 11 operation(s) for moneyins | cards.
  name: Lemonway MoneyIns | Cards API
  phrasing_intents:
  - id: MoneyIns_MoneyInGet
    intent: Look up a card payment
    question: How do I check the status of a card payment I initiated?
  - id: MoneyIns_CardCreatePost
    intent: Credit an account with a card payment
    question: How do I credit a payment account with a card payment without going through a PSP?
  - id: MoneyIns_CardDirect3DConfirmPut
    intent: Confirm a 3D Secure card payment
    question: How do I finalize a card payment after the customer passed 3D Secure authentication?
  - id: MoneyIns_CardWebInitPost
    intent: Start a web card payment
    question: How do I start a card payment that opens in a browser window?
  - id: MoneyIns_CardGet
    intent: Get a registered card's details
    question: What details are stored for a card I registered?
  - id: MoneyIns_CardRebill
    intent: Charge a registered card
    question: How do I charge a card I already registered?
  - id: MoneyIns_CardSubscriptionPost
    intent: Set up monthly recurring payments
    question: How do I set up a card to be charged monthly?
  - id: MoneyIns_CardUnregisterPut
    intent: Unregister a card from an account
    question: How do I unlink a card from a payment account?
  phrasing_ops: 11
  slug: lemonway-moneyins-cards-api
- baseURL: https://api.lemonway.com
  baseurl_source: declared
  description: The MoneyIns | Cheque API from Lemonway — 2 operation(s) for moneyins | cheque.
  name: Lemonway MoneyIns | Cheque API
  phrasing_intents:
  - id: MoneyIns_ChequeGet
    intent: Search cheque money-in entries
    question: Which cheques have been received by Lemonway since a given date?
  - id: MoneyIns_ChequeInitPost
    intent: Register a cheque for a money-in
    question: How do I register a cheque so it can be credited to a payment account?
  phrasing_ops: 2
  slug: lemonway-moneyins-cheque-api
- baseURL: https://api.lemonway.com
  baseurl_source: declared
  description: The MoneyIns | Direct Debits API from Lemonway — 7 operation(s) for moneyins | direct debits.
  name: Lemonway MoneyIns | Direct Debits API
  phrasing_intents:
  - id: MoneyIns_SddGet
    intent: List SEPA Direct Debit money-ins
    question: Which SEPA Direct Debit money-ins changed since a given date?
  - id: MoneyIns_SddInitPost
    intent: Request a SEPA Direct Debit
    question: How do I debit a customer's bank account by SEPA Direct Debit?
  - id: MoneyIns_SddMandatePost
    intent: Register a SEPA Direct Debit mandate
    question: How do I register a customer's bank account for SEPA Direct Debit?
  - id: MoneyIns_SddMandateUnregisterPut
    intent: Deactivate a SEPA Direct Debit mandate
    question: How do I stop a SEPA Direct Debit mandate from being used?
  - id: MoneyIns_MandateGet
    intent: Get the SEPA Direct Debit mandate on an account
    question: Which SEPA Direct Debit mandate is registered on a payment account?
  - id: MoneyIns_MandateGetDocument
    intent: Download a SEPA Direct Debit mandate document
    question: How do I download the signed mandate document for a payment account?
  - id: MoneyIns_CancelPut
    intent: Cancel a SEPA Direct Debit request
    question: How do I cancel a pre-authorized SEPA Direct Debit request?
  phrasing_ops: 7
  slug: lemonway-moneyins-direct-debits-api
- baseURL: https://api.lemonway.com
  baseurl_source: declared
  description: The MoneyIns | Local Payments API from Lemonway — 7 operation(s) for moneyins | local payments.
  name: Lemonway MoneyIns | Local Payments API
  phrasing_intents:
  - id: MoneyIns_MbwayInitPost
    intent: Initialize an MB WAY payment
    question: How do I collect a payment from a customer's smartphone with MB WAY?
  - id: MoneyIns_MobilePayInitPost
    intent: Initialize a deprecated MobilePay payment
    question: Can I still initialize a MobilePay payment through Lemonway?
  - id: MoneyIns_MultibancoInitPost
    intent: Initialize a Multibanco payment
    question: How do I collect a payment at a Portuguese ATM with Multibanco?
  - id: MoneyIns_PayshopInitPost
    intent: Initialize a deprecated Payshop payment
    question: Can I still initialize a Payshop payment for in-store cash payments?
  - id: MoneyIns_PayTrailInitPost
    intent: Initialize a deprecated PayTrail payment
    question: Can I still initialize a PayTrail payment?
  - id: MoneyIns_SofortInitPost
    intent: Initialize a deprecated Sofort payment
    question: Can I still initialize a Sofort payment?
  - id: MoneyIns_TrustlyInitPost
    intent: Initialize a Trustly payment
    question: How do I collect a payment from a customer's bank account with Trustly?
  phrasing_ops: 7
  slug: lemonway-moneyins-local-payments-api
- baseURL: https://api.lemonway.com
  baseurl_source: declared
  description: The MoneyIns | Pay by Bank API from Lemonway — 2 operation(s) for moneyins | pay by bank.
  name: Lemonway MoneyIns | Pay by Bank API
  phrasing_intents:
  - id: MoneyIns_GetMoneyInBanks
    intent: List banks for Pay by Bank transfers
    question: Which banks can I offer for Pay by Bank transfers?
  - id: MoneyIns_MoneyInTransferInit
    intent: Start a Pay by Bank transfer
    question: How do I send money into a Lemonway account by bank transfer?
  phrasing_ops: 2
  slug: lemonway-moneyins-pay-by-bank-api
- baseURL: https://api.lemonway.com
  baseurl_source: declared
  description: The MoneyIns | Pay by Link API from Lemonway — 3 operation(s) for moneyins | pay by link.
  name: Lemonway MoneyIns | Pay by Link API
  phrasing_intents:
  - id: MoneyIns_CardPaymentFormPost
    intent: Create a pay-by-link form
    question: How do I accept card payments by sending a link to the payer?
  - id: MoneyIns_PaymentFormCompletedGet
    intent: Get a completed pay-by-link form
    question: Has the payer completed the pay-by-link form I sent them?
  - id: MoneyIns_PaymentFormDisablePut
    intent: Disable a pay-by-link form
    question: How do I stop a pay-by-link form from accepting payments?
  phrasing_ops: 3
  slug: lemonway-moneyins-pay-by-link-api
- baseURL: https://api.lemonway.com
  baseurl_source: declared
  description: The MoneyIns | PayPal API from Lemonway — 2 operation(s) for moneyins | paypal.
  name: Lemonway MoneyIns | PayPal API
  phrasing_intents:
  - id: MoneyIns_MoneyInPayPalInit
    intent: Start a PayPal payment on my platform
    question: How do I let a buyer pay me with PayPal on my Lemonway platform?
  - id: MoneyIns_PayPalTransactionResume
    intent: Resume a PayPal payment after the buyer returns
    question: What happens after a buyer returns from PayPal to my site?
  phrasing_ops: 2
  slug: lemonway-moneyins-paypal-api
- baseURL: https://api.lemonway.com
  baseurl_source: declared
  description: The MoneyIns | Transfers In API from Lemonway — 1 operation(s) for moneyins | transfers in.
  name: Lemonway MoneyIns | Transfers In API
  phrasing_intents:
  - id: MoneyIns_BankwireGet
    intent: List fund transfer Money-Ins
    question: Which bank wire transfers have come in to Lemonway since a date?
  phrasing_ops: 1
  slug: lemonway-moneyins-transfers-in-api
- baseURL: https://api.lemonway.com
  baseurl_source: declared
  description: The MoneyIns | Virtual IBAN API from Lemonway — 3 operation(s) for moneyins | virtual iban.
  name: Lemonway MoneyIns | Virtual IBAN API
  phrasing_intents:
  - id: MoneyIns_BankwireIbanCountGet
    intent: Get virtual IBAN count and limits
    question: How many virtual IBANs have I issued so far?
  - id: MoneyIns_BankwireIbanCreatePost
    intent: Create a dedicated virtual IBAN
    question: How do I get a dedicated virtual IBAN for a payment account?
  - id: MoneyIns_BankwireIbanDisablePost
    intent: Disable a dedicated virtual IBAN
    question: How do I disable a dedicated virtual IBAN?
  phrasing_ops: 3
  slug: lemonway-moneyins-virtual-iban-api
- baseURL: https://api.lemonway.com
  baseurl_source: declared
  description: The MoneyOuts API from Lemonway — 6 operation(s) for moneyouts.
  name: Lemonway Money Outs API
  phrasing_intents:
  - id: MoneyOuts_MoneyOutPostAsync
    intent: Send a money-out to a bank account
    question: How do I send money from a payment account to a client's bank account?
  - id: MoneyOuts_MoneyOutGet
    intent: Search money-out transfers
    question: How do I look up a money-out transfer by its ID?
  - id: MoneyOuts_IbanPost
    intent: Add an IBAN to a payment account
    question: How do I register a client's IBAN so I can pay them out?
  - id: MoneyOuts_IbanExtendedPost
    intent: Add a non-IBAN bank account to a payment account
    question: How do I register a client's bank account in a non-IBAN format?
  - id: MoneyOuts_IbanUnregisterPut
    intent: Disable an IBAN on a payment account
    question: How do I stop paying a client by an old IBAN?
  - id: MoneyOuts_IbanGet
    intent: Get the IBAN on a payment account
    question: Which IBAN is linked to a payment account?
  - id: MoneyOuts_CancelPut
    intent: Cancel a money-out transfer
    question: How do I cancel a money-out that hasn't settled yet?
  phrasing_ops: 7
  slug: lemonway-moneyouts-api
- baseURL: https://api.lemonway.com
  baseurl_source: declared
  description: REST API for online KYC/KYB onboarding flows, enabling marketplace operators to collect identity verification, document uploads, and account creation for both individual and legal entity account holde
  name: Lemonway Onboarding API
  phrasing_intents:
  - id: IndividualOnboardingsController_uploadOnboardingDocument
    intent: Upload a document for an individual onboarding
    question: How do I upload an ID or proof of address for an individual customer being onboarded?
  phrasing_ops: 1
  slug: lemonway-onboarding-api
- baseURL: https://api.lemonway.com
  baseurl_source: declared
  description: The onboardings API from Lemonway — 5 operation(s) for onboardings.
  name: Lemonway Onboardings API
  phrasing_intents:
  - id: OnboardingsController_createAssociationOnboarding
    intent: Start association onboarding
    question: How do I start the online onboarding for a legal entity with profile status AWAITING_INFORMATION?
  - id: OnboardingsController_createCompanyOnboarding
    intent: Start company onboarding
    question: How do I onboard a limited company whose profile is AWAITING_INFORMATION?
  - id: OnboardingsController_createOnboarding
    intent: Start individual onboarding
    question: How do I start the online onboarding for a sole trader whose profile is AWAITING_INFORMATION?
  - id: OnboardingsController_createSoleTraderOnboarding
    intent: Start onboarding for a sole trader
    question: How does a sole trader sign up for a Lemon Wallet account?
  - id: OnboardingsController_createUrl
    intent: Get a resume URL for in-progress onboarding
    question: How can a user resume an onboarding session they left halfway through?
  phrasing_ops: 5
  slug: lemonway-onboardings-api
- baseURL: https://api.lemonway.com
  baseurl_source: declared
  description: The P2Ps API from Lemonway — 1 operation(s) for p2ps.
  name: Lemonway P2Ps API
  phrasing_intents:
  - id: P2Ps_P2pPost
    intent: Send a peer-to-peer payment between payment accounts
    question: How do I send money from one Lemonway payment account to another?
  - id: P2Ps_P2pGet
    intent: Search P2P transactions between payment accounts
    question: How do I find a peer-to-peer transfer between two payment accounts?
  phrasing_ops: 2
  slug: lemonway-p2ps-api
- baseURL: https://api.lemonway.com
  baseurl_source: declared
  description: The Refunds API from Lemonway — 2 operation(s) for refunds.
  name: Lemonway Refunds API
  phrasing_intents:
  - id: Refunds_RefundPut
    intent: Refund a Money-In transaction
    question: Can I refund a Money-In back to the card that paid it?
  - id: Refunds_RefundCreatePut
    intent: Refund a payment without the PSP
    question: How do I refund a payment without going through my payment service provider?
  phrasing_ops: 2
  slug: lemonway-refunds-api
artifact_total: 98
common:
- group: other
  href: https://artifacts.apis.io/lemonway/capabilities/lemonway-capability-edges.yml
  title: Lemonway Business Capability Map
  type: CapabilityMap
  url: capabilities/lemonway-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lemonway/agentic-access/lemonway-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lemonway-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lemonway/rules/lemonway-rules.yml
  title: ''
  type: Spectral
  url: rules/lemonway-rules.yml
- group: design
  href: https://artifacts.apis.io/lemonway/json-ld/lemonway-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lemonway-context.jsonld
- group: design
  href: https://artifacts.apis.io/lemonway/vocabulary/lemonway-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lemonway-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lemonway/data-model/lemonway-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lemonway-data-model.yml
- group: auth
  href: https://artifacts.apis.io/lemonway/security/lemonway-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/lemonway-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/lemonway/errors/lemonway-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lemonway-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lemonway/conformance/lemonway-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lemonway-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lemonway/llms/lemonway-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lemonway-llms.txt
- group: agent
  href: https://artifacts.apis.io/lemonway/well-known/lemonway-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lemonway-well-known.yml
- group: other
  href: https://artifacts.apis.io/lemonway/hosts/lemonway-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lemonway-hosts.yml
- group: other
  href: https://artifacts.apis.io/lemonway/vendors/lemonway-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lemonway-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lemonway.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.lemonway.com/press
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.lemonway.com/
- group: auth
  href: https://artifacts.apis.io/lemonway/authentication/lemonway-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lemonway-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/lemonway/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/lemonway/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lemonway/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: auth
  href: https://artifacts.apis.io/lemonway/security/lemonway-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lemonway-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lemonway/security/lemonway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lemonway-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lemonway.com/en
- group: other
  title: ''
  type: Developers
  url: https://www.lemonway.com/en/developers
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.lemonway.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lemonway.com/en/pricing
- group: operate
  title: ''
  type: Status
  url: https://documentation.lemonway.com/page/api-status
- group: operate
  title: ''
  type: ChangeLog
  url: https://documentation.lemonway.com/page/changelog
- group: operate
  title: ''
  type: Support
  url: https://support.lemonway.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.lemonway.com/en/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lemonway
- group: build
  title: ''
  type: GitHub
  url: https://github.com/lemonwaysas
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lemonway.com/en/legal-notice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lemonway.com/en/privacy-policy
created: '2026-06-13'
description: Lemonway is a European payment institution regulated by the French ACPR (registration 16568) since 2012, providing REST APIs for marketplace payments including IBAN wallet creation, bank transfers, card payments, KYC/KYB verification, P2P transfers, and crowdfunding platform payment flows. Trusted by over 1,400 marketplaces across Europe.
finops:
- has_sources: true
  method: derived
  name: Finops
  primary_unit: transaction
  service_category: ''
  slug: finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lemonway.png
json_schemas:
- name: AccountBalanceOutput
  property_count: 3
  slug: lemonway-account-balance-output
- name: AccountDetailsBatchInput
  property_count: 1
  slug: lemonway-account-details-batch-input
- name: AccountDocumentsOutput
  property_count: 2
  slug: lemonway-account-documents-output
- name: AccountIbansOutput
  property_count: 2
  slug: lemonway-account-ibans-output
- name: AccountMandatsOutput
  property_count: 2
  slug: lemonway-account-mandats-output
- name: CreateAccountResponse
  property_count: 3
  slug: lemonway-create-account-response
- name: CreateBnplPaymentInput
  property_count: 14
  slug: lemonway-create-bnpl-payment-input
- name: CreateIBANInput
  property_count: 4
  slug: lemonway-create-ibaninput
- name: CreateIBANOutput
  property_count: 11
  slug: lemonway-create-ibanoutput
- name: CreateIndividualAccountRequest
  property_count: 4
  slug: lemonway-create-individual-account-request
- name: CreateLegalEntityAccountRequest
  property_count: 5
  slug: lemonway-create-legal-entity-account-request
- name: CreateOnboardingCompanyRequest
  property_count: 5
  slug: lemonway-create-onboarding-company-request
- name: CreatePaymentFormInput
  property_count: 16
  slug: lemonway-create-payment-form-input
- name: CreateProfileRequest
  property_count: 4
  slug: lemonway-create-profile-request
- name: DisableIBANInput
  property_count: 1
  slug: lemonway-disable-ibaninput
- name: DisableIBANOutput
  property_count: 3
  slug: lemonway-disable-ibanoutput
- name: EnrolmentInitInput
  property_count: 6
  slug: lemonway-enrolment-init-input
- name: GetAccountResponse
  property_count: 12
  slug: lemonway-get-account-response
- name: GetChargebacksOutput
  property_count: 3
  slug: lemonway-get-chargebacks-output
- name: GetMoneyInBanksOutput
  property_count: 2
  slug: lemonway-get-money-in-banks-output
- name: GetMoneyInChequeDetailsOutput
  property_count: 3
  slug: lemonway-get-money-in-cheque-details-output
- name: GetMoneyInIBANDetailsOutput
  property_count: 3
  slug: lemonway-get-money-in-ibandetails-output
- name: GetMoneyInSddOutput
  property_count: 3
  slug: lemonway-get-money-in-sdd-output
- name: GetPaymentDetailsOutput
  property_count: 3
  slug: lemonway-get-payment-details-output
- name: GetVibanCountOutput
  property_count: 6
  slug: lemonway-get-viban-count-output
- name: InitApmTransactionInput
  property_count: 6
  slug: lemonway-init-apm-transaction-input
- name: InitApmTransactionOutput
  property_count: 3
  slug: lemonway-init-apm-transaction-output
- name: InitPayPalTransactionInput
  property_count: 6
  slug: lemonway-init-pay-pal-transaction-input
- name: InitPayPalTransactionOutput
  property_count: 4
  slug: lemonway-init-pay-pal-transaction-output
- name: MandateGetDocumentOutput
  property_count: 3
  slug: lemonway-mandate-get-document-output
- name: MoneyInChequeInitInput
  property_count: 14
  slug: lemonway-money-in-cheque-init-input
- name: MoneyInChequeInitOutput
  property_count: 2
  slug: lemonway-money-in-cheque-init-output
- name: MoneyInMbwayInitInput
  property_count: 8
  slug: lemonway-money-in-mbway-init-input
- name: MoneyInMobilePayInitInput
  property_count: 7
  slug: lemonway-money-in-mobile-pay-init-input
- name: MoneyInMultibancoInitInput
  property_count: 9
  slug: lemonway-money-in-multibanco-init-input
- name: MoneyInOutput
  property_count: 2
  slug: lemonway-money-in-output
- name: MoneyInPayTrailInitInput
  property_count: 7
  slug: lemonway-money-in-pay-trail-init-input
- name: MoneyInPayshopInitInput
  property_count: 7
  slug: lemonway-money-in-payshop-init-input
- name: MoneyInSddInitInput
  property_count: 8
  slug: lemonway-money-in-sdd-init-input
- name: MoneyInTransferInitInput
  property_count: 12
  slug: lemonway-money-in-transfer-init-input
- name: MoneyInTransferInitOutput
  property_count: 3
  slug: lemonway-money-in-transfer-init-output
- name: MoneyInTrustlyInitInput
  property_count: 10
  slug: lemonway-money-in-trustly-init-input
- name: MoneyInWebInitInput
  property_count: 18
  slug: lemonway-money-in-web-init-input
- name: MoneyOutInput
  property_count: 7
  slug: lemonway-money-out-input
- name: RefundMoneyInCreateInput
  property_count: 4
  slug: lemonway-refund-money-in-create-input
- name: RefundMoneyInInput
  property_count: 2
  slug: lemonway-refund-money-in-input
- name: RefundMoneyInOutput
  property_count: 2
  slug: lemonway-refund-money-in-output
- name: RegisterIBANExtendedInput
  property_count: 14
  slug: lemonway-register-ibanextended-input
- name: RegisterIBANExtendedOutput
  property_count: 3
  slug: lemonway-register-ibanextended-output
- name: RegisterIBANInput
  property_count: 7
  slug: lemonway-register-ibaninput
- name: RegisterIBANOutput
  property_count: 3
  slug: lemonway-register-ibanoutput
- name: RegisterIndividualAccountInput
  property_count: 15
  slug: lemonway-register-individual-account-input
- name: RegisterLegalAccountInput
  property_count: 16
  slug: lemonway-register-legal-account-input
- name: RegisterSddMandateInput
  property_count: 14
  slug: lemonway-register-sdd-mandate-input
- name: SendPaymentInput
  property_count: 8
  slug: lemonway-send-payment-input
- name: SendPaymentOutput
  property_count: 2
  slug: lemonway-send-payment-output
- name: SignDocumentInitInput
  property_count: 4
  slug: lemonway-sign-document-init-input
- name: SignDocumentInitOutput
  property_count: 2
  slug: lemonway-sign-document-init-output
- name: UnregisterSddMandateInput
  property_count: 1
  slug: lemonway-unregister-sdd-mandate-input
- name: UpdateAccountStatusInput
  property_count: 1
  slug: lemonway-update-account-status-input
- name: UpdateAccountStatusOutput
  property_count: 2
  slug: lemonway-update-account-status-output
- name: UpdateIndividualAccountDetailsInput
  property_count: 12
  slug: lemonway-update-individual-account-details-input
- name: UpdateIndividualAccountDetailsOutput
  property_count: 2
  slug: lemonway-update-individual-account-details-output
- name: UpdateLegalAccountDetailsInput
  property_count: 13
  slug: lemonway-update-legal-account-details-input
- name: UpdateLegalAccountDetailsOutput
  property_count: 2
  slug: lemonway-update-legal-account-details-output
- name: UploadDocumentInput
  property_count: 4
  slug: lemonway-upload-document-input
jsonld:
- class_count: 0
  name: Lemonway Context
  property_count: 7
  slug: lemonway-context
layout: provider
modified: '2026-06-13'
name: Lemonway
nav: Providers
network: true
overview: 'Lemonway publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Accounts | Admin API, Accounts API, Accounts | Create & KYC API, and 19 more. Tagged areas include Payments, Marketplace, IBAN, KYC, and Wallets.


  The Lemonway catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lemonway''s developer surface includes authentication, documentation, pricing, status page, changelog, support, engineering blog, and 27 more developer resources.'
plans:
- name: Lemonway Price Estimates
  plan_count: 0
  slug: lemonway-price-estimates
- name: Plans
  plan_count: 14
  slug: plans
random_paper: 36
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Lemonway API Rules
  rule_count: 15
  severity_counts:
    error: 8
    hint: 0
    info: 4
    warn: 3
  slug: lemonway-rules
score:
  band: strong
  composite: 54.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 19.5
      score: 30.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.76
  coverage:
    artifact_dirs: 31
    catalog_earned: 73.6
    catalog_earned_first_party: 0.0
    catalog_gap: 41.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 54.9
    contract_governance: 22.0
    contract_quality: 67.4
    developer_ergonomics: 48.8
    discoverability: 80.4
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 54.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 22
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 30.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lemonway/lemonway-2026-06-20T184419.png
security:
- kind: authentication
  name: Lemonway Authentication
  slug: lemonway-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Lemonway Domain Security
  slug: lemonway-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Lemonway Vulnerability Disclosure
  slug: lemonway-vulnerability-disclosure
  summary_line: no policy recorded
slug: lemonway
tags:
- Payments
- Marketplace
- IBAN
- KYC
- Wallets
- Bank Transfers
- Card Payments
- Crowdfunding
- European
- PSD2
website: https://www.lemonway.com/en
---
