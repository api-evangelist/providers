---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 151
  human_in_the_loop: 0
  name: Soldo Agentic Access
  operation_count: 235
  slug: soldo-agentic-access
  summary_line: 235 operations · 151 acting
api_count: 1
apis:
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Accounting Classification API from Soldo — 1 operation(s) for accounting classification.
  name: Soldo Accounting Classification API
  phrasing_intents:
  - id: expense-category-search
    intent: Search expense categories
    question: How do I find the expense categories set up for my business?
  phrasing_ops: 1
  slug: soldo-accounting-classification-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Addresses API from Soldo — 2 operation(s) for addresses.
  name: Soldo Addresses API
  phrasing_intents:
  - id: address-search
    intent: Search shipping addresses
    question: Which shipping addresses are set up for a user?
  - id: address-add
    intent: Add a shipping address
    question: How do I add a new shipping address for a recipient?
  - id: address-get
    intent: Get a shipping address
    question: What are the details of one shipping address?
  - id: address-update
    intent: Update a shipping address
    question: How do I change the city or postcode on an existing address?
  - id: address-delete
    intent: Delete a shipping address
    question: How do I remove a shipping address?
  phrasing_ops: 5
  slug: soldo-addresses-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Authentication API from Soldo — 2 operation(s) for authentication.
  name: Soldo Authentication API
  phrasing_intents:
  - id: authorize
    intent: Get an OAuth2 token for the API
    question: How do I get an access token for the Soldo API?
  - id: who-am-i
    intent: Check who owns the current access token
    question: Which user does my current access token belong to?
  phrasing_ops: 2
  slug: soldo-authentication-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Auto-Transfer Presets API from Soldo — 5 operation(s) for auto-transfer presets.
  name: Soldo Auto-Transfer Presets API
  phrasing_intents:
  - id: wallet-auto-transfer-preset-set
    intent: Add wallets to an auto-transfer preset
    question: How do I add wallets to an auto-transfer preset?
  - id: wallet-auto-transfer-preset-get
    intent: Get an auto-transfer preset
    question: What wallets are in a given auto-transfer preset?
  - id: wallet-auto-transfer-preset-delete
    intent: Delete an auto-transfer preset
    question: How do I delete an auto-transfer preset?
  - id: wallet-auto-transfer-presets-search
    intent: Search auto-transfer presets
    question: Which auto-transfer presets exist for a given currency?
  - id: wallet-auto-transfer-preset-unset
    intent: Remove wallets from an auto-transfer preset
    question: How do I take wallets out of an auto-transfer preset?
  phrasing_ops: 5
  slug: soldo-auto-transfer-presets-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Autotags API from Soldo — 2 operation(s) for autotags.
  name: Soldo Autotags API
  phrasing_intents:
  - id: autotag-search
    intent: Search autotags
    question: Which autotags are set up for my business?
  - id: autotag-add
    intent: Create an autotag
    question: How do I auto-tag transactions that match certain criteria?
  - id: autotag-get
    intent: Get an autotag
    question: What criteria does a particular autotag use?
  - id: autotag-update
    intent: Update an autotag
    question: Can I change the criteria or operation of an existing autotag?
  - id: autotag-delete
    intent: Delete an autotag
    question: How do I remove an autotag I no longer need?
  phrasing_ops: 5
  slug: soldo-autotags-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Business Trips API from Soldo — 7 operation(s) for business trips.
  name: Soldo Business Trips API
  phrasing_intents:
  - id: business-trip-search
    intent: Search business trips
    question: Which business trips were booked by a given employee?
  - id: business-trip-add
    intent: Book a business trip
    question: How do I book a business trip for an employee?
  - id: business-trip-get
    intent: Get a business trip
    question: What are the details of one business trip?
  - id: business-trip-delete
    intent: Delete a business trip
    question: Can I delete a business trip?
  - id: business-trip-complete-transfer
    intent: Complete a business trip's funds transfer
    question: How do I finalize the money transfer for a business trip?
  - id: business-trip-update-details
    intent: Update a business trip's details
    question: Can I change the destination or dates of a business trip?
  - id: business-trip-update-expenses
    intent: Set how trip expenses are allocated
    question: How do I allocate expenses for a business trip?
  - id: business-trip-update-post-actions
    intent: Set actions after a trip ends
    question: What happens to unused funds after a business trip?
  phrasing_ops: 9
  slug: soldo-business-trips-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Card Rules API from Soldo — 7 operation(s) for card rules.
  name: Soldo Card Rules API
  phrasing_intents:
  - id: card-rule-cashpoint-get
    intent: Get a card's cashpoint rules
    question: What daily cashpoint limits are set on a card?
  - id: card-rule-countries-get
    intent: Get a card's country spending rules
    question: Which countries can a card be used in?
  - id: card-rule-countries-set
    intent: Set a card's country spending rules
    question: How do I restrict a card to spend only in certain countries?
  - id: card-rule-merchant-categories-get
    intent: Get a card's merchant category rules
    question: Which merchant categories are blocked on a card?
  - id: card-rule-merchant-categories-set
    intent: Set a card's merchant category rules
    question: How do I block a card from spending at certain merchant categories?
  - id: card-rule-spending-limits-get
    intent: Get a card's spending limits
    question: What daily, weekly and monthly spending limits apply to a card?
  - id: card-rule-cashpoint-set
    intent: Set a card's cashpoint limit
    question: How do I cap how much cash a card can withdraw?
  - id: card-rule-cashpoint-unset
    intent: Remove a card's cashpoint limit
    question: How do I remove a cashpoint limit from a card?
  phrasing_ops: 12
  slug: soldo-card-rules-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Card Rules Presets API from Soldo — 3 operation(s) for card rules presets.
  name: Soldo Card Rules Presets API
  phrasing_intents:
  - id: card-rule-preset-get
    intent: Get a card rule preset
    question: What rules does a saved card rule preset contain?
  - id: card-rule-preset-delete
    intent: Delete a card rule preset
    question: How do I delete a card rule preset?
  - id: card-rule-preset-search
    intent: Search card rule presets
    question: Which card rule presets are set up for a given currency?
  - id: card-rule-preset-set
    intent: Apply a card rule preset to a card
    question: How do I apply a saved preset of rules to a card?
  - id: card-rule-preset-unset
    intent: Remove a card rule preset from a card
    question: How do I take a preset off a card?
  phrasing_ops: 5
  slug: soldo-card-rules-presets-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Cards API from Soldo — 3 operation(s) for cards.
  name: Soldo Cards API
  phrasing_intents:
  - id: card-search
    intent: Search employee cards
    question: Which cards are still active?
  - id: card-add
    intent: Issue a new card
    question: How do I issue a new card to an employee?
  - id: card-get
    intent: Get a card
    question: What is the status of a specific card?
  - id: card-update
    intent: Update a card's assignees or vehicle
    question: How do I assign a vehicle to an existing card?
  - id: card-delete
    intent: Delete a card
    question: How do I cancel a card?
  - id: card-wallet-switch
    intent: Move a card to another wallet
    question: How do I move a card to a different wallet?
  phrasing_ops: 6
  slug: soldo-cards-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Company API from Soldo — 1 operation(s) for company.
  name: Soldo Company API
  phrasing_intents:
  - id: company-get
    intent: Get my company's details
    question: What is my company's name, address and currency?
  phrasing_ops: 1
  slug: soldo-company-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Contacts API from Soldo — 2 operation(s) for contacts.
  name: Soldo Contacts API
  phrasing_intents:
  - id: contact-search
    intent: Search contacts
    question: How do I find a vendor contact by name?
  - id: contact-add
    intent: Add a contact
    question: How do I add a new vendor contact with bank details?
  - id: contact-get
    intent: Get a contact
    question: How do I look up one contact by ID?
  - id: contact-update
    intent: Update a contact
    question: How do I change a vendor contact's bank details?
  - id: contact-delete
    intent: Delete a contact
    question: How do I remove a vendor contact?
  phrasing_ops: 5
  slug: soldo-contacts-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Documents API from Soldo — 4 operation(s) for documents.
  name: Soldo Documents API
  phrasing_intents:
  - id: document-upload-confirm
    intent: Confirm a document upload
    question: How do I confirm a file upload after I have the temporary upload URL?
  - id: document-get
    intent: Get a document
    question: How do I fetch one uploaded document by its ID?
  - id: document-delete
    intent: Delete a document
    question: How do I delete a document from the repository?
  - id: document-upload
    intent: Get a temporary URL to upload a document
    question: What's the first step to upload a document?
  - id: document-search
    intent: Search stored documents
    question: Which documents are stored in the repository?
  phrasing_ops: 5
  slug: soldo-documents-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Expense Categories API from Soldo — 2 operation(s) for expense categories.
  name: Soldo Expense Categories API
  phrasing_intents:
  - id: expense-category-add
    intent: Add an expense category
    question: How do I add a new expense category for categorising transactions?
  - id: expense-category-get
    intent: Get an expense category
    question: What is the code and tax rate of a given expense category?
  - id: expense-category-update
    intent: Update an expense category
    question: How do I change the tax rate on an existing expense category?
  - id: expense-category-delete
    intent: Delete an expense category
    question: How do I remove an expense category I no longer use?
  phrasing_ops: 4
  slug: soldo-expense-categories-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Expense Policies API from Soldo — 4 operation(s) for expense policies.
  name: Soldo Expense Policies API
  phrasing_intents:
  - id: expense-policy-assignees-get
    intent: List users assigned to an expense policy
    question: Which employees currently have a given expense policy assigned?
  - id: expense-policy-assignees-add
    intent: Assign an expense policy to users
    question: How do I give a user an expense policy?
  - id: expense-policy-assignees-remove
    intent: Unassign an expense policy from users
    question: How do I take an expense policy away from specific users?
  - id: expense-policy-get
    intent: Get an expense policy
    question: What are the details of a specific expense policy?
  - id: expense-policy-assignees-remove-any
    intent: Unassign any policy from users
    question: How do I remove the currently assigned policy from users without naming the policy?
  - id: expense-policy-search
    intent: Search expense policies
    question: Which expense policies exist for a given department?
  phrasing_ops: 6
  slug: soldo-expense-policies-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Expense Reports API from Soldo — 3 operation(s) for expense reports.
  name: Soldo Expense Reports API
  phrasing_intents:
  - id: expense-report-get
    intent: Get an expense report
    question: Can I fetch one expense report by its ID?
  - id: expense-report-update
    intent: Approve or reject an expense report
    question: How do I approve an expense report?
  - id: expense-report-delete
    intent: Delete an expense report
    question: Can I delete an expense report?
  - id: expense-report-download
    intent: Download an expense report
    question: Can I download an expense report as a PDF?
  - id: expense-report-search
    intent: Search expense reports
    question: Which expense reports were submitted by a given user?
  phrasing_ops: 5
  slug: soldo-expense-reports-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Expense Review Configuration API from Soldo — 1 operation(s) for expense review configuration.
  name: Soldo Expense Review Configuration API
  phrasing_intents:
  - id: expense-review-configuration-get
    intent: Get the expense review configuration
    question: What date do expense reviews start from?
  - id: expense-review-configuration-update
    intent: Update the expense review configuration
    question: How do I turn on expense review for new transactions?
  - id: expense-review-configuration-add
    intent: Add an expense review configuration
    question: How do I set up expense review for a date range?
  phrasing_ops: 3
  slug: soldo-expense-review-configuration-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Expense Review Processes API from Soldo — 5 operation(s) for expense review processes.
  name: Soldo Expense Review Processes API
  phrasing_intents:
  - id: expense-review-processes-search
    intent: Search expense review processes
    question: Which expense review processes are set up for transactions?
  - id: expense-review-process-add
    intent: Add an expense review process
    question: How do I create a new review process for transactions?
  - id: expense-review-process-priority-change
    intent: Change the priority of review processes
    question: Can I change the order in which review processes are evaluated?
  - id: expense-review-process-get
    intent: Get an expense review process
    question: What conditions and steps does a specific review process have?
  - id: expense-review-process-update
    intent: Update an expense review process
    question: Can I change the conditions or steps of an existing review process?
  - id: expense-review-process-delete
    intent: Delete an expense review process
    question: How do I remove a review process I no longer use?
  - id: expense-review-process-recalculate
    intent: Recalculate which review process a transaction belongs to
    question: Can I reassign transactions to a review process after I change the process?
  - id: expense-review-process-status-update
    intent: Activate or deactivate a review process
    question: Can I pause a review process without deleting it?
  phrasing_ops: 8
  slug: soldo-expense-review-processes-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Expense Reviews API from Soldo — 7 operation(s) for expense reviews.
  name: Soldo Expense Reviews API
  phrasing_intents:
  - id: expense-review-get
    intent: Get one user's expense review
    question: What is the status of a single employee's expense review?
  - id: expense-review-reminder
    intent: Remind a user to review expenses
    question: How do I remind an employee to review their pending expenses?
  - id: expense-review-export
    intent: Export a user's expense review
    question: Can I export an employee's expense review as a file?
  - id: expense-review-search
    intent: Find users with pending expense reviews
    question: Which employees have pending expense reviews?
  - id: expense-review-update-type
    intent: Change an expense review type
    question: How do I change the type of an expense review?
  - id: expense-review-request-info
    intent: Ask an employee for more info on an expense
    question: How do I ask an employee to clarify an expense?
  - id: expense-review-update-status
    intent: Approve or reject an expense review
    question: How do I approve or reject an employee's expense review?
  phrasing_ops: 7
  slug: soldo-expense-reviews-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Groups API from Soldo — 3 operation(s) for groups.
  name: Soldo Groups API
  phrasing_intents:
  - id: group-search
    intent: Search groups
    question: Which groups exist in my account?
  - id: group-add
    intent: Create a group
    question: How do I create a new group?
  - id: group-resource-add
    intent: Add a resource to a group
    question: How do I add a user or card to a group?
  - id: group-resource-remove
    intent: Remove a resource from a group
    question: How do I remove a user from a group?
  - id: group-get
    intent: Get a group
    question: What are the details of one group?
  - id: group-update
    intent: Update a group
    question: How do I rename a group?
  - id: group-delete
    intent: Delete a group
    question: How do I delete a group?
  phrasing_ops: 7
  slug: soldo-groups-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Lists API from Soldo — 2 operation(s) for lists.
  name: Soldo Lists API
  phrasing_intents:
  - id: list-search
    intent: Search lists
    question: How do I find a list by name?
  - id: list-add
    intent: Create a list
    question: How do I create a new list for tagging transactions?
  - id: list-get
    intent: Get a list
    question: What are the settings of one list?
  - id: list-update
    intent: Update a list
    question: How do I make an existing list required or visible?
  - id: list-delete
    intent: Delete a list
    question: How do I delete a list?
  phrasing_ops: 5
  slug: soldo-lists-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Online Ads API from Soldo — 4 operation(s) for online ads.
  name: Soldo Online Ads API
  phrasing_intents:
  - id: online-ads-get
    intent: Get an online ad
    question: What platform and status is a given online ad on?
  - id: online-ads-update
    intent: Rename or reassign an online ad
    question: Can I rename an online ad or change its wallet?
  - id: online-ads-activate
    intent: Activate an online ad
    question: How do I activate an online ad so it can start spending?
  - id: online-ads-delete
    intent: Delete an online ad
    question: Can I delete an online ad I no longer need?
  - id: online-ads-assignees-add
    intent: Add assignees to an online ad
    question: How do I add more people to an online ad?
  - id: online-ads-search
    intent: Search online ads
    question: Which online ads are running on a given platform?
  - id: online-ads-add
    intent: Create an online ad
    question: How do I create a new online ad for a platform?
  - id: online-ads-assignees-remove
    intent: Remove assignees from an online ad
    question: Can I take people off an online ad?
  phrasing_ops: 8
  slug: soldo-online-ads-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Orders API from Soldo — 2 operation(s) for orders.
  name: Soldo Orders API
  phrasing_intents:
  - id: order-get
    intent: Get a purchase order
    question: What does a specific purchase order contain?
  - id: order-delete
    intent: Delete a purchase order
    question: Can I delete a purchase order that failed or is still placed?
  - id: order-search
    intent: Search purchase orders
    question: Which purchase orders were placed in a date range?
  phrasing_ops: 3
  slug: soldo-orders-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Out of Office API from Soldo — 2 operation(s) for out of office.
  name: Soldo Out of Office API
  phrasing_intents:
  - id: out-of-office-search
    intent: Search out-of-office coverage
    question: Who is out of office and who is covering them?
  - id: out-of-office-add
    intent: Add an out-of-office coverage
    question: How do I cover someone's emails while they're away?
  - id: out-of-office-get
    intent: Get an out-of-office coverage
    question: What are the dates and delegate of a specific out-of-office entry?
  - id: out-of-office-update
    intent: Update an out-of-office coverage
    question: Can I change the delegate on an existing out-of-office entry?
  - id: out-of-office-delete
    intent: Delete an out-of-office coverage
    question: How do I remove an out-of-office coverage?
  phrasing_ops: 5
  slug: soldo-out-of-office-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Permissions API from Soldo — 1 operation(s) for permissions.
  name: Soldo Permissions API
  phrasing_intents:
  - id: roles-list
    intent: List user roles
    question: What roles can users have in a Soldo business?
  phrasing_ops: 1
  slug: soldo-permissions-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Pre-approved Spend API from Soldo — 3 operation(s) for pre-approved spend.
  name: Soldo Pre-approved Spend API
  phrasing_intents:
  - id: pre-approved-spend-search
    intent: Search pre-approved spend purchases
    question: How do I find pre-approved spend purchases made in a date range?
  - id: pre-approved-spend-add
    intent: Add a pre-approved spend purchase
    question: How do I set up a pre-approved spend limit for a project?
  - id: pre-approved-spend-get
    intent: Get a pre-approved spend purchase
    question: What are the details of one pre-approved spend purchase?
  - id: pre-approved-spend-update
    intent: Update a pre-approved spend purchase
    question: How do I raise the amount of an existing pre-approved spend purchase?
  - id: pre-approved-spend-delete
    intent: Delete a pre-approved spend purchase
    question: How do I cancel a pre-approved spend purchase?
  - id: pre-approved-spend-redeem
    intent: Redeem a pre-approved spend purchase
    question: How do I redeem a pre-approved spend purchase?
  phrasing_ops: 6
  slug: soldo-pre-approved-spend-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Refueling Transactions API from Soldo — 2 operation(s) for refueling transactions.
  name: Soldo Refueling Transactions API
  phrasing_intents:
  - id: refueling-get
    intent: Get a refueling transaction
    question: Is there a way to look up the details of one specific refueling transaction?
  - id: refueling-update
    intent: Update a refueling transaction
    question: Can I correct the fuel quantity or unit price on a refueling transaction?
  - id: refueling-search
    intent: Search refueling transactions
    question: Which fuel purchases were made in a given country?
  phrasing_ops: 3
  slug: soldo-refueling-transactions-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Requests API from Soldo — 4 operation(s) for requests.
  name: Soldo Requests API
  phrasing_intents:
  - id: request-search
    intent: Search expense requests
    question: Which expense requests are still pending approval?
  - id: request-add
    intent: Submit an expense request
    question: How do I submit a new expense request for a trip or goods?
  - id: request-approve
    intent: Approve an expense request
    question: How do I approve a pending expense request?
  - id: request-decline
    intent: Decline an expense request
    question: How do I decline an expense request?
  - id: request-get
    intent: Get an expense request
    question: What are the details of one expense request?
  - id: request-update
    intent: Update an expense request
    question: Can I edit an expense request after it's submitted?
  - id: request-delete
    intent: Delete an expense request
    question: How do I remove an expense request?
  phrasing_ops: 7
  slug: soldo-requests-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Resource Sets API from Soldo — 2 operation(s) for resource sets.
  name: Soldo Resource Sets API
  phrasing_intents:
  - id: resource-set-search
    intent: Search resource sets
    question: How do I find a resource set by name?
  - id: resource-set-add
    intent: Create a resource set
    question: How do I create a new resource set?
  - id: resource-set-get
    intent: Get a resource set
    question: How do I look up one resource set by ID?
  - id: resource-set-update
    intent: Update a resource set
    question: How do I change the configuration of an existing resource set?
  - id: resource-set-delete
    intent: Delete a resource set
    question: How do I delete a resource set?
  phrasing_ops: 5
  slug: soldo-resource-sets-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Statements API from Soldo — 2 operation(s) for statements.
  name: Soldo Statements API
  phrasing_intents:
  - id: statement-download
    intent: Get a presigned URL to download a statement
    question: How do I get a download link for my statement in a given month?
  - id: statement-search
    intent: Find statements available for download
    question: Which statements are available to download for a given year and currency?
  phrasing_ops: 2
  slug: soldo-statements-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Subscriptions API from Soldo — 4 operation(s) for subscriptions.
  name: Soldo Subscriptions API
  phrasing_intents:
  - id: subscription-get
    intent: Get a subscription
    question: What are the details of one subscription?
  - id: subscription-update
    intent: Update a subscription
    question: Can I change the name or payment frequency of a subscription?
  - id: subscription-activate
    intent: Activate a subscription
    question: How do I activate a subscription?
  - id: subscription-delete
    intent: Delete a subscription
    question: Can I delete a subscription?
  - id: subscription-assignees-add
    intent: Add assignees to a subscription
    question: Can I add more people to a subscription?
  - id: subscription-search
    intent: Search subscriptions
    question: Which subscriptions are assigned to a given user?
  - id: subscription-add
    intent: Create a subscription
    question: How do I create a subscription for a wallet?
  - id: subscription-assignees-remove
    intent: Remove assignees from a subscription
    question: Can I take someone off a subscription?
  phrasing_ops: 8
  slug: soldo-subscriptions-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Tags API from Soldo — 3 operation(s) for tags.
  name: Soldo Tags API
  phrasing_intents:
  - id: tag-search
    intent: Search tags in a dictionary list
    question: How do I find tags in a dictionary list by name or code?
  - id: tag-add
    intent: Add a tag to a dictionary list
    question: How do I add a new tag to a dictionary list?
  - id: tags-update-bulk
    intent: Update tags in a dictionary list in bulk
    question: Can I update many tags in a dictionary list at once?
  - id: tags-add-bulk
    intent: Add tags to a dictionary list in bulk
    question: How do I add many new tags to a dictionary list at once?
  - id: tag-get
    intent: Get a tag from a dictionary list
    question: How do I look up one tag in a dictionary list by its ID?
  - id: tag-update
    intent: Update a tag in a dictionary list
    question: How do I rename or hide a tag in a dictionary list?
  - id: tag-delete
    intent: Delete a tag from a dictionary list
    question: How do I remove a tag from a dictionary list?
  phrasing_ops: 7
  slug: soldo-tags-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Transaction Attachments API from Soldo — 2 operation(s) for transaction attachments.
  name: Soldo Transaction Attachments API
  phrasing_intents:
  - id: transaction-attachment-get
    intent: Get a transaction attachment
    question: How do I download an attachment already attached to a transaction?
  - id: transaction-attachment-metadata-update
    intent: Update a transaction attachment's metadata
    question: Can I change the type or read-only flag of an existing transaction attachment?
  - id: transaction-attachment-upload-confirm
    intent: Confirm a transaction attachment upload
    question: After uploading a file to a temporary URL, how do I confirm it's attached to a transaction?
  - id: transaction-attachment-delete
    intent: Delete a transaction attachment
    question: How do I remove an attachment from a transaction?
  - id: transaction-attachment-search
    intent: List attachments on a transaction
    question: Which receipts or documents are attached to a transaction?
  - id: transaction-attachment-upload
    intent: Upload a file to a transaction
    question: How do I attach a receipt to a transaction?
  phrasing_ops: 6
  slug: soldo-transaction-attachments-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Transaction Custom Export API from Soldo — 4 operation(s) for transaction custom export.
  name: Soldo Transaction Custom Export API
  phrasing_intents:
  - id: transaction-export-add
    intent: Add transactions to a custom export
    question: How do I add a batch of transactions to a custom export?
  - id: transaction-export-remove
    intent: Remove transactions from a custom export
    question: How do I remove transactions from a custom export?
  - id: transaction-export-get
    intent: Retrieve custom exports for transactions
    question: How do I check which custom exports exist for a list of transactions?
  - id: transaction-export-search
    intent: Search custom exports
    question: Which transactions have been added to custom exports for a product?
  phrasing_ops: 4
  slug: soldo-transaction-custom-export-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Transaction Expense Category API from Soldo — 2 operation(s) for transaction expense category.
  name: Soldo Transaction Expense Category API
  phrasing_intents:
  - id: transaction-expense-category-unset
    intent: Remove an expense category from a transaction
    question: How do I take the expense category off a transaction?
  - id: transaction-expense-category-set
    intent: Assign an expense category to a transaction
    question: How do I tag a transaction with an expense category?
  phrasing_ops: 2
  slug: soldo-transaction-expense-category-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Transaction Metadata API from Soldo — 2 operation(s) for transaction metadata.
  name: Soldo Transaction Metadata API
  phrasing_intents:
  - id: transaction-metadata-get
    intent: Get a transaction's metadata
    question: How do I read one piece of metadata attached to a transaction?
  - id: transaction-metadata-update
    intent: Update a transaction's metadata
    question: How do I change an existing metadata value on a transaction?
  - id: transaction-metadata-add
    intent: Add metadata to a transaction
    question: How do I attach new metadata to a transaction?
  - id: transaction-metadata-delete
    intent: Delete a transaction's metadata
    question: How do I remove metadata from a transaction?
  - id: transaction-metadata-search
    intent: List a transaction's metadata
    question: Which metadata keys are attached to a transaction?
  phrasing_ops: 5
  slug: soldo-transaction-metadata-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Transaction Split API from Soldo — 1 operation(s) for transaction split.
  name: Soldo Transaction Split API
  phrasing_intents:
  - id: transaction-split-update
    intent: Update a transaction split
    question: How do I change how a split transaction is divided?
  - id: transaction-split-create
    intent: Split a transaction
    question: How do I split a single transaction into several split transactions?
  - id: transaction-split-delete
    intent: Delete a transaction split
    question: How do I remove the split from a transaction and go back to one charge?
  phrasing_ops: 3
  slug: soldo-transaction-split-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Transaction Tags API from Soldo — 1 operation(s) for transaction tags.
  name: Soldo Transaction Tags API
  phrasing_intents:
  - id: transaction-tag-add
    intent: Tag a transaction with a tag
    question: How do I tag a transaction with a tag?
  - id: transaction-tag-remove
    intent: Remove a tag from a transaction
    question: How do I remove a tag from a transaction?
  phrasing_ops: 2
  slug: soldo-transaction-tags-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Transaction VAT Rate API from Soldo — 1 operation(s) for transaction vat rate.
  name: Soldo Transaction VAT Rate API
  phrasing_intents:
  - id: transaction-tax-rate-unset
    intent: Remove the VAT rate from a transaction
    question: How do I clear the VAT rate on a transaction?
  phrasing_ops: 1
  slug: soldo-transaction-vat-rate-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Transactions API from Soldo — 7 operation(s) for transactions.
  name: Soldo Transactions API
  phrasing_intents:
  - id: mileage-reimbursement-transaction-create
    intent: Record a mileage reimbursement
    question: How do I log a driver's mileage reimbursement?
  - id: out-of-platform-transaction-create
    intent: Record an out-of-platform transaction
    question: How do I record a receipt a cardholder paid for out of the card?
  - id: mileage-reimbursement-transaction-get
    intent: Get a mileage reimbursement
    question: What mileage did a driver reimburse?
  - id: mileage-reimbursement-transaction-update
    intent: Update a mileage reimbursement
    question: Can I correct the date or mileage on a mileage reimbursement?
  - id: mileage-reimbursement-transaction-delete
    intent: Delete a mileage reimbursement
    question: How do I remove a driver's mileage reimbursement?
  - id: out-of-platform-transaction-get
    intent: Get an out-of-platform transaction
    question: What details are on an out-of-platform transaction?
  - id: out-of-platform-transaction-update
    intent: Update an out-of-platform transaction
    question: Can I change the merchant name or amount on an out-of-platform transaction?
  - id: out-of-platform-transaction-delete
    intent: Delete an out-of-platform transaction
    question: How do I remove an out-of-platform transaction?
  phrasing_ops: 12
  slug: soldo-transactions-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The User Roles API from Soldo — 3 operation(s) for user roles.
  name: Soldo User Roles API
  phrasing_intents:
  - id: user-role-set
    intent: Assign a role to an employee
    question: How do I give a manager role to an employee?
  - id: user-role-get
    intent: List roles assigned to an employee
    question: Which roles does a given employee hold?
  - id: user-role-unset
    intent: Remove a role from an employee
    question: How do I take a role away from an employee?
  phrasing_ops: 3
  slug: soldo-user-roles-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Users API from Soldo — 5 operation(s) for users.
  name: Soldo Users API
  phrasing_intents:
  - id: user-create
    intent: Add an employee to the business
    question: How do I add a new employee to the business?
  - id: user-get
    intent: Get an employee's profile
    question: What job title and email does a particular employee have?
  - id: user-update
    intent: Update an employee's profile
    question: How do I change an employee's job title or email?
  - id: user-delete
    intent: Delete an employee
    question: How do I remove an employee from the business?
  - id: user-search
    intent: Find employees by criteria
    question: Which employees work in a particular department?
  - id: user-access-modes-get
    intent: Get an employee's access modes
    question: Which access modes are enabled for an employee?
  - id: user-access-modes-update
    intent: Set an employee's access modes
    question: How do I give an employee mobile and web access?
  - id: user-status-update
    intent: Activate or deactivate an employee
    question: How do I deactivate an employee?
  phrasing_ops: 8
  slug: soldo-users-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The VAT Rates API from Soldo — 2 operation(s) for vat rates.
  name: Soldo VAT Rates API
  phrasing_intents:
  - id: vat-rate-search
    intent: Search VAT rates
    question: What VAT rates are set up for my business?
  - id: vat-rate-add
    intent: Add a VAT rate
    question: How do I add a new VAT rate for my business?
  - id: vat-rate-get
    intent: Get a VAT rate
    question: What percentage and code does a specific VAT rate have?
  - id: vat-rate-update
    intent: Update a VAT rate
    question: How do I change the percentage of an existing VAT rate?
  - id: vat-rate-delete
    intent: Delete a VAT rate
    question: How do I remove a VAT rate I no longer charge?
  phrasing_ops: 5
  slug: soldo-vat-rates-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Vehicles API from Soldo — 2 operation(s) for vehicles.
  name: Soldo Vehicles API
  phrasing_intents:
  - id: vehicle-search
    intent: Search company cars
    question: Which company cars have a number plate matching a word?
  - id: vehicle-add
    intent: Add a company car
    question: How do I add a company car with its number plate and fuel type?
  - id: vehicle-get
    intent: Get a company car
    question: What are the details of one company car?
  - id: vehicle-update
    intent: Update a company car
    question: How do I change the fuel type or reimbursement rate of a company car?
  - id: vehicle-delete
    intent: Delete a company car
    question: How do I remove a company car from the fleet?
  phrasing_ops: 5
  slug: soldo-vehicles-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Wallets API from Soldo — 4 operation(s) for wallets.
  name: Soldo Wallets API
  phrasing_intents:
  - id: wallet-search
    intent: Search company wallets
    question: Which company wallets exist for a given group?
  - id: wallet-add
    intent: Create a company wallet (deprecated)
    question: Can I still create a company wallet with the older add endpoint?
  - id: wallet-create
    intent: Create a company wallet
    question: How do I create a company wallet with a description?
  - id: wallet-internal-transfer
    intent: Transfer money between wallets
    question: Can I move money from one wallet to another in my account?
  - id: wallet-get
    intent: Get a wallet
    question: What are the details of one company wallet?
  - id: wallet-update
    intent: Update a company wallet
    question: Can I rename or relabel a company wallet?
  - id: wallet-delete
    intent: Delete a wallet
    question: Can I delete a company wallet?
  phrasing_ops: 7
  slug: soldo-wallets-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Webhook Subscriptions API from Soldo — 3 operation(s) for webhook subscriptions.
  name: Soldo Webhook Subscriptions API
  phrasing_intents:
  - id: webhook-subscription-search
    intent: Search webhook subscriptions
    question: Which webhook subscriptions are set up for a given URL?
  - id: webhook-subscription-add
    intent: Add a webhook subscription
    question: How do I start receiving webhook notifications for events like card issues?
  - id: webhook-subscription-update
    intent: Update a webhook subscription
    question: Can I change the URL or events on an existing webhook subscription?
  - id: webhook-subscription-delete
    intent: Delete a webhook subscription
    question: How do I stop webhook notifications by removing a subscription?
  - id: webhook-subscription-get
    intent: Get a webhook subscription
    question: What URL and events does a specific webhook subscription use?
  phrasing_ops: 5
  slug: soldo-webhook-subscriptions-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Workflows API from Soldo — 3 operation(s) for workflows.
  name: Soldo Workflows API
  phrasing_intents:
  - id: workflow-search
    intent: Search approval workflows
    question: Which approval workflows are set up in my Soldo account?
  - id: workflow-add
    intent: Add an approval workflow
    question: How do I create a new approval workflow for my account?
  - id: workflow-get
    intent: Get an approval workflow
    question: What steps and reviewers are in a specific workflow?
  - id: workflow-update
    intent: Update an approval workflow
    question: Can I change the steps of an existing workflow?
  - id: workflow-delete
    intent: Delete an approval workflow
    question: How do I remove a workflow I no longer use?
  - id: workflow-status-update
    intent: Activate or deactivate a workflow
    question: Can I deactivate a workflow without deleting it?
  phrasing_ops: 6
  slug: soldo-workflows-api
- baseURL: https://api.soldo.com/business/v2
  baseurl_source: declared
  description: The Webhooks API from Soldo — 0 operation(s) for webhooks.
  name: Soldo Webhooks API
  slug: soldo-webhooks-api
artifact_total: 105
asyncapis:
- description: ''
  name: Soldo Webhooks
  slug: soldo-webhooks
collections:
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification API
  slug: open-soldo-accounting-classification-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Addresses API
  slug: open-soldo-addresses-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Authentication API
  slug: open-soldo-authentication-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Auto-Transfer Presets API
  slug: open-soldo-auto-transfer-presets-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Autotags API
  slug: open-soldo-autotags-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Business Trips API
  slug: open-soldo-business-trips-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Card Rules API
  slug: open-soldo-card-rules-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Card Rules Presets API
  slug: open-soldo-card-rules-presets-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Cards API
  slug: open-soldo-cards-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Company API
  slug: open-soldo-company-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Contacts API
  slug: open-soldo-contacts-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Documents API
  slug: open-soldo-documents-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Expense Categories API
  slug: open-soldo-expense-categories-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Expense Policies API
  slug: open-soldo-expense-policies-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Expense Reports API
  slug: open-soldo-expense-reports-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Groups API
  slug: open-soldo-groups-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Lists API
  slug: open-soldo-lists-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Online Ads API
  slug: open-soldo-online-ads-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Orders API
  slug: open-soldo-orders-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Out of Office API
  slug: open-soldo-out-of-office-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Permissions API
  slug: open-soldo-permissions-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Pre-approved Spend API
  slug: open-soldo-pre-approved-spend-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Refueling Transactions API
  slug: open-soldo-refueling-transactions-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Requests API
  slug: open-soldo-requests-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Resource Sets API
  slug: open-soldo-resource-sets-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Statements API
  slug: open-soldo-statements-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Subscriptions API
  slug: open-soldo-subscriptions-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Tags API
  slug: open-soldo-tags-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Transaction Attachments API
  slug: open-soldo-transaction-attachments-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Transaction Custom Export API
  slug: open-soldo-transaction-custom-export-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Transaction Expense Category API
  slug: open-soldo-transaction-expense-category-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Transaction Metadata API
  slug: open-soldo-transaction-metadata-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Transaction Split API
  slug: open-soldo-transaction-split-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Transaction Tags API
  slug: open-soldo-transaction-tags-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Transaction VAT Rate API
  slug: open-soldo-transaction-vat-rate-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Transactions API
  slug: open-soldo-transactions-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification User Roles API
  slug: open-soldo-user-roles-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Users API
  slug: open-soldo-users-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification VAT Rates API
  slug: open-soldo-vat-rates-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Vehicles API
  slug: open-soldo-vehicles-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Wallets API
  slug: open-soldo-wallets-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Webhook Subscriptions API
  slug: open-soldo-webhook-subscriptions-api
- collection_type: open
  name: Soldo Business API v2.0 Accounting Classification Workflows API
  slug: open-soldo-workflows-api
common:
- group: operate
  href: https://artifacts.apis.io/soldo/rate-limits/soldo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/soldo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/soldo/plans/soldo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/soldo-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/soldo/capabilities/soldo-capability-edges.yml
  title: Soldo Business Capability Map
  type: CapabilityMap
  url: capabilities/soldo-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.soldo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.soldo.com/docs/discover
- group: docs
  title: ''
  type: APIReference
  url: https://developer.soldo.com/reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.soldo.com/docs/api-set-up
- group: auth
  href: https://artifacts.apis.io/soldo/authentication/soldo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/soldo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/soldo/scopes/soldo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/soldo-scopes.yml
- group: design
  href: https://artifacts.apis.io/soldo/conventions/soldo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/soldo-conventions.yml
- group: design
  href: https://artifacts.apis.io/soldo/errors/soldo-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/soldo-error-codes.yml
- group: design
  href: https://artifacts.apis.io/soldo/lifecycle/soldo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/soldo-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://soldo.statuspage.io
- group: start
  href: https://artifacts.apis.io/soldo/sandbox/soldo-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/soldo-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/soldo/changelog/soldo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/soldo-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.soldo.com/changelog
- group: design
  href: https://artifacts.apis.io/soldo/conformance/soldo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/soldo-conformance.yml
- group: design
  href: https://artifacts.apis.io/soldo/data-model/soldo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/soldo-data-model.yml
- group: design
  href: https://artifacts.apis.io/soldo/asyncapi/soldo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/soldo-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/soldo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/soldo/agentic-access/soldo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/soldo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/soldo/security/soldo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soldo-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/soldo/mcp/soldo-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/soldo-mcp.yml
- group: other
  href: https://artifacts.apis.io/soldo/overlays/soldo-business-api-v20-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/soldo-business-api-v20-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/soldo/llms/soldo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/soldo-llms.txt
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.soldo.com/
- group: company
  title: ''
  type: Blog
  url: https://www.soldo.com/en-gb/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.soldo.com/en-gb/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.soldo.com/en-gb/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.soldo.com/en-gb/privacy-policies/
- group: company
  title: ''
  type: Website
  url: https://www.soldo.com
- group: other
  href: https://artifacts.apis.io/soldo/privacy/soldo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/soldo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/soldo/eligibility/soldo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/soldo-eligibility.yml
created: '2026-07-17'
description: Soldo is a pan-European spend management and prepaid business card platform that pairs Mastercard company cards with software for budgeting, expense tracking, and accounting reconciliation. The Soldo Business API (v2.0, OpenAPI 3.1) lets businesses programmatically issue and control cards, manage wallets and internal transfers, read and reconcile transactions, run expense reports and reviews, manage users, groups and roles, handle documents and receipts, and subscribe to 81 webhook event types. Authentication is OAuth 2.0 Client Credentials, with request-signed "advanced authentication" (SHA512withRSA fingerprints) layered on top for money movement and sensitive changes. Soldo also operates a separate PSD2 / Open Banking API.
finops:
- has_sources: true
  method: derived
  name: Soldo Finops
  primary_unit: subscription
  service_category: ''
  slug: soldo-finops
  template: false
image: https://www.soldo.com/wp-content/uploads/2023/11/home-page-soldo-hero-small.webp
layout: provider
modified: '2026-07-21'
name: Soldo
nav: Providers
network: true
overview: 'Soldo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 47 APIs, including Accounting Classification API, Addresses API, Authentication API, and 44 more. Tagged areas include Company, Consumer, Fintech, Financial Services, and Spend Management.


  The Soldo catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Soldo''s developer surface includes documentation, API reference, getting-started guide, authentication, sandbox, changelog, engineering blog, and 26 more developer resources.'
plans:
- name: Soldo Plans Pricing
  plan_count: 3
  slug: soldo-plans-pricing
- name: Soldo Price Estimates
  plan_count: 0
  slug: soldo-price-estimates
random_paper: 25
rate_limits:
- limit_count: 2
  name: Soldo Rate Limits
  slug: soldo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Soldo API Rules
  rule_count: 57
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 15
  slug: soldo-rules
scopes:
- name: Soldo Scopes
  scope_count: 59
  slug: soldo-scopes
  summary_line: 59 scopes · clientCredentials
score:
  band: strong
  composite: 58.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 19.5
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.59
  coverage:
    artifact_dirs: 37
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 65.4
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 54.8
  previous_composite: 58.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 47
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: psd2
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/soldo/soldo-2026-08-17T081954.png
security:
- kind: authentication
  name: Soldo Authentication
  slug: soldo-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Soldo Domain Security
  slug: soldo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: Authenticate with the Soldo Business API
  slug: soldo-authenticate
  url: https://artifacts.apis.io/soldo/skills/soldo-authenticate.md
- name: Move funds between Soldo wallets
  slug: soldo-fund-wallet-transfer
  url: https://artifacts.apis.io/soldo/skills/soldo-fund-wallet-transfer.md
- name: Issue and control a Soldo card
  slug: soldo-issue-and-control-card
  url: https://artifacts.apis.io/soldo/skills/soldo-issue-and-control-card.md
- name: Manage Soldo webhook subscriptions
  slug: soldo-manage-webhooks
  url: https://artifacts.apis.io/soldo/skills/soldo-manage-webhooks.md
- name: Reconcile Soldo transactions and attach receipts
  slug: soldo-reconcile-transactions
  url: https://artifacts.apis.io/soldo/skills/soldo-reconcile-transactions.md
slug: soldo
tags:
- Company
- Consumer
- Fintech
- Financial Services
- Spend Management
- Expense Management
- Business Cards
- Prepaid Cards
- Payments
- Banking
- Webhook
website: https://www.soldo.com
---
