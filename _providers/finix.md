---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 39
  human_in_the_loop: 0
  name: Finix Agentic Access
  operation_count: 91
  slug: finix-agentic-access
  summary_line: 91 operations · 39 acting
api_count: 1
apis:
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/authorizations.md''}'
  name: Finix Authorizations API
  phrasing_intents:
  - id: createAuthorization
    intent: Authorize a card payment
    question: How do I authorize an in-person card swipe before capturing?
  - id: listAuthorizations
    intent: List authorization captures
    question: Which card authorizations were captured for a given amount?
  - id: getAuthorization
    intent: Get an authorization
    question: What are the details of a specific authorization?
  - id: captureAuthorization
    intent: Capture an authorization
    question: How do I capture an authorized amount?
  - id: voidAuthorization
    intent: Void an authorization
    question: How do I void an authorization so funds are released?
  phrasing_ops: 5
  slug: finix-authorizations-api
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/balance-transfers.md''}'
  name: Finix Balance Transfers API
  phrasing_intents:
  - id: createBalanceTransfer
    intent: Transfer funds between platform accounts
    question: How do I move funds from my operating account to a beneficiary?
  - id: listBalanceTransfers
    intent: List balance transfers
    question: Which balance transfers have been made to or from my platform?
  - id: getBalanceTransfers
    intent: Get a balance transfer
    question: What are the details of one balance transfer?
  phrasing_ops: 3
  slug: finix-balance-transfers-api
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/compliance-forms.md''}'
  name: Finix Compliance Forms API
  phrasing_intents:
  - id: get
    intent: Get a compliance form
    question: How do I fetch a PCI compliance form after a webhook?
  - id: updateComplianceForms
    intent: Complete a PCI compliance form
    question: How do I mark a PCI compliance form as completed?
  - id: listComplianceForms
    intent: List compliance forms
    question: Which compliance forms are still pending?
  phrasing_ops: 3
  slug: finix-compliance-forms-api
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/devices.md''}'
  name: Finix Devices API
  phrasing_intents:
  - id: updateDevice
    intent: Activate, reboot or deactivate a terminal
    question: How do I activate a payment terminal with an activation code?
  - id: getDevice
    intent: Get a payment terminal device
    question: What are the details of a specific payment terminal?
  - id: getDeviceConnection
    intent: Check a terminal's connection status
    question: Is a particular terminal connected right now?
  - id: createMerchantDevice
    intent: Create a payment terminal for a merchant
    question: How do I add a new payment terminal to a merchant?
  phrasing_ops: 4
  slug: finix-devices-api
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/disputes.md''}'
  name: Finix Disputes API
  phrasing_intents:
  - id: listDisputes
    intent: List chargeback disputes
    question: Which chargeback disputes are open against my account?
  - id: getDispute
    intent: Get a chargeback dispute
    question: What are the details of one chargeback dispute?
  - id: updateDispute
    intent: Tag a chargeback dispute
    question: Can I add tags to a dispute to track it?
  - id: createDisputeEvidence
    intent: Upload evidence files for a dispute
    question: How do I upload proof documents for a chargeback?
  - id: listDisputeEvidence
    intent: List evidence for a dispute
    question: What evidence has been uploaded for a dispute?
  - id: getDisputeEvidence
    intent: Get one evidence file for a dispute
    question: Has a specific piece of dispute evidence been uploaded?
  - id: updateDisputeEvidence
    intent: Tag a dispute evidence file
    question: Can I tag a single evidence file on a dispute?
  - id: listDisputesAdjustments
    intent: List adjustment transfers for a dispute
    question: What adjustment transfers have been applied to a dispute?
  phrasing_ops: 11
  slug: finix-disputes-api
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/fee-profiles.md''}'
  name: Finix Fee Profiles API
  phrasing_intents:
  - id: listFeeProfiles
    intent: List fee profiles
    question: Which fee profiles are set up for my applications?
  - id: createFeeProfile
    intent: Create a fee profile
    question: How do I set up a fee profile for a card application?
  - id: getFeeProfile
    intent: Get a fee profile
    question: What fees are configured in a particular fee profile?
  phrasing_ops: 3
  slug: finix-fee-profiles-api
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/files.md''}'
  name: Finix Files API
  phrasing_intents:
  - id: createFiles
    intent: Create a file resource before uploading
    question: How do I create a file resource before uploading a document?
  - id: listFiles
    intent: List uploaded files
    question: Which files have I uploaded to Finix?
  - id: getFile
    intent: Get a file resource
    question: What are the details of a file I created?
  - id: listExternalLinks
    intent: List external links on a file
    question: Which external links have been created for a file?
  - id: createExternalLink
    intent: Create an external link to a file
    question: How do I share a file with a link so someone can upload to it?
  - id: uploadFile
    intent: Upload a file to a file resource
    question: How do I upload a document to a file resource?
  - id: downloadFile
    intent: Download an uploaded file
    question: How do I download a file I uploaded?
  - id: getExternalLink
    intent: Get an external link on a file
    question: What are the details of one external link on a file?
  phrasing_ops: 8
  slug: finix-files-api
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/identities.md''}'
  name: Finix Identities API
  phrasing_intents:
  - id: createIdentity
    intent: Create an identity
    question: How do I create an identity for a buyer or merchant?
  - id: listIdentities
    intent: List identities
    question: Which identities have been created for a given business name?
  - id: getIdentity
    intent: Fetch an identity
    question: What details are stored on a specific identity?
  - id: updateIdentity
    intent: Update an identity
    question: Can I update an existing identity's details?
  - id: createAssociatedIdentity
    intent: Add an owner identity
    question: How do I add an owner's identity for a merchant?
  - id: listIdentityAssociatedIdentities
    intent: List associated identities
    question: Which associated identities belong to an identity?
  phrasing_ops: 6
  slug: finix-identities-api
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/instrument-updates.md''}'
  name: Finix Instrument Updates API
  phrasing_intents:
  - id: createPaymentInstrumentUpdate
    intent: Update card details for many customers
    question: How do I update the card details of several customers at once?
  - id: downloadInstrumentUpdate
    intent: Download a batch of instrument updates
    question: Can I download the instrument updates I created as a CSV?
  - id: getInstrumentUpdate
    intent: Check one instrument update
    question: Has a specific instrument update finished?
  phrasing_ops: 3
  slug: finix-instrument-updates-api
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/merchant-profiles.md''}'
  name: Finix Merchant Profiles API
  phrasing_intents:
  - id: listMerchantProfiles
    intent: List merchant profiles
    question: Which merchant profiles exist in my account?
  - id: getMerchantProfile
    intent: Fetch a merchant profile
    question: What are the details of a specific merchant profile?
  - id: updateMerchantProfile
    intent: Update a merchant profile
    question: How do I change the fee profile on a merchant profile?
  phrasing_ops: 3
  slug: finix-merchant-profiles-api
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/merchants.md''}'
  name: Finix Merchants API
  phrasing_intents:
  - id: createMerchant
    intent: Create a merchant under an identity
    question: How do I start underwriting a seller by creating a merchant under an identity?
  - id: listMerchants
    intent: List merchants
    question: Which merchants have been created?
  - id: getMerchant
    intent: Fetch a merchant
    question: What are the details of one merchant?
  - id: updateMerchant
    intent: Update a merchant
    question: How do I disable a merchant so it can't create transfers?
  - id: createMerchantVerification
    intent: Verify a merchant
    question: How do I re-verify a merchant whose onboarding failed?
  phrasing_ops: 5
  slug: finix-merchants-api
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/onboarding-forms.md''}'
  name: Finix Onboarding Forms API
  phrasing_intents:
  - id: createOnboardingForm
    intent: Create an onboarding form
    question: How do I create a form where my users fill in onboarding details?
  - id: getOnboardingForm
    intent: Get an onboarding form
    question: What are the details of an onboarding form?
  - id: createOnboardingFormLink
    intent: Create a link to an onboarding form
    question: How do I create a link that lets users resume an onboarding form?
  phrasing_ops: 3
  slug: finix-onboarding-forms-api
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/payment-instruments.md''}'
  name: Finix Payment Instruments API
  phrasing_intents:
  - id: createPaymentInstrument
    intent: Save a card or bank account
    question: How do I save a customer's card number so I can charge it later?
  - id: listPaymentInstruments
    intent: List saved payment instruments
    question: Which cards and bank accounts have I saved for payments?
  - id: getPaymentInstrument
    intent: Get a saved payment instrument
    question: What details are stored for one of my saved cards?
  - id: updatePaymentInstrument
    intent: Update a saved card or bank account
    question: How do I change the billing address on a saved card?
  - id: createApplePaySession
    intent: Create an Apple Pay session
    question: How do I start an Apple Pay payment on my website?
  phrasing_ops: 5
  slug: finix-payment-instruments-api
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/payout-profiles.md''}'
  name: Finix Payout Profiles API
  phrasing_intents:
  - id: listPayoutprofiles
    intent: List payout profiles
    question: Which payout profiles exist in my account?
  - id: getPayoutprofile
    intent: Get a payout profile
    question: How do I see the details of one payout profile?
  - id: updatePayoutProfileRequest
    intent: Update a payout profile
    question: How do I change how fees and payouts are calculated for a payout profile?
  - id: fetchPayoutProfilesbyMerchant
    intent: Get a merchant's payout profile
    question: What payout profile is set up for a particular merchant?
  phrasing_ops: 4
  slug: finix-payout-profiles-api
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/settlements.md''}'
  name: Finix Settlements API
  phrasing_intents:
  - id: createIdentitySettlement
    intent: Close the accruing settlement for a merchant
    question: How do I close the settlement that is accruing for a merchant?
  - id: listSettlements
    intent: List settlements
    question: Which settlements have been created?
  - id: getSettlement
    intent: Fetch a settlement
    question: What are the details of a specific settlement?
  - id: closesettlements
    intent: Close a specific accruing settlement
    question: How do I close an accruing settlement I already opened?
  - id: listSettlementFundingTransfers
    intent: List funding transfers in a settlement
    question: Which funding transfers were created when a settlement was approved?
  - id: removeSettlementTransfers
    intent: Remove transfers from a settlement
    question: Can I remove a transfer from a settlement before it is funded?
  - id: listSettlementTransfers
    intent: List debit and refund transfers in a settlement
    question: Which debit and refund transfers are in a settlement?
  phrasing_ops: 7
  slug: finix-settlements-api
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/split-transfers.md''}'
  name: Finix Split Transfers API
  phrasing_intents:
  - id: getSplitTransfer
    intent: Get a split transfer
    question: How do I look up a split transfer created from a split transaction?
  - id: getSplitTransferFees
    intent: Get fees on a split transfer
    question: What fees were charged on a split transfer?
  - id: listSplitTransfer
    intent: List split transfers for a transfer
    question: Which split transfers were created from a parent transfer?
  phrasing_ops: 3
  slug: finix-split-transfers-api
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/transfers.md''}'
  name: Finix Transfers API
  phrasing_intents:
  - id: createTransfer
    intent: Transfer funds to a payment instrument
    question: How do I send funds from a payment instrument to another?
  - id: listTransfers
    intent: List transfers
    question: Which transfers have been made to a particular merchant?
  - id: getTransfer
    intent: Get a transfer
    question: What are the details of one transfer?
  - id: updateTransfer
    intent: Update a transfer's tags
    question: Can I add or change tags on a transfer?
  - id: createTransferReversal
    intent: Reverse a transfer
    question: How do I refund a transfer?
  - id: listTransferReversals
    intent: List reversals on a transfer
    question: Which reversals have been posted against a transfer?
  phrasing_ops: 6
  slug: finix-transfers-api
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/verifications.md''}'
  name: Finix Verifications API
  phrasing_intents:
  - id: listMerchantVerifications
    intent: List a merchant's verification history
    question: What verification checks have been run on a merchant?
  - id: listPaymentInstrumentVerifications
    intent: List verifications on a payment instrument
    question: Which verifications were run on a card or bank account?
  - id: createVerification
    intent: Verify a merchant's identity
    question: How do I verify a seller's identity?
  - id: listVerifications
    intent: List all verifications across the account
    question: What verification checks have been run across my account?
  - id: getVerification
    intent: Get a verification
    question: What are the details of one verification?
  phrasing_ops: 5
  slug: finix-verifications-api
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/webhooks.md''}'
  name: Finix Webhooks API
  phrasing_intents:
  - id: createWebhook
    intent: Register a webhook endpoint
    question: How do I get Finix events pushed to my server?
  - id: listWebhooks
    intent: List webhooks
    question: Which webhook endpoints have I registered?
  - id: getWebhook
    intent: Fetch a webhook
    question: What URL and events does a particular webhook use?
  - id: updateWebhook
    intent: Update a webhook
    question: How do I change the URL of an existing webhook?
  phrasing_ops: 4
  slug: finix-webhooks-api
arazzos:
- description: Create a buyer Identity and card, place an Authorization, then capture it.
  name: Finix Authorize and Capture
  slug: finix-authorize-and-capture-workflow
- description: Create a merchant Identity, attach a bank account, provision the Merchant, and run verification.
  name: Finix Onboard Merchant
  slug: finix-onboard-merchant-workflow
- description: Look up a Transfer and issue a reversal (refund).
  name: Finix Refund Transfer
  slug: finix-refund-transfer-workflow
- description: Convert a finix.js token into a Payment Instrument and create a Transfer (sale).
  name: Finix Tokenize and Charge
  slug: finix-tokenize-and-charge-workflow
artifact_total: 79
asyncapis:
- description: Finix delivers real-time event notifications via webhooks (HTTP POST) when resources change. Subscribe with POST /webhooks. Each delivery carries an envelope { id, type, entity, occurred_at, system_ge
  name: Finix Webhook Events
  slug: finix-events-asyncapi
- description: ''
  name: Finix Webhooks
  slug: finix-webhooks
collections:
- collection_type: postman
  name: Finix Authorizations API
  slug: postman-finix-authorizations-api
- collection_type: postman
  name: Finix Authorizations Balance Transfers API
  slug: postman-finix-balance-transfers-api
- collection_type: postman
  name: Finix Authorizations Compliance Forms API
  slug: postman-finix-compliance-forms-api
- collection_type: postman
  name: Finix Authorizations Devices API
  slug: postman-finix-devices-api
- collection_type: postman
  name: Finix Authorizations Disputes API
  slug: postman-finix-disputes-api
- collection_type: postman
  name: Finix Authorizations Fee Profiles API
  slug: postman-finix-fee-profiles-api
- collection_type: postman
  name: Finix Authorizations Files API
  slug: postman-finix-files-api
- collection_type: postman
  name: Finix Authorizations Identities API
  slug: postman-finix-identities-api
- collection_type: postman
  name: Finix Authorizations Instrument Updates API
  slug: postman-finix-instrument-updates-api
- collection_type: postman
  name: Finix Authorizations Merchant Profiles API
  slug: postman-finix-merchant-profiles-api
- collection_type: postman
  name: Finix Authorizations Merchants API
  slug: postman-finix-merchants-api
- collection_type: postman
  name: Finix Authorizations Onboarding Forms API
  slug: postman-finix-onboarding-forms-api
- collection_type: postman
  name: Finix Authorizations Payment Instruments API
  slug: postman-finix-payment-instruments-api
- collection_type: postman
  name: Finix Authorizations Payout Profiles API
  slug: postman-finix-payout-profiles-api
- collection_type: postman
  name: Finix Authorizations Settlements API
  slug: postman-finix-settlements-api
- collection_type: postman
  name: Finix Authorizations Split Transfers API
  slug: postman-finix-split-transfers-api
- collection_type: postman
  name: Finix Authorizations Transfers API
  slug: postman-finix-transfers-api
- collection_type: postman
  name: Finix Authorizations Verifications API
  slug: postman-finix-verifications-api
- collection_type: postman
  name: Finix Authorizations Webhooks API
  slug: postman-finix-webhooks-api
- collection_type: open
  name: Finix Authorizations API
  slug: open-finix-authorizations-api
- collection_type: open
  name: Finix Authorizations Balance Transfers API
  slug: open-finix-balance-transfers-api
- collection_type: open
  name: Finix Authorizations Compliance Forms API
  slug: open-finix-compliance-forms-api
- collection_type: open
  name: Finix Authorizations Devices API
  slug: open-finix-devices-api
- collection_type: open
  name: Finix Authorizations Disputes API
  slug: open-finix-disputes-api
- collection_type: open
  name: Finix Authorizations Fee Profiles API
  slug: open-finix-fee-profiles-api
- collection_type: open
  name: Finix Authorizations Files API
  slug: open-finix-files-api
- collection_type: open
  name: Finix Authorizations Identities API
  slug: open-finix-identities-api
- collection_type: open
  name: Finix Authorizations Instrument Updates API
  slug: open-finix-instrument-updates-api
- collection_type: open
  name: Finix Authorizations Merchant Profiles API
  slug: open-finix-merchant-profiles-api
- collection_type: open
  name: Finix Authorizations Merchants API
  slug: open-finix-merchants-api
- collection_type: open
  name: Finix Authorizations Onboarding Forms API
  slug: open-finix-onboarding-forms-api
- collection_type: open
  name: Finix Authorizations Payment Instruments API
  slug: open-finix-payment-instruments-api
- collection_type: open
  name: Finix Authorizations Payout Profiles API
  slug: open-finix-payout-profiles-api
- collection_type: open
  name: Finix Authorizations Settlements API
  slug: open-finix-settlements-api
- collection_type: open
  name: Finix Authorizations Split Transfers API
  slug: open-finix-split-transfers-api
- collection_type: open
  name: Finix Authorizations Transfers API
  slug: open-finix-transfers-api
- collection_type: open
  name: Finix Authorizations Verifications API
  slug: open-finix-verifications-api
- collection_type: open
  name: Finix Authorizations Webhooks API
  slug: open-finix-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/finix/finops/finix-finops.yml
  title: ''
  type: FinOps
  url: finops/finix-finops.yml
- group: design
  href: https://artifacts.apis.io/finix/rules/finix-rules.yml
  title: ''
  type: Spectral
  url: rules/finix-rules.yml
- group: design
  href: https://artifacts.apis.io/finix/json-ld/finix-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/finix-context.jsonld
- group: design
  href: https://artifacts.apis.io/finix/vocabulary/finix-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/finix-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/finix/asyncapi/finix-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/finix-webhooks.yml
- group: other
  href: https://artifacts.apis.io/finix/a2a/finix-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/finix-a2a.yml
- group: other
  href: https://artifacts.apis.io/finix/hosts/finix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/finix-hosts.yml
- group: build
  href: https://artifacts.apis.io/finix/integrations/finix-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/finix-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/finix/vendors/finix-vendors.yml
  title: ''
  type: Vendors
  url: vendors/finix-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://finix.com/press
- group: commercial
  href: https://artifacts.apis.io/finix/plans/finix-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/finix-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/finix/capabilities/finix-capability-edges.yml
  title: Finix Business Capability Map
  type: CapabilityMap
  url: capabilities/finix-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/finix/overlays/finix-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/finix-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://finix.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.finix.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.finix.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.finix.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.finix.com/guides/getting-started
- group: operate
  title: ''
  type: Support
  url: https://docs.finix.com/guides/getting-started/support-at-finix
- group: company
  title: ''
  type: Blog
  url: https://finix.com/resources/blogs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/finix-payments
- group: commercial
  title: ''
  type: Pricing
  url: https://finix.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://finix.payments-dashboard.com/signup
- group: start
  title: ''
  type: Login
  url: https://finix.payments-dashboard.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://finix.com/terms-and-policies
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://finix.com/terms-and-policies/privacy-policy
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/finix/overview
- group: design
  title: ''
  type: Versioning
  url: https://docs.finix.com/additional-resources/developers/authentication-and-api-basics/versioning
- group: operate
  title: ''
  type: StatusPage
  url: https://status.finix.com/
- group: agent
  href: https://artifacts.apis.io/finix/llms/finix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finix-llms.txt
- group: auth
  href: https://artifacts.apis.io/finix/authentication/finix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/finix-authentication.yml
- group: design
  href: https://artifacts.apis.io/finix/conventions/finix-conventions.yml
  title: ''
  type: Conventions
  url: conventions/finix-conventions.yml
- group: design
  href: https://artifacts.apis.io/finix/conventions/finix-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/finix-conventions.yml
- group: operate
  href: https://artifacts.apis.io/finix/rate-limits/finix-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/finix-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/finix/packages/finix-packages.yml
  title: ''
  type: Packages
  url: packages/finix-packages.yml
- group: build
  href: https://artifacts.apis.io/finix/packages/finix-packages.yml
  title: ''
  type: SDKs
  url: packages/finix-packages.yml
- group: design
  href: https://artifacts.apis.io/finix/components/finix-components.yml
  title: ''
  type: Components
  url: components/finix-components.yml
- group: start
  href: https://artifacts.apis.io/finix/sandbox/finix-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/finix-sandbox.yml
- group: design
  href: https://artifacts.apis.io/finix/errors/finix-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/finix-problem-types.yml
- group: build
  href: https://artifacts.apis.io/finix/errors/finix-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/finix-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/finix/data-model/finix-data-model.yml
  title: ''
  type: DataModel
  url: data-model/finix-data-model.yml
- group: design
  href: https://artifacts.apis.io/finix/lifecycle/finix-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/finix-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/finix/changelog/finix-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/finix-changelog.yml
- group: design
  href: https://artifacts.apis.io/finix/conformance/finix-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finix-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.finix.com/
- group: auth
  href: https://artifacts.apis.io/finix/security/finix-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/finix-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/finix/security/finix-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/finix-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://trust.finix.com/
- group: auth
  href: https://artifacts.apis.io/finix/security/finix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finix-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/finix/agentic-access/finix-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/finix-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/finix/asyncapi/finix-events-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/finix-events-asyncapi.yml
- group: docs
  href: https://artifacts.apis.io/finix/asyncapi/finix-events-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/finix-events-asyncapi.yml
- group: agent
  title: Finix MCP Server
  type: MCPServer
  url: https://docs.finix.com/mcp
- group: agent
  href: https://artifacts.apis.io/finix/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/finix/arazzo/finix-onboard-merchant-workflow.yml
  title: Finix Onboard Merchant
  type: Arazzo
  url: arazzo/finix-onboard-merchant-workflow.yml
- group: design
  href: https://artifacts.apis.io/finix/arazzo/finix-authorize-and-capture-workflow.yml
  title: Finix Authorize and Capture
  type: Arazzo
  url: arazzo/finix-authorize-and-capture-workflow.yml
- group: design
  href: https://artifacts.apis.io/finix/arazzo/finix-tokenize-and-charge-workflow.yml
  title: Finix Tokenize and Charge
  type: Arazzo
  url: arazzo/finix-tokenize-and-charge-workflow.yml
- group: design
  href: https://artifacts.apis.io/finix/arazzo/finix-refund-transfer-workflow.yml
  title: Finix Refund Transfer
  type: Arazzo
  url: arazzo/finix-refund-transfer-workflow.yml
- group: docs
  title: ''
  type: APIReference
  url: https://finix.com/docs/api
- group: commercial
  href: https://artifacts.apis.io/finix/terms/finix-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/finix-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/finix/privacy/finix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/finix-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/finix/eligibility/finix-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/finix-eligibility.yml
coverage:
  checked: '2026-12-12'
  detail: OpenAPI spec URLs on API hosts return 403 Forbidden, indicating authentication is required.
  evidence:
  - status: 403
    url: https://api.finix.com/openapi.json
  - status: 403
    url: https://finix.sandbox-payments-api.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-07-17'
description: Finix is a full-stack payments technology provider that lets software platforms, marketplaces, and merchants accept and send payments online and in person. The Finix API is a HAL/HATEOAS REST API (HTTP Basic authentication per RFC 7617, date-based Finix-Version header, cursor pagination, idempotency_id) covering Identities, Merchants, Payment Instruments, Authorizations, Transfers, Settlements, Disputes, Fee Profiles, Verifications, Onboarding Forms, Devices, Balance Transfers, Split Transfers, and Webhooks, plus low-code Checkout, Payment Links, Subscriptions, and Payouts. It is Level 1 PCI DSS certified with finix.js browser tokenization, native iOS/Android SDKs, and official Python, Node.js, Java, and PHP client libraries. This profile was enriched from Finix's own public developer surface.
finops:
- has_sources: true
  method: derived
  name: Finix Finops
  primary_unit: ''
  service_category: ''
  slug: finix-finops
  template: true
image: https://images.ctfassets.net/kqru4vgwujx6/3dBfyfPS31FWqFPTwf4dRv/417cc8b5e94029726cffb9aa85230111/OG_Image.png?w=1200&q=90
jsonld:
- class_count: 103
  name: Finix Context
  property_count: 283
  slug: finix-context
layout: provider
mcp_servers:
- description: Finix's official remote MCP server (HTTP transport, no auth) exposes live Finix documentation and OpenAPI to MCP clients via tools search, list-apis, get-endpoints, get-endpoint-info, get-security-sch
  name: Finix MCP Server
  slug: finix-mcp-server
modified: '2026-07-19'
name: Finix
nav: Providers
network: true
overview: 'Finix publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Authorizations API, Balance Transfers API, Compliance Forms API, and 16 more. Tagged areas include Company, Fintech, Payments, Payment Processing, and Payment Facilitation.


  The Finix catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Finix''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 55 more developer resources.'
plans:
- name: Finix Plans Pricing
  plan_count: 0
  slug: finix-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 2
  name: Finix Rate Limits
  slug: finix-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Finix API Rules
  rule_count: 60
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 5
  slug: finix-rules
score:
  band: strong
  composite: 65.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.73
      facet: regulatory
      mean: 19.5
      score: 44.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.96
  coverage:
    artifact_dirs: 49
    catalog_earned: 61.8
    catalog_earned_first_party: 8.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 35.6
    contract_quality: 66.8
    developer_ergonomics: 72.7
    discoverability: 76.7
    operational_transparency: 69.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 65.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 44.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/finix/finix-2026-07-25T214523.png
security:
- kind: authentication
  name: Finix Authentication
  slug: finix-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Finix Domain Security
  slug: finix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Finix Vulnerability Disclosure
  slug: finix-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Finix Trust Center
  slug: finix-trust-center
  summary_line: SOC 2, PCI DSS
skill_count: 5
skills:
- name: authorize-and-capture-a-card-payment
  slug: finix-authorize-and-capture
  url: https://artifacts.apis.io/finix/skills/finix-authorize-and-capture.md
- name: onboard-a-merchant-with-finix
  slug: finix-onboard-merchant
  url: https://artifacts.apis.io/finix/skills/finix-onboard-merchant.md
- name: payments
  slug: finix-payments
  url: https://artifacts.apis.io/finix/skills/finix-payments.md
- name: refund-a-transfer
  slug: finix-refund-transfer
  url: https://artifacts.apis.io/finix/skills/finix-refund-transfer.md
- name: tokenize-and-charge-a-buyer
  slug: finix-tokenize-and-charge
  url: https://artifacts.apis.io/finix/skills/finix-tokenize-and-charge.md
slug: finix
tags:
- Company
- Fintech
- Payments
- Payment Processing
- Payment Facilitation
- Merchant Onboarding
- Payouts
- Marketplace
- Embedded Finance
- ACH
- Card Acceptance
- PCI DSS
website: https://finix.com/
---
