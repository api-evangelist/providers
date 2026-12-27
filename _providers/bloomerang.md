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
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 28.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 53
  human_in_the_loop: 0
  name: Bloomerang Agentic Access
  operation_count: 114
  slug: bloomerang-agentic-access
  summary_line: 114 operations · 53 acting
api_count: 1
apis:
- baseURL: https://api.bloomerang.co/v2
  baseurl_source: declared
  description: Individuals, households, and organizations tracked as donors and contacts.
  name: Bloomerang Constituents API
  phrasing_intents:
  - id: getConstituents
    intent: List constituents
    question: How do I get a list of donors and organizations in Bloomerang?
  - id: postConstituent
    intent: Create a constituent
    question: How do I add a new donor or organization to Bloomerang?
  - id: getConstituentDuplicates
    intent: Find duplicate constituents
    question: How do I find possible duplicate donors before adding a new one?
  - id: postConstituentDuplicates
    intent: Find duplicate constituents by POST
    question: Is there a POST version of the duplicate search that takes name and contact fields in the body?
  - id: postConstituentMerge
    intent: Create or merge a constituent
    question: How do I add a new donor and merge it with an existing one if a duplicate is found?
  - id: getConstituentsSearch
    intent: Search constituents and households
    question: How do I search donors and organizations by name?
  - id: getConstituentById
    intent: Get a constituent
    question: How do I look up one constituent by ID?
  - id: putConstituentById
    intent: Update a constituent
    question: How do I change an existing constituent's address or phone?
  phrasing_ops: 12
  slug: bloomerang-constituents-api
- baseURL: https://api.bloomerang.co/v2
  baseurl_source: declared
  description: Account-specific custom field definitions by object type.
  name: Bloomerang Custom Fields API
  phrasing_intents:
  - id: getCustomFieldCategoriesByType
    intent: List custom field categories for an object type
    question: Which custom field categories exist for constituent records?
  - id: getCustomFieldsByType
    intent: List custom fields for an object type
    question: Which custom fields are defined for contacts?
  - id: getCustomValuesByType
    intent: List pick custom field values for an object type
    question: What are the pick-list values defined for a donor field, like marital status?
  - id: getCustomValuesByTypeByFieldId
    intent: List pick-list values for one custom field
    question: What values are available for a specific custom field?
  phrasing_ops: 4
  slug: bloomerang-custom-fields-api
- baseURL: https://api.bloomerang.co/v2
  baseurl_source: declared
  description: Family-unit grouping of individual constituents.
  name: Bloomerang Households API
  phrasing_intents:
  - id: getConstituentsSearch
    intent: Search constituents and households
    question: Can I search the contact database for individuals, organizations or households?
  - id: getHouseholds
    intent: List households
    question: What households exist in the CRM?
  - id: postHousehold
    intent: Create a household
    question: How do I create a new household?
  - id: getHouseholdById
    intent: Get a household
    question: How do I look up a household by ID?
  - id: deleteHouseholdById
    intent: Delete a household
    question: Does deleting a household also remove its members?
  - id: putHouseholdById
    intent: Update a household
    question: Can I change a household's address or phone?
  - id: putHouseholdByIdUpdateCommunicationSettings
    intent: Update a household's communication settings
    question: How do I stop emails going to a whole household?
  phrasing_ops: 7
  slug: bloomerang-households-api
- baseURL: https://api.bloomerang.co/v2
  baseurl_source: declared
  description: Logged touches between the organization and a constituent.
  name: Bloomerang Interactions API
  phrasing_intents:
  - id: getInteractions
    intent: List interactions
    question: How do I see all interactions recorded in Bloomerang?
  - id: postInteraction
    intent: Record an interaction
    question: How do I log a phone call or email with a donor?
  - id: getInteractionById
    intent: Get an interaction
    question: How do I look up one interaction by ID?
  - id: putInteractionById
    intent: Update an interaction
    question: How do I correct a mistake on an interaction?
  - id: deleteInteractionById
    intent: Delete an interaction
    question: How do I remove an interaction I recorded by mistake?
  phrasing_ops: 5
  slug: bloomerang-interactions-api
- baseURL: https://api.bloomerang.co/v2
  baseurl_source: declared
  description: Freeform notes attached to a constituent record.
  name: Bloomerang Notes API
  phrasing_intents:
  - id: getNotes
    intent: List notes
    question: What notes have been recorded on a constituent?
  - id: postNote
    intent: Create a note
    question: How do I add a note to a constituent's record?
  - id: getNoteById
    intent: Get a note
    question: What does a specific note say?
  - id: putNoteById
    intent: Update a note
    question: How do I edit an existing note?
  - id: deleteNoteById
    intent: Delete a note
    question: How do I remove a note from a constituent's record?
  phrasing_ops: 5
  slug: bloomerang-notes-api
- baseURL: https://api.bloomerang.co/v2
  baseurl_source: declared
  description: Relationships between two constituents.
  name: Bloomerang Relationships API
  phrasing_intents:
  - id: postRelationship
    intent: Create a relationship between two constituents
    question: How do I link two people who aren't a household as a relationship?
  - id: getRelationshipById
    intent: Get a relationship
    question: What roles are set on a relationship?
  - id: putRelationshipById
    intent: Update a relationship
    question: How do I change the roles on an existing relationship?
  - id: deleteRelationshipById
    intent: Delete a relationship
    question: How do I unlink two constituents?
  phrasing_ops: 4
  slug: bloomerang-relationships-api
- baseURL: https://api.bloomerang.co/v2
  baseurl_source: declared
  description: Donations, pledges, pledge payments, and recurring donation designations.
  name: Bloomerang Transactions API
  phrasing_intents:
  - id: getTransactions
    intent: List donation transactions
    question: How do I pull all donations made to a particular designation?
  - id: postTransaction
    intent: Record a donation transaction
    question: How do I record a new donation in the CRM?
  - id: getTransactionById
    intent: Get a donation transaction
    question: What are the details of one specific donation?
  - id: putTransactionById
    intent: Update a donation transaction
    question: Can I correct a donation that was recorded with the wrong amount?
  - id: deleteTransactionById
    intent: Delete a donation transaction
    question: Can I delete a donation transaction?
  - id: getTransactionsDesignations
    intent: List donation designations
    question: What are the available donation designations?
  - id: getTransactionsDesignationById
    intent: Get a donation designation
    question: What does one donation designation include?
  phrasing_ops: 7
  slug: bloomerang-transactions-api
- baseURL: https://api.bloomerang.co/v2
  baseurl_source: declared
  description: The Addresses API from Bloomerang — 3 operation(s) for addresses.
  name: Bloomerang Addresses API
  phrasing_intents:
  - id: getAddresses
    intent: List addresses
    question: How do I list addresses for one constituent?
  - id: postAddress
    intent: Create an address
    question: How do I add a new address for a constituent?
  - id: getAddressById
    intent: Get an address
    question: How do I look up one address by ID?
  - id: putAddressById
    intent: Update an address
    question: How do I change the street or city on an existing address?
  - id: deleteAddressById
    intent: Delete an address
    question: How do I remove an address?
  phrasing_ops: 5
  slug: bloomerang-addresses-api
- baseURL: https://api.bloomerang.co/v2
  baseurl_source: declared
  description: The Appeals API from Bloomerang — 3 operation(s) for appeals.
  name: Bloomerang Appeals API
  phrasing_intents:
  - id: getAppeals
    intent: List appeals
    question: Which appeals are currently active?
  - id: postAppeal
    intent: Create an appeal
    question: How do I add a new appeal to the CRM?
  - id: getAppealById
    intent: Get an appeal
    question: What are the details of one appeal?
  - id: putAppealById
    intent: Update an appeal
    question: How do I deactivate an appeal?
  phrasing_ops: 4
  slug: bloomerang-appeals-api
- baseURL: https://api.bloomerang.co/v2
  baseurl_source: declared
  description: The Campaigns API from Bloomerang — 4 operation(s) for campaigns.
  name: Bloomerang Campaigns API
  phrasing_intents:
  - id: getCampaigns
    intent: List fundraising campaigns
    question: Which campaigns are currently active?
  - id: postCampaign
    intent: Create a fundraising campaign
    question: How do I create a new campaign?
  - id: getCampaignById
    intent: Get a campaign
    question: What are the details of one campaign?
  - id: putCampaignById
    intent: Update a campaign
    question: How do I rename an existing campaign?
  - id: getCampaignsRefreshsummaries
    intent: Refresh campaign goal totals
    question: How do I recalculate campaign totals?
  phrasing_ops: 5
  slug: bloomerang-campaigns-api
- baseURL: https://api.bloomerang.co/v2
  baseurl_source: declared
  description: The Email Addresses API from Bloomerang — 3 operation(s) for email addresses.
  name: Bloomerang Email Addresses API
  phrasing_intents:
  - id: postEmail
    intent: Add an email address to a constituent
    question: How do I add a new email address for a constituent?
  - id: getEmailById
    intent: Get an email address
    question: What email address does a given email ID point to?
  - id: putEmailById
    intent: Update an email address
    question: How do I change an existing email address?
  - id: deleteEmailById
    intent: Delete an email address
    question: How do I remove an email address?
  - id: getEmails
    intent: List email addresses
    question: Which email addresses have been modified recently?
  phrasing_ops: 5
  slug: bloomerang-email-addresses-api
- baseURL: https://api.bloomerang.co/v2
  baseurl_source: declared
  description: The Email Interests API from Bloomerang — 2 operation(s) for email interests.
  name: Bloomerang Email Interests API
  phrasing_intents:
  - id: getEmailInterests
    intent: List email interests
    question: What email interests do we have set up for newsletters?
  - id: getEmailInterestById
    intent: Get an email interest
    question: How do I look up one email interest by ID?
  phrasing_ops: 2
  slug: bloomerang-email-interests-api
- baseURL: https://api.bloomerang.co/v2
  baseurl_source: declared
  description: The Funds API from Bloomerang — 3 operation(s) for funds.
  name: Bloomerang Funds API
  phrasing_intents:
  - id: getFunds
    intent: List funds
    question: Which funds are set up in our donor management system?
  - id: postFund
    intent: Create a fund
    question: How do I add a new fund for a campaign?
  - id: getFundById
    intent: Get a fund
    question: What are the details of a specific fund?
  - id: putFundById
    intent: Update a fund
    question: How do I change the name or settings of an existing fund?
  phrasing_ops: 4
  slug: bloomerang-funds-api
- baseURL: https://api.bloomerang.co/v2
  baseurl_source: declared
  description: The Groups API from Bloomerang — 1 operation(s) for groups.
  name: Bloomerang Groups API
  phrasing_intents:
  - id: getGroups
    intent: List groups
    question: Which groups exist in our CRM?
  phrasing_ops: 1
  slug: bloomerang-groups-api
- baseURL: https://api.bloomerang.co/v2
  baseurl_source: declared
  description: The Phones API from Bloomerang — 3 operation(s) for phones.
  name: Bloomerang Phones API
  phrasing_intents:
  - id: getPhones
    intent: List constituent phone numbers
    question: How do I get the phone numbers on file for a constituent?
  - id: postPhone
    intent: Add a phone number for a constituent
    question: How do I add a phone number to a constituent's record?
  - id: getPhoneById
    intent: Get one phone number
    question: What number and type is stored for a specific phone record?
  - id: putPhoneById
    intent: Update a phone number
    question: How do I change the number on an existing phone record?
  - id: deletePhoneById
    intent: Delete a phone number
    question: How do I remove a phone number from a constituent's record?
  phrasing_ops: 5
  slug: bloomerang-phones-api
- baseURL: https://api.bloomerang.co/v2
  baseurl_source: declared
  description: The Pledges API from Bloomerang — 5 operation(s) for pledges.
  name: Bloomerang Pledges API
  phrasing_intents:
  - id: getPledgeByIdInstallments
    intent: List a pledge's installments
    question: What installments are scheduled for a pledge?
  - id: getPledgeGenerateInstallments
    intent: Preview a pledge's installments
    question: How would a pledge of a given amount and frequency break into installments?
  - id: getPledgeByIdPayments
    intent: List a pledge's successful payments
    question: Which payments have cleared against a pledge?
  - id: getPledgeByIdPaymentFailures
    intent: List payment failures for a pledge
    question: Why did a pledge fail to pay in a given period?
  - id: postPledgeByIdWriteOff
    intent: Write off a pledge
    question: How do I write off a pledge that will never be paid?
  phrasing_ops: 5
  slug: bloomerang-pledges-api
- baseURL: https://api.bloomerang.co/v2
  baseurl_source: declared
  description: The Processors API from Bloomerang — 2 operation(s) for processors.
  name: Bloomerang Processors API
  phrasing_intents:
  - id: getProcessors
    intent: List payment processors
    question: Which payment processors are set up in my account?
  - id: getProcessorById
    intent: Get a payment processor
    question: What details are stored for one payment processor?
  phrasing_ops: 2
  slug: bloomerang-processors-api
- baseURL: https://api.bloomerang.co/v2
  baseurl_source: declared
  description: The Refunds API from Bloomerang — 3 operation(s) for refunds.
  name: Bloomerang Refunds API
  phrasing_intents:
  - id: getRefunds
    intent: List refunds
    question: Which refunds have been processed in Bloomerang?
  - id: postRefund
    intent: Refund a transaction
    question: How do I issue a refund for a donation transaction?
  - id: getRefundById
    intent: Get a refund
    question: What are the details of a specific refund?
  - id: putRefundById
    intent: Update a refund
    question: Can I change the date or note on an existing refund?
  - id: deleteRefundById
    intent: Delete a refund
    question: Can I remove a refund record from Bloomerang?
  phrasing_ops: 5
  slug: bloomerang-refunds-api
- baseURL: https://api.bloomerang.co/v2
  baseurl_source: declared
  description: The Relationship Roles API from Bloomerang — 2 operation(s) for relationship roles.
  name: Bloomerang Relationship Roles API
  phrasing_intents:
  - id: getRelationshiproles
    intent: List relationship roles
    question: What relationship roles exist in our CRM?
  - id: getRelationshiproleById
    intent: Get a relationship role
    question: How do I look up one relationship role by ID?
  phrasing_ops: 2
  slug: bloomerang-relationship-roles-api
- baseURL: https://api.bloomerang.co/v2
  baseurl_source: declared
  description: The Soft Credits API from Bloomerang — 3 operation(s) for soft credits.
  name: Bloomerang Soft Credits API
  phrasing_intents:
  - id: getSoftcredits
    intent: List soft credits
    question: How do I see soft credits given to a particular constituent?
  - id: postSoftcredit
    intent: Give a soft credit to a constituent
    question: How do I give a donor a soft credit for a gift?
  - id: getSoftcreditById
    intent: Get a soft credit
    question: How do I look up one soft credit by its ID?
  - id: putSoftcreditById
    intent: Update a soft credit
    question: How do I change the amount of a soft credit?
  - id: deleteSoftcreditById
    intent: Delete a soft credit
    question: How do I remove a soft credit?
  phrasing_ops: 5
  slug: bloomerang-soft-credits-api
- baseURL: https://api.bloomerang.co/v2
  baseurl_source: declared
  description: The Tasks API from Bloomerang — 4 operation(s) for tasks.
  name: Bloomerang Tasks API
  phrasing_intents:
  - id: getTasks
    intent: List tasks
    question: What tasks are assigned to a particular user?
  - id: postTask
    intent: Create a task
    question: How do I create a follow-up task for a constituent?
  - id: getTaskById
    intent: Get a task
    question: What are the details of one task?
  - id: putTaskById
    intent: Mark a task as complete
    question: How do I mark one of my tasks as done?
  - id: deleteTaskById
    intent: Delete a task
    question: How do I delete a task?
  - id: putTaskByIdComplete
    intent: Complete a task
    question: How do I mark a task as done?
  phrasing_ops: 6
  slug: bloomerang-tasks-api
- baseURL: https://api.bloomerang.co/v2
  baseurl_source: declared
  description: The Tributes API from Bloomerang — 4 operation(s) for tributes.
  name: Bloomerang Tributes API
  phrasing_intents:
  - id: getTributes
    intent: List tributes
    question: Which tributes are set up in Bloomerang?
  - id: postTribute
    intent: Create a tribute
    question: How do I set up a tribute for a donor?
  - id: getTributeById
    intent: Get a tribute
    question: What are the details of one tribute?
  - id: putTributeById
    intent: Edit a tribute
    question: Can I edit an existing tribute?
  - id: getTributesSearch
    intent: Search active tributes
    question: Which active tributes mention a word?
  phrasing_ops: 5
  slug: bloomerang-tributes-api
- baseURL: https://api.bloomerang.co/v2
  baseurl_source: declared
  description: The Users API from Bloomerang — 5 operation(s) for users.
  name: Bloomerang Users API
  phrasing_intents:
  - id: postKeys
    intent: Get API keys for a user
    question: How do I get the API keys for a user?
  - id: getDatabase
    intent: Get organization database information
    question: What organization information does the database endpoint return?
  - id: getUserCurrent
    intent: Get the user behind my API key
    question: Which user does my private API key belong to?
  - id: getUsers
    intent: List users in the organization
    question: Who are the users in my organization?
  - id: getUsersSearch
    intent: Search users by text
    question: Can I search users by name, email or username?
  phrasing_ops: 5
  slug: bloomerang-users-api
- baseURL: https://api.bloomerang.co/v2
  baseurl_source: declared
  description: The Wallet Items API from Bloomerang — 3 operation(s) for wallet items.
  name: Bloomerang Wallet Items API
  phrasing_intents:
  - id: getWalletitems
    intent: List wallet items
    question: Which credit cards and bank accounts are saved in a constituent's wallet?
  - id: postWalletitem
    intent: Save a credit card or bank account
    question: How do I save a credit card token to a constituent's wallet?
  - id: getWalletitemById
    intent: Get a wallet item
    question: What card or bank account does a given wallet item ID refer to?
  - id: deleteWalletitemById
    intent: Delete a wallet item
    question: How do I remove a saved card from a constituent's wallet?
  phrasing_ops: 4
  slug: bloomerang-wallet-items-api
artifact_total: 48
collections:
- collection_type: open
  name: Bloomerang REST API v2 Constituents API
  slug: open-bloomerang-constituents-api
- collection_type: open
  name: Bloomerang REST API v2 Constituents Custom Fields API
  slug: open-bloomerang-custom-fields-api
- collection_type: open
  name: Bloomerang REST API v2 Constituents Households API
  slug: open-bloomerang-households-api
- collection_type: open
  name: Bloomerang REST API v2 Constituents Interactions API
  slug: open-bloomerang-interactions-api
- collection_type: open
  name: Bloomerang REST API v2 Constituents Notes API
  slug: open-bloomerang-notes-api
- collection_type: open
  name: Bloomerang REST API v2 Constituents Reference Data API
  slug: open-bloomerang-reference-data-api
- collection_type: open
  name: Bloomerang REST API v2 Constituents Relationships API
  slug: open-bloomerang-relationships-api
- collection_type: open
  name: Bloomerang REST API v2 Constituents Transactions API
  slug: open-bloomerang-transactions-api
- collection_type: open
  name: Bloomerang REST API v2 Constituents Webhooks API
  slug: open-bloomerang-webhooks-api
- collection_type: open
  name: Bloomerang REST API v2
  slug: open-bloomerang
common:
- group: design
  href: https://artifacts.apis.io/bloomerang/rules/bloomerang-rules.yml
  title: ''
  type: Spectral
  url: rules/bloomerang-rules.yml
- group: design
  href: https://artifacts.apis.io/bloomerang/vocabulary/bloomerang-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bloomerang-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bloomerang/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.bloomerang.com/
- group: design
  href: https://artifacts.apis.io/bloomerang/errors/bloomerang-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bloomerang-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bloomerang/conformance/bloomerang-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bloomerang-conformance.yml
- group: other
  href: https://artifacts.apis.io/bloomerang/overlays/bloomerang-addresses-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bloomerang-addresses-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bloomerang/llms/bloomerang-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bloomerang-llms.txt
- group: auth
  href: https://artifacts.apis.io/bloomerang/well-known/bloomerang-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomerang-help-security.txt
- group: agent
  href: https://artifacts.apis.io/bloomerang/well-known/bloomerang-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloomerang-well-known.yml
- group: other
  href: https://artifacts.apis.io/bloomerang/hosts/bloomerang-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bloomerang-hosts.yml
- group: build
  href: https://artifacts.apis.io/bloomerang/integrations/bloomerang-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/bloomerang-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bloomerang/vendors/bloomerang-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bloomerang-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.bloomerang.com/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://bloomerang.statuspage.io/
- group: start
  title: ''
  type: SignUp
  url: https://bloomerang.com/givecon/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bloomerang.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://bloomerang.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://bloomerang.com/news
- group: other
  title: ''
  type: Leadership
  url: https://bloomerang.com/company/leadership
- group: docs
  title: ''
  type: APIReference
  url: https://bloomerang.com/company/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://help.bloomerang.com/en/articles/13382230-text-fundraising-quick-start-guide
- group: other
  href: https://artifacts.apis.io/bloomerang/capabilities/bloomerang-capability-edges.yml
  title: Bloomerang Business Capability Map
  type: CapabilityMap
  url: capabilities/bloomerang-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bloomerang/agentic-access/bloomerang-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bloomerang-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bloomerang/security/bloomerang-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bloomerang-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bloomerang/security/bloomerang-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomerang-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bloomerang/authentication/bloomerang-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bloomerang-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bloomerang/scopes/bloomerang-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bloomerang-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Bloomerang
- group: company
  title: ''
  type: Website
  url: https://bloomerang.com
- group: docs
  title: ''
  type: Documentation
  url: https://bloomerang.com/api
- group: commercial
  href: https://artifacts.apis.io/bloomerang/plans/bloomerang-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bloomerang-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bloomerang/rate-limits/bloomerang-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bloomerang-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bloomerang/finops/bloomerang-finops.yml
  title: ''
  type: FinOps
  url: finops/bloomerang-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://bloomerang.com/blog
created: '2026-07-03'
description: Bloomerang provides a cloud‑based donor management and fundraising CRM designed for small and mid‑size nonprofit organizations. The platform helps nonprofits track constituent records, manage donations and pledges, engage supporters through communications, and generate detailed reporting and analytics. Bloomerang’s suite includes tools for volunteer coordination, event management, and AI‑driven insights to improve donor retention. The company acquired Kindful in 2021, but continues to operate its own REST API v2 (base https://api.bloomerang.co/v2) for programmatic access to constituent, transaction, interaction, and related donor data, secured via API keys or OAuth 2.0.
finops:
- has_sources: true
  method: generated
  name: Bloomerang Finops
  primary_unit: ''
  service_category: Nonprofit CRM and Fundraising Software
  slug: bloomerang-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bloomerang.png
layout: provider
modified: '2026-07-03'
name: Bloomerang
nav: Providers
network: true
overview: 'Bloomerang publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Constituents API, Custom Fields API, Households API, and 21 more. Tagged areas include Non-Profit, Donor Management, CRM, Fundraising, and Fundraising Software.


  The Bloomerang catalog on APIs.io includes 1 Spectral governance ruleset.


  Bloomerang''s developer surface includes support, signup flow, pricing, API reference, getting-started guide, authentication, documentation, and 28 more developer resources.'
plans:
- name: Bloomerang Plans Pricing
  plan_count: 4
  slug: bloomerang-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 3
  name: Bloomerang Rate Limits
  slug: bloomerang-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Bloomerang API Rules
  rule_count: 59
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 8
  slug: bloomerang-rules
scopes:
- name: Bloomerang Scopes
  scope_count: 1
  slug: bloomerang-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.48
  coverage:
    artifact_dirs: 30
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 35.6
    contract_quality: 54.1
    developer_ergonomics: 52.8
    discoverability: 87.5
    operational_transparency: 35.7
  previous_composite: 53.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 24
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bloomerang/bloomerang-2026-07-25T203411.png
security:
- kind: authentication
  name: Bloomerang Authentication
  slug: bloomerang-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Bloomerang Domain Security
  slug: bloomerang-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Bloomerang Trust Center
  slug: bloomerang-trust-center
  summary_line: SOC 2, PCI DSS
skill_count: 5
skills:
- name: bloomerang-create-and-retrieve-constituent
  slug: bloomerang-create-and-retrieve-constituent
  url: https://artifacts.apis.io/bloomerang/skills/bloomerang-create-and-retrieve-constituent.md
- name: bloomerang-create-and-retrieve-transaction
  slug: bloomerang-create-and-retrieve-transaction
  url: https://artifacts.apis.io/bloomerang/skills/bloomerang-create-and-retrieve-transaction.md
- name: bloomerang-create-and-retrieve-wallet-item
  slug: bloomerang-create-and-retrieve-wallet-item
  url: https://artifacts.apis.io/bloomerang/skills/bloomerang-create-and-retrieve-wallet-item.md
- name: bloomerang-get-users-and-search
  slug: bloomerang-get-users-and-search
  url: https://artifacts.apis.io/bloomerang/skills/bloomerang-get-users-and-search.md
- name: bloomerang-refund-create-and-retrieve
  slug: bloomerang-refund-create-and-retrieve
  url: https://artifacts.apis.io/bloomerang/skills/bloomerang-refund-create-and-retrieve.md
slug: bloomerang
tags:
- Non-Profit
- Donor Management
- CRM
- Fundraising
- Fundraising Software
website: https://bloomerang.com
---
