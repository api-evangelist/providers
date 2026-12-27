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
    event_surface_described: false
    idempotency: verified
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
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 98
  human_in_the_loop: 0
  name: Lynx Agentic Access
  operation_count: 180
  slug: lynx-agentic-access
  summary_line: 180 operations · 98 acting
api_count: 18
apis:
- description: 'Lynx FinHealth API for embedded health accounts, enrollment, contributions, payments and distributions, transactions, and card issuance/management. Reference is gated behind developer login; a hosted '
  name: Lynx API
  slug: lynx-api
- baseURL: https://sandbox.lynx-fh.co
  baseurl_source: declared
  description: The Investments API from Lynx — 20 operation(s) for investments.
  name: Lynx Investments API
  phrasing_intents:
  - id: getInvestmentAccountBalance
    intent: Get a member's investment account balance
    question: How much cash is in a member's investment account right now?
  - id: getEODAccountPositions
    intent: List end-of-day equity positions
    question: What equity positions did a member hold at the close of business yesterday?
  - id: getAccountPerformance
    intent: Get a member's investment performance
    question: How much has a member's investment account made or lost today?
  - id: updatePortfolio
    intent: Reassign an account's risk portfolio
    question: How do I move a member from their current risk portfolio to a new one?
  - id: getAccountPositions
    intent: List a member's current equity positions
    question: Which stocks does a member currently hold?
  - id: closeAllPositions
    intent: Liquidate all held positions
    question: How do I sell every security a member holds at once?
  - id: getInvestmentAccountTransactions
    intent: List investment account transactions
    question: What trades and activity has a member's investment account had?
  - id: getDisclosuresUrl
    intent: Get the account opening disclosures URL
    question: Where do customers need to agree to terms before opening a brokerage account?
  phrasing_ops: 22
  slug: lynx-investments-api
- baseURL: https://sandbox.lynx-fh.co
  baseurl_source: declared
  description: The Tags API from Lynx — 2 operation(s) for tags.
  name: Lynx Tags API
  phrasing_intents:
  - id: addTag
    intent: Add tags to a resource
    question: Can I attach tags like customer segment or purpose to a member?
  - id: deleteTag
    intent: Delete a tag from a resource
    question: How do I remove a tag from a member or transaction?
  - id: patchTag
    intent: Update tags on a resource
    question: Can I change the tags already on a member?
  - id: getTags
    intent: List tags on a resource
    question: What tags are attached to a member or transaction?
  phrasing_ops: 4
  slug: lynx-tags-api
- baseURL: https://sandbox.lynx-fh.co
  baseurl_source: declared
  description: The Accounts API from Lynx — 9 operation(s) for accounts.
  name: Lynx Accounts API
  phrasing_intents:
  - id: getClientOrgAccountNumber
    intent: Get a client organization's FBO account number
    question: What is the full bank account number for a client organization's FBO account?
  - id: getAllFBOAccountBalances
    intent: Get settled and available balances for a client org
    question: What is the settled and available balance across all FBO accounts of a client organization?
  - id: getClientOrgAccounts
    intent: List a client organization's business accounts
    question: Which business accounts belong to a client organization?
  - id: updateMemberAccount
    intent: Update a member account
    question: How do I change the details of a member's account?
  - id: getMemberAccountNumber
    intent: Get a member's account number
    question: What is the full account number for a member's account?
  - id: postAccountTransfer
    intent: Request a transfer between member accounts
    question: How do I move money between two member accounts?
  - id: getAccountTransfers
    intent: List a member's account transfers
    question: What transfers have been requested between a member's accounts?
  - id: getBalance
    intent: Get a member's account balance
    question: What is the settled and available balance of a member's account?
  phrasing_ops: 9
  slug: lynx-accounts-api
- baseURL: https://sandbox.lynx-fh.co
  baseurl_source: declared
  description: The Cards API from Lynx — 14 operation(s) for cards.
  name: Lynx Cards API
  phrasing_intents:
  - id: activateCard
    intent: Activate a card
    question: How do I turn on a card so it can be used for transactions?
  - id: createMemberCard
    intent: Add a card to an existing member
    question: How do I issue a second card to a member who already has one?
  - id: getCardRequests
    intent: List card requests
    question: Which card requests have been made for a member?
  - id: closeCard
    intent: Close a card
    question: How do I permanently shut down a card?
  - id: createDependentCard
    intent: Request a card for a dependent
    question: How do I get a card for a spouse or child?
  - id: getCard
    intent: Get a card's details
    question: What are the details of a specific card?
  - id: freezeCard
    intent: Freeze a card
    question: How do I temporarily suspend a card?
  - id: getCards
    intent: List all cards for a member
    question: Which cards does a member own?
  phrasing_ops: 14
  slug: lynx-cards-api
- baseURL: https://sandbox.lynx-fh.co
  baseurl_source: declared
  description: The Claims API from Lynx — 3 operation(s) for claims.
  name: Lynx Claims API
  phrasing_intents:
  - id: updateClaim
    intent: Update a submitted claim
    question: Can I edit a claim that's already been submitted?
  - id: createClaim
    intent: Submit a claim for an out-of-pocket expense
    question: How does a member file a claim for a medical expense?
  - id: memberClaimDetail
    intent: Get a member's claim details
    question: What are the details of a specific claim?
  - id: memberClaims
    intent: List a member's claims
    question: Which claims has a member submitted?
  phrasing_ops: 4
  slug: lynx-claims-api
- baseURL: https://sandbox.lynx-fh.co
  baseurl_source: declared
  description: The client-org-application-token-controller API from Lynx — 1 operation(s) for client-org-application-token-controller.
  name: Lynx Client Org Application Token Controller API
  phrasing_intents:
  - id: generateApplicationToken
    intent: Generate an application token for a client org
    question: How do I get a new API token for an application under my client organization?
  phrasing_ops: 1
  slug: lynx-client-org-application-token-controller-api
- baseURL: https://sandbox.lynx-fh.co
  baseurl_source: declared
  description: The Clients API from Lynx — 5 operation(s) for clients.
  name: Lynx Clients API
  phrasing_intents:
  - id: getClientOrgApplications
    intent: List a client organization's applications
    question: Which applications are associated with a client organization?
  - id: getClientOrgSubscribedEvents
    intent: List a client organization's subscribed events
    question: Which events is a client organization subscribed to?
  - id: updateClientOrgSubscribedEvents
    intent: Update a client organization's event subscriptions
    question: How do I change which events a client organization subscribes to?
  - id: getClientOrgPlanSummary
    intent: Summarize a client organization's plans and products
    question: What plans and products does a client organization have?
  - id: patchClientOrgSubstantiationModel
    intent: Update auto-substantiation rules
    question: How do I change how client substantiation notifications are sent?
  - id: getClientOrgSubstantiationModel
    intent: View a client organization's substantiation rules
    question: What auto-substantiation rules does a client organization use?
  - id: getClientOrgWebHookUrls
    intent: List a client organization's webhook URLs
    question: Which webhook URLs are configured for a client organization?
  - id: addClientOrgWebHookUrl
    intent: Add a webhook URL for a client
    question: How do I set up a webhook that fires when client subsidies change?
  phrasing_ops: 9
  slug: lynx-clients-api
- baseURL: https://sandbox.lynx-fh.co
  baseurl_source: declared
  description: The Commerce API from Lynx — 23 operation(s) for commerce.
  name: Lynx Commerce API
  phrasing_intents:
  - id: addToCart
    intent: Add an item to a member's cart
    question: How do I add a commodity to a member's cart?
  - id: getCartDetail
    intent: Get a member's cart details
    question: What is in a member's cart right now?
  - id: updateCart
    intent: Update an item in a member's cart
    question: Can I change the quantity of something already in a member's cart?
  - id: deleteCoupon
    intent: Remove a coupon from a member's cart
    question: How do I remove a promotional coupon from a member's cart?
  - id: validateCoupon
    intent: Check a coupon code against the cart
    question: How do I check whether a member's coupon code applies to their current cart?
  - id: deleteExternalCard
    intent: Remove an external card from a member
    question: How do I remove a card a member added to their account?
  - id: getExternalCardsList
    intent: List a member's external cards
    question: Which cards has a member added to their account?
  - id: postMemberEcommerceOrder
    intent: Place an e-commerce order
    question: How do I place a full order for a member through e-commerce?
  phrasing_ops: 25
  slug: lynx-commerce-api
- baseURL: https://sandbox.lynx-fh.co
  baseurl_source: declared
  description: The Copay API from Lynx — 2 operation(s) for copay.
  name: Lynx Copay API
  phrasing_intents:
  - id: getCopayGroupsByClientOrg
    intent: List copay groups for a client organization
    question: Which copay groups are configured for a client organization?
  - id: create
    intent: Set up copay groups
    question: How do I define copay amounts per MCC category for substantiating transactions?
  - id: replace
    intent: Replace a client org copay group
    question: How do I overwrite a whole copay group for my client organization?
  - id: edit
    intent: Change a copay group
    question: How do I change the effective or expiration date of a copay group?
  - id: deleteCopayGroupAmount
    intent: Delete a copay amount from a copay group
    question: How do I remove a copay amount from a client organization copay group category?
  - id: getCopayGroupDetail
    intent: Get a copay group's details
    question: What are the details of a specific copay group?
  phrasing_ops: 6
  slug: lynx-copay-api
- baseURL: https://sandbox.lynx-fh.co
  baseurl_source: declared
  description: The Enrollments API from Lynx — 3 operation(s) for enrollments.
  name: Lynx Enrollments API
  phrasing_intents:
  - id: businessEnroll
    intent: Enroll a client organization
    question: How do I enroll my whole company with Lynx?
  - id: getMemberEnrollmentsByClientOrg
    intent: List member enrollments for a client
    question: Which members of my company have enrolled?
  - id: member
    intent: Enroll a single member
    question: How do I enroll one employee onto Lynx?
  - id: patchMemberEnrollment
    intent: Enroll an existing member in another product
    question: Can I add Investments to a member who already has a HSA?
  phrasing_ops: 4
  slug: lynx-enrollments-api
- baseURL: https://sandbox.lynx-fh.co
  baseurl_source: declared
  description: The Expense API from Lynx — 1 operation(s) for expense.
  name: Lynx Expense API
  phrasing_intents:
  - id: createMemberExpense
    intent: Log a member's expense
    question: How do I log an expense a member incurred?
  phrasing_ops: 1
  slug: lynx-expense-api
- baseURL: https://sandbox.lynx-fh.co
  baseurl_source: declared
  description: The Externalaccounts API from Lynx — 6 operation(s) for externalaccounts.
  name: Lynx Externalaccounts API
  phrasing_intents:
  - id: getClientOrgAccounts
    intent: List external accounts linked to a client organization
    question: Which external accounts are linked to my client organization?
  - id: addClientOrgExternalBankAccount
    intent: Link an external account to a client organization
    question: How do I let a client organization transfer funds into an FBO contribution account from a bank?
  - id: deleteClientOrgAccount
    intent: Delete a linked external account from a client organization
    question: How do I unlink a bank account from my client organization?
  - id: updateBankAccountAuthorization
    intent: Authorize an external account for ACH
    question: How do I let a client organization actually send ACH transactions from a linked account?
  - id: deleteMemberExternalAccount
    intent: Delete a linked external account from a member
    question: How do I unlink a bank account from a member's HSA?
  - id: createExternalAccount
    intent: Link a member's bank account to their HSA
    question: How do I connect a member's bank account so they can transfer money into their HSA?
  - id: addAccount
    intent: Link a Plaid-verified bank account to a member's HSA
    question: What happens when I link a Plaid-verified bank account to a member's HSA?
  - id: getAll
    intent: List a member's linked external accounts
    question: Which external accounts has a member linked for contributions or reimbursements?
  phrasing_ops: 9
  slug: lynx-externalaccounts-api
- baseURL: https://sandbox.lynx-fh.co
  baseurl_source: declared
  description: The Externalnotifications API from Lynx — 7 operation(s) for externalnotifications.
  name: Lynx Externalnotifications API
  phrasing_intents:
  - id: getClientOrgNotificationConfiguration
    intent: Get a client organization's notification config
    question: What message and recipients does a client organization's notification use?
  - id: createClientOrgNotificationConfig
    intent: Configure a member alert
    question: How do I get members alerted when payments are sent?
  - id: patchClientOrgNotificationConfig
    intent: Update a member alert
    question: Can I change the recipient of a configured member alert?
  - id: deleteClientOrgNotificationConfig
    intent: Delete a client organization notification
    question: How do I stop a notification from being sent to members?
  - id: getClientOrgNotificationConfigurationById
    intent: Get a notification config by ID
    question: Can I fetch a notification configuration using its ID?
  - id: getAllClientOrgNotificationConfigs
    intent: List all client organization notifications
    question: Which notifications have I configured for my members?
  - id: updateMemberNotificationStatus
    intent: Mark a member's notification as read
    question: How do I mark a member notification as read?
  - id: getUnreadMemberNotificationsCount
    intent: Count unread member notifications
    question: How many unread notifications does a member have?
  phrasing_ops: 10
  slug: lynx-externalnotifications-api
- baseURL: https://sandbox.lynx-fh.co
  baseurl_source: declared
  description: The member-expense-controller API from Lynx — 4 operation(s) for member-expense-controller.
  name: Lynx Member Expense Controller API
  phrasing_intents:
  - id: updateMemberExpense
    intent: Edit a cardholder's expense
    question: How can a cardholder change the amount on an expense?
  - id: deleteMemberExpenseReceipt
    intent: Delete a receipt from a member's expense
    question: How do I remove a receipt from a member's expense?
  - id: addExpenseReceipts
    intent: Upload receipts to an expense
    question: How do cardholders attach receipts to an expense?
  - id: getMemberExpenses
    intent: List a member's expenses
    question: What expenses has a member recorded?
  phrasing_ops: 4
  slug: lynx-member-expense-controller-api
- baseURL: https://sandbox.lynx-fh.co
  baseurl_source: declared
  description: The Members API from Lynx — 8 operation(s) for members.
  name: Lynx Members API
  phrasing_intents:
  - id: accountDetails
    intent: List a member's accounts
    question: Which accounts does a member have across their organizations?
  - id: updateMemberAddresses
    intent: Update a member's addresses
    question: How do I change a member's address?
  - id: deleteMemberAddress
    intent: Delete a member's address
    question: How do I remove an address from a member?
  - id: getMemberDetails
    intent: Get a member's full profile
    question: What is a member's full profile including their plan benefit package?
  - id: updateMemberDetails
    intent: Update a member's profile details
    question: How do I change a member's profile details?
  - id: updateMemberEmails
    intent: Update a member's email addresses
    question: How do I change a member's email addresses?
  - id: deleteMemberEmail
    intent: Delete a member's email address
    question: How do I remove an email from a member?
  - id: getMemberSummariesByClientOrg
    intent: List members of an organization
    question: Who are the members of my organization?
  phrasing_ops: 14
  slug: lynx-members-api
- baseURL: https://sandbox.lynx-fh.co
  baseurl_source: declared
  description: The Payments API from Lynx — 11 operation(s) for payments.
  name: Lynx Payments API
  phrasing_intents:
  - id: achPull
    intent: Pull funds from a child client's external account
    question: How do I move money from a child client's external account into their FBO contribution account?
  - id: achPullv2
    intent: Pull funds into a client-owned account
    question: Can I pull money from a linked external account into a specific client-owned account?
  - id: achPush
    intent: Push funds from a client's revenue account
    question: How do I send money from a client's revenue account to their linked external account?
  - id: deleteAchPush
    intent: Delete a pending ACH push
    question: Can I cancel an ACH push that hasn't been processed yet?
  - id: executeExternalBookTransfer
    intent: Move funds between client org accounts
    question: How do I move funds between different contribution FBOs of the same client?
  - id: clientOrgContribute
    intent: Contribute to a member account from a client
    question: How does a client organization send money to a member account on the Lynx platform?
  - id: adjustMemberPurse
    intent: Adjust a member's account balance
    question: Can I increase or decrease a member's account balance manually?
  - id: memberFundTransfer
    intent: Transfer funds between a member's accounts
    question: How do I move funds between two member accounts in different sub-programs?
  phrasing_ops: 12
  slug: lynx-payments-api
- baseURL: https://sandbox.lynx-fh.co
  baseurl_source: declared
  description: The Relatedpersons API from Lynx — 7 operation(s) for relatedpersons.
  name: Lynx Relatedpersons API
  phrasing_intents:
  - id: addNewRelatedPerson
    intent: Add a related person
    question: How do I add a person who is related to a member?
  - id: deleteRelatedPerson
    intent: Remove a related person from a member
    question: How do I remove a related person from a member?
  - id: updateRelatedPersonAddresses
    intent: Update a related person's addresses
    question: How do I change the address on file for a related person?
  - id: deleteRelatedPersonAddress
    intent: Delete a related person's address
    question: How do I remove one address from a related person?
  - id: updateAllocationPercentage
    intent: Update beneficiaries' allocation percentages
    question: How do I change how much each beneficiary gets of a member's allocation?
  - id: getRelatedPersonDetails
    intent: Get a related person's details
    question: What are the details of a related person on a member's account?
  - id: updateRelatedPersonDetails
    intent: Update a related person's details
    question: How do I update the name or other details of a related person?
  - id: putRelatedPersonEmails
    intent: Update a related person's emails
    question: How do I change the email addresses for a related person?
  phrasing_ops: 12
  slug: lynx-relatedpersons-api
- baseURL: https://sandbox.lynx-fh.co
  baseurl_source: declared
  description: The Substantiation API from Lynx — 5 operation(s) for substantiation.
  name: Lynx Substantiation API
  phrasing_intents:
  - id: getAllMemberSubstantiations
    intent: List substantiation items for a member
    question: Which transactions does a member need to substantiate?
  - id: patchMemberSubstantiation
    intent: Approve, reject or request more info on substantiation
    question: How do I mark a member's expense as ineligible?
  - id: getMemberSubstantiationHistory
    intent: Get substantiation history for a transaction
    question: What has happened to a member's substantiation over time?
  - id: deleteMemberSubstantiationReceipt
    intent: Delete a receipt from substantiation
    question: How do I remove a receipt from a member's substantiation?
  - id: addReceipts
    intent: Upload receipts to substantiation
    question: How do members upload receipts for substantiation?
  phrasing_ops: 5
  slug: lynx-substantiation-api
- baseURL: https://sandbox.lynx-fh.co
  baseurl_source: declared
  description: The Transactions API from Lynx — 13 operation(s) for transactions.
  name: Lynx Transactions API
  phrasing_intents:
  - id: getPendingACHActivity
    intent: List pending ACH transactions for a client
    question: Which ACH transactions are still pending for my client organization?
  - id: getAllMemberAuthorizationsByClient
    intent: List member authorizations for a client
    question: What authorizations have my members completed in the last seven days?
  - id: getClientOrgTransactions
    intent: List a client's business account transactions
    question: What transactions have happened on my client organization's business accounts?
  - id: getAllMemberTransactionsByClient
    intent: List all member transactions for a client
    question: What transactions have my members made across the whole client organization?
  - id: getMemberAuthorizationsDetail
    intent: Get a member authorization
    question: What are the details of a specific member authorization?
  - id: getMemberAuthorizationSummary
    intent: List a member's authorizations
    question: Which authorizations does a member have, settled or pending?
  - id: getMemberContributionLimit
    intent: Get a member's contribution limit
    question: What is the maximum I can contribute on behalf of a member?
  - id: getMemberContributionDetail
    intent: Get a member contribution request
    question: What are the details of a member's contribution request?
  phrasing_ops: 13
  slug: lynx-transactions-api
- baseURL: https://sandbox.lynx-fh.co
  baseurl_source: declared
  description: The Uploads API from Lynx — 2 operation(s) for uploads.
  name: Lynx Uploads API
  phrasing_intents:
  - id: businessUploadDocument
    intent: Upload a client organization enrollment document
    question: How do I upload a client organization's enrollment documents?
  - id: handleFileUpload
    intent: Upload a member enrollment document
    question: How do I upload a member's enrollment documents?
  phrasing_ops: 2
  slug: lynx-uploads-api
artifact_total: 122
common:
- group: other
  href: https://artifacts.apis.io/lynx/capabilities/lynx-capability-edges.yml
  title: Lynx Business Capability Map
  type: CapabilityMap
  url: capabilities/lynx-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lynx/agentic-access/lynx-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lynx-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lynx/rules/lynx-rules.yml
  title: ''
  type: Spectral
  url: rules/lynx-rules.yml
- group: design
  href: https://artifacts.apis.io/lynx/json-ld/lynx-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lynx-context.jsonld
- group: design
  href: https://artifacts.apis.io/lynx/vocabulary/lynx-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lynx-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lynx/data-model/lynx-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lynx-data-model.yml
- group: operate
  href: https://artifacts.apis.io/lynx/lifecycle/lynx-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/lynx-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lynx/errors/lynx-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lynx-problem-types.yml
- group: other
  href: https://artifacts.apis.io/lynx/hosts/lynx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lynx-hosts.yml
- group: other
  href: https://artifacts.apis.io/lynx/vendors/lynx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lynx-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.lynx-fh.com/news
- group: auth
  href: https://artifacts.apis.io/lynx/authentication/lynx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lynx-authentication.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.lynx-fh.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://lynx-fh.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.lynx-fh.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lynx-fh.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lynx-fh.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.lynx-fh.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.lynx-fh.com/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lynx-fh.com/
- group: start
  title: ''
  type: Sandbox
  url: https://sandbox.lynx-fh.co/client-ui/
- group: start
  title: ''
  type: SignUp
  url: https://www.lynx-fh.com/request-lynx-api-access
- group: operate
  title: ''
  type: Support
  url: https://www.lynx-fh.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.lynx-fh.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lynx-fh.com/website-privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lynx-fh.com/website-terms-conditions
- group: auth
  title: ''
  type: Compliance
  url: https://www.lynx-fh.com/
- group: design
  href: https://artifacts.apis.io/lynx/conformance/lynx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lynx-conformance.yml
- group: design
  href: https://artifacts.apis.io/lynx/lifecycle/lynx-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lynx-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/lynx/changelog/lynx-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lynx-changelog.yml
- group: start
  href: https://artifacts.apis.io/lynx/sandbox/lynx-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/lynx-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/lynx/security/lynx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lynx-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/lynx/terms/lynx-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lynx-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lynx/privacy/lynx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lynx-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lynx/eligibility/lynx-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lynx-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lynx/ai-preferences/lynx-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lynx-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lynx/data-license/lynx-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lynx-data-license.yml
created: '2026-07-17'
description: Lynx (Lynx FinHealth) is a healthcare fintech platform that provides embedded banking, payments, benefits, and e-commerce infrastructure for health plans, providers, and digital health companies. Its API-first and white-label platform powers consumer-directed health accounts (HSA/FSA), ICHRA administration, directed and filtered spend accounts, instant physical and virtual card issuance with merchant and SKU-level controls, supplemental benefits, pharmacy access, rewards and incentive programs, and a qualified medical expense (QME) e-commerce marketplace with end-to-end fulfillment. Lynx is SOC 2 and HITRUST certified and exposes a developer hub, dated changelog, hosted sandbox, and Atlassian status page. Surfaced as a portfolio company of Obvious Ventures and enriched from the public Lynx surface (the full API reference, authentication model, and test data are gated behind developer login).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lynx.png
json_schemas:
- name: ACHActivityResponseDoc
  property_count: 4
  slug: lynx-achactivity-response-doc
- name: AdHocNotificationRequest
  property_count: 2
  slug: lynx-ad-hoc-notification-request
- name: AddReceiptResponse
  property_count: 4
  slug: lynx-add-receipt-response
- name: BaseMemberResponse
  property_count: 2
  slug: lynx-base-member-response
- name: BaseResponse
  property_count: 2
  slug: lynx-base-response
- name: CalculateSalesTaxResponse
  property_count: 5
  slug: lynx-calculate-sales-tax-response
- name: CardStatusChangeRequest
  property_count: 2
  slug: lynx-card-status-change-request
- name: ClientOrgApplicationTokenRequestDoc
  property_count: 2
  slug: lynx-client-org-application-token-request-doc
- name: ClientOrgApplicationTokenResponse
  property_count: 4
  slug: lynx-client-org-application-token-response
- name: ClientOrgExclusionListRequest
  property_count: 2
  slug: lynx-client-org-exclusion-list-request
- name: ClientOrgNotificationConfigurationData
  property_count: 16
  slug: lynx-client-org-notification-configuration-data
- name: ClientOrgNotificationConfigurationResponse
  property_count: 2
  slug: lynx-client-org-notification-configuration-response
- name: ClientOrgRequest
  property_count: 2
  slug: lynx-client-org-request
- name: ClientOrgSubscribedEventsRequest
  property_count: 2
  slug: lynx-client-org-subscribed-events-request
- name: ClientOrgSubstantiationModelDto
  property_count: 11
  slug: lynx-client-org-substantiation-model-dto
- name: ClientOrgSubstantiationModelRequest
  property_count: 2
  slug: lynx-client-org-substantiation-model-request
- name: CommerceCatalogFacetsResponse
  property_count: 2
  slug: lynx-commerce-catalog-facets-response
- name: CommerceCommodityListDocModelResponse
  property_count: 3
  slug: lynx-commerce-commodity-list-doc-model-response
- name: CopayCreateResponse
  property_count: 2
  slug: lynx-copay-create-response
- name: CopayGroupGetDetail
  property_count: 2
  slug: lynx-copay-group-get-detail
- name: DocClientOrgCopayGroupCreateRequest
  property_count: 2
  slug: lynx-doc-client-org-copay-group-create-request
- name: DocClientOrgCopayGroupEditRequest
  property_count: 2
  slug: lynx-doc-client-org-copay-group-edit-request
- name: DocCopayGroupGetRequest
  property_count: 2
  slug: lynx-doc-copay-group-get-request
- name: DocCreateClientOrgExternalBankAccountRequest
  property_count: 2
  slug: lynx-doc-create-client-org-external-bank-account-request
- name: DocExternalBookTransferRequest
  property_count: 2
  slug: lynx-doc-external-book-transfer-request
- name: DocLinkAccountRequest
  property_count: 2
  slug: lynx-doc-link-account-request
- name: DocMemberBankAccountRequest
  property_count: 2
  slug: lynx-doc-member-bank-account-request
- name: DocMemberBankAccountRequestVerified
  property_count: 2
  slug: lynx-doc-member-bank-account-request-verified
- name: DocMemberIncentiveContributionRequest
  property_count: 2
  slug: lynx-doc-member-incentive-contribution-request
- name: DocMemberIncentiveRedemptionRequest
  property_count: 2
  slug: lynx-doc-member-incentive-redemption-request
- name: DocMemberReimburseRequest
  property_count: 2
  slug: lynx-doc-member-reimburse-request
- name: DocPostDependentCardRequest
  property_count: 2
  slug: lynx-doc-post-dependent-card-request
- name: DocUpdateBankAccountRequest
  property_count: 2
  slug: lynx-doc-update-bank-account-request
- name: EmailRelatedPersonRequest
  property_count: 2
  slug: lynx-email-related-person-request
- name: GetAccountPerformanceResponse
  property_count: 6
  slug: lynx-get-account-performance-response
- name: GetAccountPositionsResponse
  property_count: 6
  slug: lynx-get-account-positions-response
- name: GetClaimDetailResponse
  property_count: 1
  slug: lynx-get-claim-detail-response
- name: GetClaimsResponse
  property_count: 2
  slug: lynx-get-claims-response
- name: GetClientOrgBankAccountBalanceResponse
  property_count: 2
  slug: lynx-get-client-org-bank-account-balance-response
- name: GetClientOrgExclusionList
  property_count: 2
  slug: lynx-get-client-org-exclusion-list
- name: GetCommodityDetailDocModelResponse
  property_count: 2
  slug: lynx-get-commodity-detail-doc-model-response
- name: GetContributionLimitResponse
  property_count: 6
  slug: lynx-get-contribution-limit-response
- name: GetMemberAccountBalanceResponse
  property_count: 3
  slug: lynx-get-member-account-balance-response
- name: GetMemberAccountTransferResponse
  property_count: 3
  slug: lynx-get-member-account-transfer-response
- name: GetMemberCardsResponse
  property_count: 3
  slug: lynx-get-member-cards-response
- name: GetMemberEnrollmentsByClientResponse
  property_count: 2
  slug: lynx-get-member-enrollments-by-client-response
- name: GetMemberExpenseResponse
  property_count: 3
  slug: lynx-get-member-expense-response
- name: GetMemberExternalAccountsResponse
  property_count: 3
  slug: lynx-get-member-external-accounts-response
- name: GetMemberSubstantiationHistoryResponse
  property_count: 8
  slug: lynx-get-member-substantiation-history-response
- name: GetMemberSubstantiationResponse
  property_count: 2
  slug: lynx-get-member-substantiation-response
- name: GetRelatedPersonDetailsResponseDoc
  property_count: 2
  slug: lynx-get-related-person-details-response-doc
- name: GetTagsResponseDoc
  property_count: 2
  slug: lynx-get-tags-response-doc
- name: MemberAccountStatusRequest
  property_count: 2
  slug: lynx-member-account-status-request
- name: MemberAuthorizationDetailResponse
  property_count: 3
  slug: lynx-member-authorization-detail-response
- name: MemberAuthorizationSummaryResponse
  property_count: 3
  slug: lynx-member-authorization-summary-response
- name: MemberCardRequest
  property_count: 2
  slug: lynx-member-card-request
- name: MemberContributionRequestDetailResponse
  property_count: 3
  slug: lynx-member-contribution-request-detail-response
- name: MemberContributionRequestSummaryResponse
  property_count: 3
  slug: lynx-member-contribution-request-summary-response
- name: MemberExpenseReceiptDoc
  property_count: 2
  slug: lynx-member-expense-receipt-doc
- name: MemberExpenseResponse
  property_count: 2
  slug: lynx-member-expense-response
- name: MemberRequest
  property_count: 2
  slug: lynx-member-request
- name: MemberUploadReceiptDoc
  property_count: 2
  slug: lynx-member-upload-receipt-doc
- name: MemberViewCommerceClassificationDto
  property_count: 9
  slug: lynx-member-view-commerce-classification-dto
- name: PatchBeneficiariesAllocationPercentageRequest
  property_count: 2
  slug: lynx-patch-beneficiaries-allocation-percentage-request
- name: PatchBeneficiariesAllocationPercentageResponseDoc
  property_count: 2
  slug: lynx-patch-beneficiaries-allocation-percentage-response-doc
- name: PatchClientOrgNotificationConfigurationRequest
  property_count: 2
  slug: lynx-patch-client-org-notification-configuration-request
- name: PatchClientOrgSubstantiationModelResponse
  property_count: 2
  slug: lynx-patch-client-org-substantiation-model-response
- name: PatchMemberAccountRequestDoc
  property_count: 2
  slug: lynx-patch-member-account-request-doc
- name: PatchMemberEnrollmentRequestDoc
  property_count: 2
  slug: lynx-patch-member-enrollment-request-doc
- name: PatchMemberEnrollmentResponseDoc
  property_count: 2
  slug: lynx-patch-member-enrollment-response-doc
- name: PatchMemberExpenseDataDoc
  property_count: 2
  slug: lynx-patch-member-expense-data-doc
- name: PatchMemberNotificationStatusRequest
  property_count: 2
  slug: lynx-patch-member-notification-status-request
- name: PatchMemberTransactionSubstantiationRequest
  property_count: 2
  slug: lynx-patch-member-transaction-substantiation-request
- name: PatchMemberTransactionSubstantiationResponse
  property_count: 2
  slug: lynx-patch-member-transaction-substantiation-response
- name: PatchTagRequestDoc
  property_count: 2
  slug: lynx-patch-tag-request-doc
- name: PersistClaimsResponse
  property_count: 2
  slug: lynx-persist-claims-response
- name: PostClientOrgNotificationConfigurationRequest
  property_count: 2
  slug: lynx-post-client-org-notification-configuration-request
- name: PostEcommerceRefundRequest
  property_count: 2
  slug: lynx-post-ecommerce-refund-request
- name: PostMemberAccountAdjustmentRequest
  property_count: 2
  slug: lynx-post-member-account-adjustment-request
- name: PostMemberAccountTransferRequest
  property_count: 2
  slug: lynx-post-member-account-transfer-request
- name: PostMemberClaimRequest
  property_count: 2
  slug: lynx-post-member-claim-request
- name: PostMemberEcommerceOrderRequestDoc
  property_count: 2
  slug: lynx-post-member-ecommerce-order-request-doc
- name: PostMemberExpenseDataDoc
  property_count: 2
  slug: lynx-post-member-expense-data-doc
- name: PostMemberTransferRequest
  property_count: 2
  slug: lynx-post-member-transfer-request
- name: PostReplaceEcommerceOrderRequest
  property_count: 2
  slug: lynx-post-replace-ecommerce-order-request
- name: PostTagResponseDoc
  property_count: 2
  slug: lynx-post-tag-response-doc
- name: PutCommerceSalesTaxRequest
  property_count: 2
  slug: lynx-put-commerce-sales-tax-request
- name: PutMemberClaimRequest
  property_count: 2
  slug: lynx-put-member-claim-request
- name: ReissueCardRequestDoc
  property_count: 2
  slug: lynx-reissue-card-request-doc
- name: ReplaceCardRequestDoc
  property_count: 2
  slug: lynx-replace-card-request-doc
- name: TagRequest
  property_count: 2
  slug: lynx-tag-request
- name: UpdateRelatedPersonAddressesRequestDoc
  property_count: 2
  slug: lynx-update-related-person-addresses-request-doc
- name: UpdateRelatedPersonPhonesRequestDoc
  property_count: 2
  slug: lynx-update-related-person-phones-request-doc
- name: UploadBusinessDocumentResponse
  property_count: 3
  slug: lynx-upload-business-document-response
- name: UploadDocumentRequestMultipart
  property_count: 2
  slug: lynx-upload-document-request-multipart
- name: ValidateCouponRequest
  property_count: 2
  slug: lynx-validate-coupon-request
jsonld:
- class_count: 120
  name: Lynx Context
  property_count: 223
  slug: lynx-context
layout: provider
modified: '2026-10-06'
name: Lynx
nav: Providers
network: true
overview: 'Lynx publishes 18 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Investments API, Tags API, Accounts API, and 18 more. Tagged areas include Company, Healthcare, Fintech, Payments, and Benefits.


  The Lynx catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lynx''s developer surface includes authentication, documentation, API reference, getting-started guide, changelog, sandbox, signup flow, and 30 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Lynx API Rules
  rule_count: 18
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 7
  slug: lynx-rules
score:
  band: strong
  composite: 59.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.95
      facet: regulatory
      mean: 19.5
      score: 25.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 57.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.0
  coverage:
    artifact_dirs: 34
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 35.6
    contract_quality: 81.9
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 59.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 20
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hitrust
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/lynx/lynx-2026-07-25T225752.png
security:
- kind: authentication
  name: Lynx Authentication
  slug: lynx-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Lynx Domain Security
  slug: lynx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lynx
tags:
- Company
- Healthcare
- Fintech
- Payments
- Benefits
- Health Savings
- Embedded Finance
- Card Issuing
- Insurance
website: https://lynx-fh.com
---
