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
  band: agent-aware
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
    dry_run_mode: true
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 75
  human_in_the_loop: 0
  name: Allocations Agentic Access
  operation_count: 167
  slug: allocations-agentic-access
  summary_line: 167 operations · 75 acting
api_count: 1
apis:
- description: Allocations API provides access to fund administration operations.
  name: Allocations API
  slug: allocations-api
- baseURL: https://api.allocations.com
  baseurl_source: declared
  description: The Accreditations API from Allocations — 3 operation(s) for accreditations.
  name: Allocations Accreditations API
  phrasing_intents:
  - id: getAccreditationsByIdentityId
    intent: List accreditations for an identity
    question: Which accreditations are held by a given investor identity?
  - id: updateAccreditation
    intent: Update an accreditation
    question: Can I change the value or description of an existing accreditation?
  - id: getAccreditationById
    intent: Get an accreditation
    question: What are the details of one accreditation?
  - id: softDeleteAccreditation
    intent: Soft delete an accreditation
    question: Can I remove an accreditation without deleting it permanently?
  - id: createAccreditation
    intent: Create an accreditation
    question: How do I add a new accreditation for an investor?
  - id: getAccreditations
    intent: List accreditations
    question: What accreditations exist across all identities?
  phrasing_ops: 6
  slug: allocations-accreditations-api
- baseURL: https://api.allocations.com
  baseurl_source: declared
  description: The Announcements API from Allocations — 2 operation(s) for announcements.
  name: Allocations Announcements API
  phrasing_intents:
  - id: updateAnnouncement
    intent: Update an announcement
    question: How do I change the message of an existing announcement?
  - id: getAnnouncementById
    intent: Get an announcement
    question: How do I read a single announcement by its slug?
  - id: deleteAnnouncement
    intent: Delete an announcement
    question: How do I remove an announcement from the site?
  - id: createAnnouncement
    intent: Create an announcement
    question: How do I post a new announcement to the site?
  - id: getAnnouncements
    intent: List announcements
    question: Which announcements are currently enabled?
  phrasing_ops: 5
  slug: allocations-announcements-api
- baseURL: https://api.allocations.com
  baseurl_source: declared
  description: The Assets API from Allocations — 2 operation(s) for assets.
  name: Allocations Assets API
  phrasing_intents:
  - id: updateAsset
    intent: Update an asset's details
    question: How do I change the valuation or contact on an existing asset?
  - id: getAssetById
    intent: Get an asset by ID
    question: How do I look up one asset's details by its ID?
  - id: deleteAsset
    intent: Delete an asset
    question: How do I delete an asset I no longer hold?
  - id: createAsset
    intent: Create an asset
    question: How do I add a new asset to my portfolio?
  - id: getAssets
    intent: List assets
    question: Which assets are in my portfolio?
  phrasing_ops: 5
  slug: allocations-assets-api
- baseURL: https://api.allocations.com
  baseurl_source: declared
  description: Currency storage and movement
  name: Allocations Banking API
  phrasing_intents:
  - id: getAvailableProviders
    intent: List bank account providers for an asset type
    question: Which bank account providers can I connect for a given asset type?
  - id: getBankAccountsCount
    intent: Count my bank accounts
    question: How many bank accounts do I have?
  - id: getUpdatesRequiredBankAccounts
    intent: Count bank accounts needing updates
    question: Which of my bank accounts need an update?
  - id: updateBankAccountById
    intent: Update a bank account
    question: How do I mark a bank account as deleted?
  - id: getBankAccountById
    intent: Get a bank account
    question: How do I look up one bank account by id?
  - id: getBankAccounts
    intent: List my bank accounts
    question: Which bank accounts do I have connected?
  - id: createApplication
    intent: Start a bank account application
    question: How do I apply for a new bank account?
  - id: requestBankAccountSync
    intent: Request a bank account sync
    question: How do I force a bank account to sync?
  phrasing_ops: 8
  slug: allocations-banking-api
- baseURL: https://api.allocations.com
  baseurl_source: declared
  description: The Closes API from Allocations — 3 operation(s) for closes.
  name: Allocations Closes API
  phrasing_intents:
  - id: bulkUpdateCloses
    intent: Update several close requests at once
    question: Can I approve or reject many close requests in one call?
  - id: getCloseById
    intent: Get a close request
    question: What is the status of one close request?
  - id: getCloses
    intent: List close requests
    question: Which close requests have been submitted?
  phrasing_ops: 3
  slug: allocations-closes-api
- baseURL: https://api.allocations.com
  baseurl_source: declared
  description: SPVs and Funds
  name: Allocations Deals API
  phrasing_intents:
  - id: getDealsAnalytics
    intent: Get analytics across deals
    question: What are the aggregate numbers across all deals?
  - id: updateCloseById
    intent: Update a deal close request
    question: How do I change the closed date on a deal close request?
  - id: listSecondaryRequests
    intent: List secondary sale requests
    question: Which secondary sale requests exist for a deal?
  - id: getDealsSummary
    intent: Get a summary of deals
    question: What does the deals summary look like?
  - id: getAssetByIdForDeal
    intent: Get one asset on a deal
    question: How do I fetch a single asset on a deal?
  - id: getAssetsForDeal
    intent: List assets on a deal
    question: What assets are on a deal?
  - id: getDealCloses
    intent: List a deal's close requests
    question: Which close requests have been submitted for a deal?
  - id: createCloseRequest
    intent: Request to close a deal
    question: How do I request a close on a deal?
  phrasing_ops: 25
  slug: allocations-deals-api
- baseURL: https://api.allocations.com
  baseurl_source: declared
  description: The Distributions API from Allocations — 3 operation(s) for distributions.
  name: Allocations Distributions API
  phrasing_intents:
  - id: bulkUpdateDistributions
    intent: Update many distributions at once
    question: How do I change the status of several distributions in one request?
  - id: updateDistributionsById
    intent: Update a distribution
    question: Can I change the status of one distribution?
  - id: getDistributionsById
    intent: Get a distribution
    question: What status is a particular distribution in?
  - id: deleteDistributionsById
    intent: Delete a distribution
    question: How do I delete a distribution?
  - id: createDistributions
    intent: Create a distribution
    question: How do I create a distribution for a user on a deal?
  - id: getDistributions
    intent: List distributions
    question: Which distributions are waiting on a status change?
  phrasing_ops: 6
  slug: allocations-distributions-api
- baseURL: https://api.allocations.com
  baseurl_source: declared
  description: The DistributionsInvestments API from Allocations — 2 operation(s) for distributionsinvestments.
  name: Allocations Distributions Investments API
  phrasing_intents:
  - id: updateDistributionsInvestmentsById
    intent: Update a distribution investment
    question: Can I change the amount or status of a distribution investment?
  - id: getDistributionsInvestmentsById
    intent: Get a distribution investment
    question: How do I look up one distribution investment by id?
  - id: deleteDistributionsInvestmentsById
    intent: Delete a distribution investment
    question: How do I remove a distribution investment?
  - id: createDistributionsInvestments
    intent: Distribute an investment to a distribution
    question: How do I send an investment to a distribution?
  - id: getDistributionsInvestments
    intent: List distribution investments
    question: Which distribution investments exist?
  phrasing_ops: 5
  slug: allocations-distributionsinvestments-api
- baseURL: https://api.allocations.com
  baseurl_source: declared
  description: Document Generation and Storage
  name: Allocations Documents API
  phrasing_intents:
  - id: signMasterServiceAgreement
    intent: Sign a master service agreement
    question: How do I sign the master service agreement for a deal?
  - id: createMasterServiceAgreement
    intent: Create a master service agreement
    question: How do I generate a master service agreement for a deal?
  - id: createMOUDocument
    intent: Create a memorandum of understanding
    question: How do I generate a memorandum of understanding for my organization?
  - id: previewSubscriptionAgreement
    intent: Preview a subscription agreement
    question: How do I see what a subscription agreement will look like before creating it?
  - id: createTermsAndConditions
    intent: Create terms and conditions
    question: How do I generate terms and conditions for my organization?
  phrasing_ops: 5
  slug: allocations-documents-api
- baseURL: https://api.allocations.com
  baseurl_source: declared
  description: Legal Structures for SPVs and Funds
  name: Allocations Entities API
  phrasing_intents:
  - id: getEntityTaxesByEntityId
    intent: Get an entity's tax details
    question: What tax status and provider does a legal entity have?
  - id: updateEntity
    intent: Update a legal entity
    question: Can I change an entity's address or tax status?
  - id: getEntityById
    intent: Get a legal entity
    question: How do I look up a fund or SPV entity by ID?
  - id: createEntity
    intent: Create a legal entity
    question: How do I add a new fund or SPV entity?
  - id: getEntities
    intent: List legal entities
    question: Which funds and SPVs exist in the system?
  phrasing_ops: 5
  slug: allocations-entities-api
- baseURL: https://api.allocations.com
  baseurl_source: declared
  description: File Storage and Retrieval
  name: Allocations Files API
  phrasing_intents:
  - id: downloadFile
    intent: Download a file
    question: How do I download a single file by its ID?
  - id: downloadBulkFiles
    intent: Download several files at once
    question: Can I download many files in one request?
  phrasing_ops: 2
  slug: allocations-files-api
- baseURL: https://api.allocations.com
  baseurl_source: declared
  description: Representations of Individuals and Corporations
  name: Allocations Identities API
  phrasing_intents:
  - id: archiveIdentity
    intent: Archive an identity
    question: How do I archive an identity that is no longer used?
  - id: getInvalidIdentitiesCount
    intent: Count invalid identities
    question: How many identities have invalid KYC data?
  - id: getInvalidIdentities
    intent: List invalid identities
    question: Which identities have invalid KYC data?
  - id: getBulkIdentityKycStatus
    intent: Check KYC status for many identities
    question: Can I check the KYC status of a batch of identities at once?
  - id: createIdentityRelationship
    intent: Add a parent-child relationship between identities
    question: How do I record that one identity owns part of another?
  - id: deleteIdentityRelationship
    intent: Remove a parent-child relationship
    question: How do I remove a relationship between two identities?
  - id: downloadIdentityFileById
    intent: Download an identity file
    question: How do I download a file attached to an identity?
  - id: getIdentityFileById
    intent: Get an identity file
    question: What are the details of one file on an identity?
  phrasing_ops: 21
  slug: allocations-identities-api
- baseURL: https://api.allocations.com
  baseurl_source: declared
  description: Investment details
  name: Allocations Investments API
  phrasing_intents:
  - id: listSellOrderRequests
    intent: List sell order requests
    question: Which sell order requests have been submitted for my investments?
  - id: createSellOrderRequest
    intent: Request to sell an investment
    question: How do I request to sell an investment?
  - id: linkInvestmentToTransferInformation
    intent: Link an investment to transfer information
    question: How do I attach wire transfer details to an investment?
  - id: updateInvestmentById
    intent: Update an investment
    question: How do I change the management fee on an investment?
  - id: getInvestmentById
    intent: Get an investment
    question: What are the details of a specific investment?
  - id: getInvestments
    intent: List investments
    question: What investments do I have on file?
  - id: getInvestors
    intent: List investors
    question: Who are the investors in my investments?
  phrasing_ops: 7
  slug: allocations-investments-api
- baseURL: https://api.allocations.com
  baseurl_source: declared
  description: The Ledger API from Allocations — 11 operation(s) for ledger.
  name: Allocations Ledger API
  phrasing_intents:
  - id: getLedgerByEntityId
    intent: Get a ledger by entity id
    question: How do I open the ledger for an entity?
  - id: migrateLegacyLedger
    intent: Migrate a legacy ledger
    question: How do I convert an old ledger into the new ledger format?
  - id: getLedgerEntriesByAccountId
    intent: Get entries for a ledger account
    question: How do I see the transactions posted to one ledger account?
  - id: createLedgerAccountAssociation
    intent: Associate an object with a ledger account
    question: How do I link a customer or project to a ledger account?
  - id: getLedgerAccountAssociations
    intent: List objects linked to a ledger account
    question: Which customers or projects are linked to a ledger account?
  - id: deleteLedgerAccountByAccountId
    intent: Delete a ledger account
    question: How do I remove an account from a ledger?
  - id: createLedgerAccount
    intent: Create a ledger account
    question: How do I open a new bank or customer account in a ledger?
  - id: getAccountsByLedgerId
    intent: List accounts in a ledger
    question: What accounts exist in a ledger?
  phrasing_ops: 15
  slug: allocations-ledger-api
- baseURL: https://api.allocations.com
  baseurl_source: declared
  description: Call-to-actions and informational data
  name: Allocations Notifications API
  phrasing_intents:
  - id: getNotificationsCount
    intent: Count my notifications
    question: How many unread notifications do I have?
  - id: notifyLPsK1Available
    intent: Notify LPs a K1 is available
    question: How do I tell limited partners their K1 is ready?
  - id: notifyLPsK1AvailableBulk
    intent: Notify LPs a K1 is available (bulk)
    question: Can I notify all entities of a K1 in one year at once?
  - id: markAllNotificationsRead
    intent: Mark all notifications read
    question: How do I mark every notification as read?
  - id: setNotificationSettingByType
    intent: Turn a notification type on or off
    question: How do I turn off a specific notification type?
  - id: getNotificationSettings
    intent: Get my notification settings
    question: Which notifications am I currently receiving?
  - id: markNotificationAsRead
    intent: Mark one notification read
    question: How do I mark a single notification as read?
  - id: getNotifications
    intent: List my notifications
    question: What notifications have I received?
  phrasing_ops: 8
  slug: allocations-notifications-api
- baseURL: https://api.allocations.com
  baseurl_source: declared
  description: Client Information and Account Grouping
  name: Allocations Organizations API
  phrasing_intents:
  - id: getOrganizationsCount
    intent: Count organizations
    question: How many organizations are in the system?
  - id: updateOrganizationById
    intent: Update an organization
    question: How do I change an organization's name or status?
  - id: getOrganizationById
    intent: Get an organization
    question: How do I look up one organization by id?
  - id: createOrganization
    intent: Create an organization
    question: How do I create a new organization?
  - id: getOrganizations
    intent: List organizations
    question: Which organizations are in the system?
  phrasing_ops: 5
  slug: allocations-organizations-api
- baseURL: https://api.allocations.com
  baseurl_source: declared
  description: The Providers API from Allocations — 3 operation(s) for providers.
  name: Allocations Providers API
  phrasing_intents:
  - id: checkProviderStatus
    intent: Check a provider's status
    question: Is my provider connected and ready to use?
  - id: renewProviderToken
    intent: Renew a provider's token
    question: How do I refresh a provider's access token?
  - id: ingestProviderToken
    intent: Ingest a provider token from an authorization code
    question: How do I exchange an authorization code for a provider token?
  phrasing_ops: 3
  slug: allocations-providers-api
- baseURL: https://api.allocations.com
  baseurl_source: declared
  conformant_ops: 1
  description: Standard Data References to be used with other objects
  name: Allocations Static References API
  phrasing_intents:
  - id: getCountriesReference
    intent: Get the ISO 3166 countries list
    question: What is the full list of countries in ISO 3166 format?
  - id: getRegionsReference
    intent: Get the regions of a country
    question: What states or provinces does a country have in ISO 3166?
  phrasing_ops: 2
  slug: allocations-static-references-api
- baseURL: https://api.allocations.com
  baseurl_source: declared
  description: Engage the Allocations support team
  name: Allocations Support Tickets API
  phrasing_intents:
  - id: createTicket
    intent: Open a support ticket
    question: How do I report a problem with an allocation?
  - id: getTickets
    intent: List my support tickets
    question: Which support tickets have I opened?
  phrasing_ops: 2
  slug: allocations-support-tickets-api
- baseURL: https://api.allocations.com
  baseurl_source: declared
  description: Deal and Entity related taxes
  name: Allocations Taxes API
  phrasing_intents:
  - id: getIncompleteTaxesCountByYear
    intent: Count incomplete entity taxes for a year
    question: How many entity tax entries are still incomplete for a given year?
  - id: createEntityLedgerEntry
    intent: Record a ledger entry for an entity
    question: How do I record a tax payment or adjustment against an entity?
  - id: getInvestmentTaxes
    intent: Get investment taxes for a year
    question: What investment taxes are owed for a given year?
  phrasing_ops: 3
  slug: allocations-taxes-api
- baseURL: https://api.allocations.com
  baseurl_source: declared
  description: The Transfer Requests API from Allocations — 5 operation(s) for transfer requests.
  name: Allocations Transfer Requests API
  phrasing_intents:
  - id: bulkUpdateTransferRequests
    intent: Update many transfer requests at once
    question: Can I change the status of several transfer requests in one call?
  - id: getTransferRequestCount
    intent: Count transfer requests
    question: How many transfer requests are outstanding?
  - id: updateTransferRequestById
    intent: Update a transfer request
    question: Can I change the recipient or amount of a transfer request?
  - id: getTransferRequestById
    intent: Get a transfer request
    question: What status is a specific transfer request in?
  - id: deleteTransferRequestById
    intent: Delete a transfer request
    question: Can I delete a transfer request I no longer need?
  - id: getTransferRequests
    intent: List transfer requests
    question: Which transfer requests have I made?
  - id: createTransferRequest
    intent: Request a transfer
    question: How do I ask for a payment to be sent to a recipient?
  - id: getTransferRequestsByDealId
    intent: List transfer requests for a deal
    question: What transfer requests are attached to a particular deal?
  phrasing_ops: 8
  slug: allocations-transfer-requests-api
- baseURL: https://api.allocations.com
  baseurl_source: declared
  description: The TransferInformation API from Allocations — 3 operation(s) for transferinformation.
  name: Allocations Transfer Information API
  phrasing_intents:
  - id: getTransferInformationByIdentityId
    intent: Get a beneficiary's transfer details
    question: How do I look up the bank account details a beneficiary gave for transfers?
  - id: updateTransferInformation
    intent: Update a beneficiary's transfer information
    question: Can I change the routing number on a beneficiary's bank account?
  - id: getTransferInformationById
    intent: Get one transfer information record
    question: Can I fetch a single transfer information record by its ID?
  - id: deleteTransferInformation
    intent: Delete a beneficiary's transfer information
    question: How do I remove a beneficiary's bank account details?
  - id: createTransferInformation
    intent: Add beneficiary transfer information
    question: How do I add a beneficiary's bank account for transfers?
  - id: getTransferInformation
    intent: List beneficiary transfer information
    question: Which beneficiaries have transfer information set up?
  phrasing_ops: 6
  slug: allocations-transferinformation-api
- baseURL: https://api.allocations.com
  baseurl_source: declared
  description: The XeroAuthController API from Allocations — 5 operation(s) for xeroauthcontroller.
  name: Allocations Xero Auth Controller API
  phrasing_intents:
  - id: authorizeXero
    intent: Start the Xero connection
    question: How do I connect my Xero account?
  - id: xeroCallback
    intent: Complete the Xero connection with the callback
    question: What do I do with the Xero authorization code?
  - id: disconnectXero
    intent: Disconnect the Xero connection
    question: How do I unlink my Xero account?
  - id: refreshXeroToken
    intent: Refresh the Xero access token
    question: How do I get a fresh Xero access token?
  - id: getXeroStatus
    intent: Check the Xero connection status
    question: Is my Xero connection still active?
  phrasing_ops: 5
  slug: allocations-xeroauthcontroller-api
- baseURL: https://api.allocations.com
  baseurl_source: declared
  description: The XeroInvoicesController API from Allocations — 7 operation(s) for xeroinvoicescontroller.
  name: Allocations Xero Invoices Controller API
  phrasing_intents:
  - id: getXeroInvoicesCount
    intent: Count Xero invoices
    question: How many Xero invoices are in my allocation?
  - id: debugXeroInvoiceSample
    intent: Preview sample Xero invoices
    question: Can I see a sample of Xero invoices before syncing?
  - id: getXeroInvoiceErrors
    intent: Get Xero invoice sync errors
    question: Which invoices failed to sync from Xero?
  - id: fetchXeroInvoiceById
    intent: Fetch a Xero invoice by id
    question: How do I fetch one Xero invoice by its id?
  - id: syncXeroInvoices
    intent: Sync Xero invoices
    question: How do I sync my Xero invoices into allocations?
  - id: getXeroInvoiceById
    intent: Get a Xero invoice by id
    question: Can I fetch a single Xero invoice by id?
  - id: getXeroInvoices
    intent: List Xero invoices
    question: Which Xero invoices are in my allocation?
  phrasing_ops: 7
  slug: allocations-xeroinvoicescontroller-api
artifact_total: 37
common:
- group: other
  href: https://artifacts.apis.io/allocations/capabilities/allocations-capability-edges.yml
  title: Allocations Business Capability Map
  type: CapabilityMap
  url: capabilities/allocations-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/allocations/agentic-access/allocations-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/allocations-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/allocations/plans/allocations-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/allocations-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/allocations/rules/allocations-rules.yml
  title: ''
  type: Spectral
  url: rules/allocations-rules.yml
- group: design
  href: https://artifacts.apis.io/allocations/json-ld/allocations-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/allocations-context.jsonld
- group: design
  href: https://artifacts.apis.io/allocations/vocabulary/allocations-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/allocations-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/allocations/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/allocations/data-model/allocations-data-model.yml
  title: ''
  type: DataModel
  url: data-model/allocations-data-model.yml
- group: design
  href: https://artifacts.apis.io/allocations/errors/allocations-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/allocations-problem-types.yml
- group: design
  href: https://artifacts.apis.io/allocations/conformance/allocations-conformance.yml
  title: ''
  type: Conformance
  url: conformance/allocations-conformance.yml
- group: agent
  href: https://artifacts.apis.io/allocations/llms/allocations-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/allocations-llms.txt
- group: agent
  href: https://artifacts.apis.io/allocations/well-known/allocations-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/allocations-well-known.yml
- group: other
  href: https://artifacts.apis.io/allocations/hosts/allocations-hosts.yml
  title: ''
  type: Hosts
  url: hosts/allocations-hosts.yml
- group: other
  href: https://artifacts.apis.io/allocations/vendors/allocations-vendors.yml
  title: ''
  type: Vendors
  url: vendors/allocations-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.allocations.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.allocations.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.allocations.com/insights/registered-agent-duties-for-a-deal-spv
- group: company
  title: ''
  type: Newsroom
  url: https://www.allocations.com/press
- group: other
  title: ''
  type: Leadership
  url: https://www.allocations.com/team
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.allocations.com/investor-onboarding/how-to-signup
- group: auth
  href: https://artifacts.apis.io/allocations/authentication/allocations-authentication.yml
  title: ''
  type: Authentication
  url: authentication/allocations-authentication.yml
- group: auth
  href: https://artifacts.apis.io/allocations/security/allocations-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allocations-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.allocations.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.allocations.com
- group: company
  title: ''
  type: Blog
  url: https://www.allocations.com/insights
- group: commercial
  title: ''
  type: Pricing
  url: https://www.allocations.com/fees
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.allocations.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.allocations.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/allocations/terms/allocations-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/allocations-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/allocations/privacy/allocations-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/allocations-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/allocations/eligibility/allocations-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/allocations-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/allocations/ai-preferences/allocations-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/allocations-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/allocations/data-license/allocations-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/allocations-data-license.yml
created: '2026-09-24'
description: Allocations provides a cloud‑based fund administration platform that enables general partners, syndicates and emerging managers to launch and manage SPVs and private funds. The service automates legal formation, banking, compliance, investor onboarding and reporting, offering pricing plans from $9,950 for single‑SPV setups to enterprise solutions. Backed by venture capital, Allocations serves over 30,000 clients and has transacted more than $5 billion in assets across 1,800+ private funds.
finops:
- has_sources: true
  method: derived
  name: Allocations Finops
  primary_unit: ''
  service_category: ''
  slug: allocations-finops
  template: true
image: https://framerusercontent.com/assets/Ck8iMxhd72aQ8s11wWAttjthVs.png
jsonld:
- class_count: 120
  name: Allocations Context
  property_count: 482
  slug: allocations-context
layout: provider
modified: '2026-09-24'
name: Allocations
nav: Providers
network: true
overview: 'Allocations publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Accreditations API, Announcements API, Assets API, and 22 more. Tagged areas include Fintech, Fund Administration, Private Markets, Software-as-a-Service, and Investment Platform.


  The Allocations catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Allocations'' developer surface includes signup flow, getting-started guide, authentication, documentation, engineering blog, pricing, and 27 more developer resources.'
plans:
- name: Allocations Plans Pricing
  plan_count: 6
  slug: allocations-plans-pricing
- name: Allocations Price Estimates
  plan_count: 0
  slug: allocations-price-estimates
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Allocations API Rules
  rule_count: 15
  severity_counts:
    error: 9
    hint: 0
    info: 2
    warn: 4
  slug: allocations-rules
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.5
  coverage:
    artifact_dirs: 35
    catalog_earned: 65.8
    catalog_earned_first_party: 12.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 63.7
    developer_ergonomics: 36.6
    discoverability: 76.8
    operational_transparency: 19.0
  previous_composite: 53.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 24
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/allocations/allocations-2026-11-03T120648.png
security:
- kind: authentication
  name: Allocations Authentication
  slug: allocations-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Allocations Domain Security
  slug: allocations-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: allocations-bank-account-setup
  slug: allocations-bank-account-setup
  url: https://artifacts.apis.io/allocations/skills/allocations-bank-account-setup.md
- name: allocations-create-and-list-ledger-entries
  slug: allocations-create-and-list-ledger-entries
  url: https://artifacts.apis.io/allocations/skills/allocations-create-and-list-ledger-entries.md
- name: allocations-manage-entity
  slug: allocations-manage-entity
  url: https://artifacts.apis.io/allocations/skills/allocations-manage-entity.md
- name: allocations-notifications-read
  slug: allocations-notifications-read
  url: https://artifacts.apis.io/allocations/skills/allocations-notifications-read.md
slug: allocations
tags:
- Fintech
- Fund Administration
- Private Markets
- Software-as-a-Service
- Investment Platform
website: https://www.allocations.com
---
