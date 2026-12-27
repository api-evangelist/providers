---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: full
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
  score: 49.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 132
  human_in_the_loop: 1
  name: Increase Agentic Access
  operation_count: 238
  slug: increase-agentic-access
  summary_line: 238 operations · 132 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: Each account can have multiple account and routing numbers. We recommend that you use a set per vendor. This is similar to how you use different passwords for different websites. Account numbers can a
  name: Increase Account Numbers API
  phrasing_intents:
  - id: list_account_numbers
    intent: List account numbers
    question: Which account numbers have been issued to a given account?
  - id: create_an_account_number
    intent: Create an account number
    question: How do I issue a new account number to a customer?
  - id: retrieve_an_account_number
    intent: Get an account number
    question: What are the details of one account number?
  - id: update_an_account_number
    intent: Update an account number
    question: How do I rename an existing account number?
  phrasing_ops: 4
  slug: increase-account-numbers-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: Account Statements are generated monthly for every active Account. You can access the statement's data via the API or retrieve a PDF with its details via its associated File.
  name: Increase Account Statements API
  phrasing_intents:
  - id: list_account_statements
    intent: List account statements
    question: What transactions are on my account statement?
  - id: retrieve_an_account_statement
    intent: Get an account statement
    question: How do I view the transactions on a specific statement?
  phrasing_ops: 2
  slug: increase-account-statements-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: Account transfers move funds between your own accounts at Increase (accounting systems often refer to these as Book Transfers). Account Transfers are free and synchronous. Upon creation they create tw
  name: Increase Account Transfers API
  phrasing_intents:
  - id: list_account_transfers
    intent: List account transfers
    question: Which transfers have been sent between my accounts?
  - id: create_an_account_transfer
    intent: Transfer funds between accounts
    question: How do I move money from one account to another?
  - id: retrieve_an_account_transfer
    intent: Get an account transfer
    question: What is the status of a specific inter-account transfer?
  - id: approve_an_account_transfer
    intent: Approve a pending inter-account transfer
    question: How do I approve a transfer that is waiting for approval?
  - id: cancel_an_account_transfer
    intent: Cancel a pending inter-account transfer
    question: Can I cancel a transfer that is still waiting for approval?
  phrasing_ops: 5
  slug: increase-account-transfers-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: Accounts are your bank accounts with Increase. They store money, receive transfers, and send payments. They earn interest and have depository insurance.
  name: Increase Accounts API
  phrasing_intents:
  - id: list_accounts
    intent: List accounts
    question: Which accounts exist in my program?
  - id: create_an_account
    intent: Create an account
    question: How do I open a new account for a customer?
  - id: retrieve_an_account
    intent: Get an account
    question: What are the details of a specific account?
  - id: update_an_account
    intent: Rename or change an account's loan
    question: Can I rename an existing account?
  - id: retrieve_an_account_balance
    intent: Get an account's balance
    question: What is the current and available balance of an account?
  - id: close_an_account
    intent: Close an account
    question: How do I close an account?
  - id: get_intrafi_balance
    intent: Get an account's IntraFi balance
    question: How much money does an account have across its IntraFi sweep accounts?
  phrasing_ops: 7
  slug: increase-accounts-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: The Ach Prenotifications API from Increase — 2 operation(s) for ach prenotifications.
  name: Increase Ach Prenotifications API
  phrasing_intents:
  - id: list_ach_prenotifications
    intent: List ACH prenotifications
    question: Which ACH prenotifications have I sent?
  - id: create_an_ach_prenotification
    intent: Send an ACH prenotification
    question: How do I prenotify a bank account before sending an ACH payment?
  - id: retrieve_an_ach_prenotification
    intent: Get an ACH prenotification
    question: What details were included in one ACH prenotification?
  phrasing_ops: 3
  slug: increase-ach-prenotifications-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: The Ach Transfers API from Increase — 4 operation(s) for ach transfers.
  name: Increase Ach Transfers API
  phrasing_intents:
  - id: list_ach_transfers
    intent: List ACH transfers
    question: Which ACH transfers have I sent?
  - id: create_an_ach_transfer
    intent: Send an ACH transfer
    question: How do I send money to a bank account with ACH?
  - id: retrieve_an_ach_transfer
    intent: Get an ACH transfer
    question: What is the status of an ACH transfer?
  - id: approve_an_ach_transfer
    intent: Approve a pending ACH transfer
    question: How do I approve an ACH transfer that is waiting for approval?
  - id: cancel_a_pending_ach_transfer
    intent: Cancel a pending ACH transfer
    question: How do I cancel an ACH transfer before it settles?
  phrasing_ops: 5
  slug: increase-ach-transfers-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: If unauthorized activity occurs on a card, you can create a Card Dispute and we'll work with the card networks to return the funds if appropriate.
  name: Increase Card Disputes API
  phrasing_intents:
  - id: list_card_disputes
    intent: List card disputes
    question: Which card disputes have I opened?
  - id: create_a_card_dispute
    intent: Open a card dispute
    question: How do I dispute a card transaction?
  - id: retrieve_a_card_dispute
    intent: Get a card dispute
    question: What is the status of a card dispute?
  - id: submit_a_user_submission_for_a_card_dispute
    intent: Submit a user submission to a card dispute
    question: How do I submit evidence to a card dispute?
  - id: withdraw_a_card_dispute
    intent: Withdraw a card dispute
    question: How do I withdraw a card dispute I opened?
  - id: provide_a_provisional_credit_for_a_card_dispute
    intent: Give a provisional credit for a card dispute
    question: Can I credit the cardholder a provisional amount while a card dispute is open?
  - id: reverse_the_provisional_credit_for_a_card_dispute
    intent: Reverse a provisional credit for a card dispute
    question: How do I take back a provisional credit?
  phrasing_ops: 7
  slug: increase-card-disputes-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: Card Payments group together interactions related to a single card payment, such as an authorization and its corresponding settlement.
  name: Increase Card Payments API
  phrasing_intents:
  - id: list_card_payments
    intent: List card payments
    question: Which card payments have been made on a card?
  - id: retrieve_a_card_payment
    intent: Get a card payment
    question: What are the details of one card payment?
  phrasing_ops: 2
  slug: increase-card-payments-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: Additional information about a card purchase (e.g., settlement or refund), such as level 3 line item data.
  name: Increase Card Purchase Supplements API
  phrasing_intents:
  - id: list_card_purchase_supplements
    intent: List card purchase supplements
    question: Which card purchase supplements were added to a charge?
  - id: retrieve_a_card_purchase_supplement
    intent: Get a card purchase supplement
    question: What does a single card purchase supplement record contain?
  phrasing_ops: 2
  slug: increase-card-purchase-supplements-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: Card Push Transfers send funds to a recipient's payment card in real-time.
  name: Increase Card Push Transfers API
  phrasing_intents:
  - id: list_card_push_transfers
    intent: List card push transfers
    question: Which card push transfers have I sent?
  - id: create_a_card_push_transfer
    intent: Push funds to a card
    question: How do I push money to a cardholder's card?
  - id: retrieve_a_card_push_transfer
    intent: Get a card push transfer
    question: What status is a card push transfer in?
  - id: approve_a_card_push_transfer
    intent: Approve a pending card push transfer
    question: How do I approve a card push transfer that's waiting for approval?
  - id: cancel_a_pending_card_push_transfer
    intent: Cancel a pending card push transfer
    question: Can I cancel a card push transfer before it's approved?
  phrasing_ops: 5
  slug: increase-card-push-transfers-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: Card Tokens represent a tokenized card number that can be used for Card Push Transfers and Card Validations.
  name: Increase Card Tokens API
  phrasing_intents:
  - id: list_card_tokens
    intent: List card tokens
    question: Which card tokens have I created?
  - id: retrieve_a_card_token
    intent: Retrieve a card token
    question: What details are stored on a card token?
  - id: retrieve_the_capabilities_of_a_card_token
    intent: Check a card token's capabilities
    question: Can this card token be used for Card Push Transfers?
  phrasing_ops: 3
  slug: increase-card-tokens-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: Card Validations are used to validate a card and its cardholder before sending funds to or pulling funds from a card.
  name: Increase Card Validations API
  phrasing_intents:
  - id: list_card_validations
    intent: List card validations
    question: Which card validations have I run?
  - id: create_a_card_validation
    intent: Validate a card
    question: How do I confirm a cardholder's card is valid?
  - id: retrieve_a_card_validation
    intent: Get a card validation
    question: What was the result of a card validation I ran?
  phrasing_ops: 3
  slug: increase-card-validations-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: 'Cards may operate on credit, debit, or prepaid BINs. They’ll immediately work for online purchases after you create them. All cards work on a good funds model, and maintain a maximum limit of 100% of '
  name: Increase Cards API
  phrasing_intents:
  - id: list_cards
    intent: List cards
    question: Which cards have I issued?
  - id: create_a_card
    intent: Issue a card
    question: How do I issue a card to a customer?
  - id: retrieve_a_card
    intent: Get a card
    question: What are the details of a card?
  - id: update_a_card
    intent: Update a card
    question: Can I change the billing address on a card?
  - id: create_a_card_details_iframe
    intent: Create a card details iframe
    question: How do I embed a card's details in a browser iframe?
  - id: retrieve_sensitive_details_for_a_card
    intent: Get a card's sensitive details
    question: Where do I get a card's primary account number and PIN?
  - id: update_a_cards_pin
    intent: Set a card's PIN
    question: How do I set a PIN for a card?
  - id: create_a_card_details_token
    intent: Create a card details token
    question: How do I securely render a card's details in a browser?
  phrasing_ops: 9
  slug: increase-cards-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: Check Deposits allow you to deposit images of paper checks into your account.
  name: Increase Check Deposits API
  phrasing_intents:
  - id: list_check_deposits
    intent: List check deposits
    question: Which checks have I deposited recently?
  - id: create_a_check_deposit
    intent: Deposit a check
    question: How do I deposit a check into an account?
  - id: retrieve_a_check_deposit
    intent: Get a check deposit
    question: What's the status of a check deposit I already submitted?
  phrasing_ops: 3
  slug: increase-check-deposits-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: Check Transfers move funds from your Increase account by mailing a physical check.
  name: Increase Check Transfers API
  phrasing_intents:
  - id: list_check_transfers
    intent: List check transfers
    question: Which check transfers have I sent?
  - id: create_a_check_transfer
    intent: Send a check transfer
    question: How do I send a check to a recipient?
  - id: retrieve_a_check_transfer
    intent: Get a check transfer
    question: What is the status of a check transfer?
  - id: approve_a_check_transfer
    intent: Approve a pending check transfer
    question: How do I approve a check transfer that is waiting for approval?
  - id: cancel_a_pending_check_transfer
    intent: Cancel a pending check transfer
    question: How do I cancel a check transfer that hasn't been approved yet?
  - id: stop_payment_on_a_check_transfer
    intent: Stop payment on a check transfer
    question: How do I stop a check transfer so it can't be cashed?
  phrasing_ops: 6
  slug: increase-check-transfers-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: Declined Transactions are refused additions and removals of money from your bank account. For example, Declined Transactions are caused when your Account has an insufficient balance or your Limits are
  name: Increase Declined Transactions API
  phrasing_intents:
  - id: list_declined_transactions
    intent: List declined transactions
    question: Which transactions were declined on my account?
  - id: retrieve_a_declined_transaction
    intent: Get one declined transaction
    question: What happened on a specific declined transaction?
  phrasing_ops: 2
  slug: increase-declined-transactions-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: This contains artwork and metadata relating to a Card's appearance in digital wallet apps like Apple Pay and Google Pay. For more information, see our guide on [digital card artwork](https://increase.
  name: Increase Digital Card Profiles API
  phrasing_intents:
  - id: list_card_profiles
    intent: List digital card profiles
    question: Which digital card profiles have I created?
  - id: create_a_digital_card_profile
    intent: Create a digital card profile
    question: How do I create a digital card profile with a background image and issuer name?
  - id: retrieve_a_digital_card_profile
    intent: Get a digital card profile
    question: What issuer name and background image does a digital card profile have?
  - id: archive_a_digital_card_profile
    intent: Archive a digital card profile
    question: How do I archive a digital card profile I no longer use?
  - id: clones_a_digital_card_profile
    intent: Clone a digital card profile
    question: Can I clone a digital card profile with a new background image?
  phrasing_ops: 5
  slug: increase-digital-card-profiles-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: A Digital Wallet Token is created when a user adds a Card to their Apple Pay or Google Pay app. The Digital Wallet Token can be used for purchases just like a Card.
  name: Increase Digital Wallet Tokens API
  phrasing_intents:
  - id: list_digital_wallet_tokens
    intent: List digital wallet tokens
    question: Which digital wallet tokens are linked to a card?
  - id: retrieve_a_digital_wallet_token
    intent: Get a digital wallet token
    question: What is the status of a specific digital wallet token?
  - id: transition_a_digital_wallet_token
    intent: Submit a wallet token transition
    question: How do I submit a status change for a digital wallet token?
  phrasing_ops: 3
  slug: increase-digital-wallet-tokens-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: Entities are the legal entities that own accounts. They can be people, corporations, partnerships, government authorities, or trusts. To learn more, see [Entities](/documentation/entities).
  name: Increase Entities API
  phrasing_intents:
  - id: list_entities
    intent: List entities
    question: Which entities have I created?
  - id: create_an_entity
    intent: Create an entity
    question: How do I create a corporation entity?
  - id: retrieve_an_entity
    intent: Retrieve an entity
    question: What details are stored for one entity?
  - id: update_an_entity
    intent: Update an entity's details
    question: How do I change the risk rating of an existing entity?
  - id: archive_an_entity
    intent: Archive an entity
    question: How do I archive an entity I no longer need?
  phrasing_ops: 5
  slug: increase-entities-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: The Entity Beneficial Owners API from Increase — 3 operation(s) for entity beneficial owners.
  name: Increase Entity Beneficial Owners API
  phrasing_intents:
  - id: list_beneficial_owners
    intent: List an entity's beneficial owners
    question: Who are the beneficial owners of a company?
  - id: create_a_beneficial_owner
    intent: Add a beneficial owner to an entity
    question: How do I add a beneficial owner to a company?
  - id: retrieve_a_beneficial_owner
    intent: Get one beneficial owner
    question: What details are on file for a specific beneficial owner?
  - id: update_a_beneficial_owner
    intent: Update a beneficial owner's details
    question: Can I correct the address on a beneficial owner's record?
  - id: archive_a_beneficial_owner
    intent: Archive a beneficial owner
    question: How do I remove a beneficial owner from a company?
  phrasing_ops: 5
  slug: increase-entity-beneficial-owners-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: Entity Onboarding Sessions let your customers onboard themselves by completing Increase-hosted forms. Create a session and redirect your customer to the returned URL. When they're done, they'll be red
  name: Increase Entity Onboarding Sessions API
  phrasing_intents:
  - id: list_entity_onboarding_session
    intent: List entity onboarding sessions
    question: Which entity onboarding sessions are still open?
  - id: create_an_entity_onboarding_session
    intent: Create an entity onboarding session
    question: How do I start onboarding an entity to a program?
  - id: retrieve_an_entity_onboarding_session
    intent: Get an entity onboarding session
    question: What is the status of an onboarding session?
  - id: expire_an_entity_onboarding_session
    intent: Expire an entity onboarding session
    question: How do I close an onboarding session early?
  phrasing_ops: 4
  slug: increase-entity-onboarding-sessions-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: The Entity Supplemental Documents API from Increase — 1 operation(s) for entity supplemental documents.
  name: Increase Entity Supplemental Documents API
  phrasing_intents:
  - id: list_entity_supplemental_document_submissions
    intent: List an entity's supplemental document submissions
    question: Which supplemental documents has an entity submitted?
  - id: create_a_supplemental_document_for_an_entity
    intent: Submit a supplemental document for an entity
    question: How do I attach a supplemental document to an entity?
  phrasing_ops: 2
  slug: increase-entity-supplemental-documents-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: Webhooks are event notifications we send to you by HTTPS POST requests. Event Subscriptions are how you configure your application to listen for them. You can create an Event Subscription through your
  name: Increase Event Subscriptions API
  phrasing_intents:
  - id: list_event_subscriptions
    intent: List event subscriptions
    question: Which webhooks am I currently subscribed to?
  - id: create_an_event_subscription
    intent: Subscribe to webhooks
    question: How do I get webhooks sent to my server when certain events happen?
  - id: retrieve_an_event_subscription
    intent: Get an event subscription
    question: What URL and status does a particular webhook subscription have?
  - id: update_an_event_subscription
    intent: Deactivate or reactivate a webhook subscription
    question: How do I pause a webhook subscription without deleting it?
  phrasing_ops: 4
  slug: increase-event-subscriptions-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: Events are records of things that happened to objects at Increase. Events are accessible via the List Events endpoint and can be delivered to your application via webhooks. For more information, see o
  name: Increase Events API
  phrasing_intents:
  - id: list_events
    intent: List events
    question: What events have happened in my account?
  - id: retrieve_an_event
    intent: Get an event
    question: How do I look up one event by its ID?
  phrasing_ops: 2
  slug: increase-events-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: 'Exports are generated files. Some exports can contain a lot of data, like a CSV of your transactions. Others can be a single document, like a tax form. Since they can take a while, they are generated '
  name: Increase Exports API
  phrasing_intents:
  - id: list_exports
    intent: List data exports
    question: Which data exports have been created in Increase?
  - id: create_an_export
    intent: Export transaction data from a category
    question: How do I export my transaction history as CSV for bookkeeping?
  - id: retrieve_an_export
    intent: Get a data export
    question: Has my data export finished?
  phrasing_ops: 3
  slug: increase-exports-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: External Accounts represent accounts at financial institutions other than Increase. You can use this API to store their details for reuse.
  name: Increase External Accounts API
  phrasing_intents:
  - id: list_external_accounts
    intent: List external bank accounts
    question: Which external accounts are linked to my account?
  - id: create_an_external_account
    intent: Add an external bank account
    question: How do I add a bank account for payouts?
  - id: retrieve_an_external_account
    intent: Get an external account
    question: What are the details of one external account?
  - id: update_an_external_account
    intent: Update an external account
    question: Can I change the status of an external account?
  phrasing_ops: 4
  slug: increase-external-accounts-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: The Fednow Transfers API from Increase — 4 operation(s) for fednow transfers.
  name: Increase Fednow Transfers API
  phrasing_intents:
  - id: list_fednow_transfers
    intent: List FedNow transfers
    question: Which FedNow transfers have I sent?
  - id: create_a_fednow_transfer
    intent: Send a FedNow transfer
    question: How do I send a real-time FedNow payment?
  - id: retrieve_a_fednow_transfer
    intent: Get a FedNow transfer
    question: What is the status of a FedNow transfer?
  - id: approve_a_fednow_transfer
    intent: Approve a pending FedNow transfer
    question: How do I approve a FedNow transfer that needs approval?
  - id: cancel_a_pending_fednow_transfer
    intent: Cancel a pending FedNow transfer
    question: Can I cancel a FedNow transfer before it settles?
  phrasing_ops: 5
  slug: increase-fednow-transfers-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: File Links let you generate a URL that can be used to download a File.
  name: Increase File Links API
  phrasing_intents:
  - id: create_a_file_link
    intent: Create a link to a file
    question: How do I share a file with a link that expires?
  phrasing_ops: 1
  slug: increase-file-links-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: Files are objects that represent a file hosted on Increase's servers. The file may have been uploaded by you (for example, when uploading a check image) or it may have been created by Increase (for ex
  name: Increase Files API
  phrasing_intents:
  - id: list_files
    intent: List uploaded files
    question: Which files have I uploaded to Increase?
  - id: create_a_file
    intent: Upload a file
    question: How do I upload a document to Increase for processing?
  - id: retrieve_a_file
    intent: Get a file's details
    question: What purpose and description are set on a file?
  - id: get_file_contents
    intent: Download a file's contents
    question: How do I download the actual bytes of an uploaded file?
  phrasing_ops: 4
  slug: increase-files-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: Groups represent organizations using Increase. You can retrieve information about your own organization via the API. More commonly, OAuth platforms can retrieve information about the organizations tha
  name: Increase Groups API
  phrasing_intents:
  - id: retrieve_group_details
    intent: Get my current group's details
    question: What are the details of the group I am currently authenticated against?
  phrasing_ops: 1
  slug: increase-groups-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: The Inbound Ach Transfers API from Increase — 5 operation(s) for inbound ach transfers.
  name: Increase Inbound Ach Transfers API
  phrasing_intents:
  - id: list_inbound_ach_transfers
    intent: List inbound ACH transfers
    question: Which ACH transfers have come in to my account?
  - id: retrieve_an_inbound_ach_transfer
    intent: Get an inbound ACH transfer
    question: What details are on a specific inbound ACH transfer?
  - id: create_a_notification_of_change_for_an_inbound_ach_transfer
    intent: Notify a change to an inbound ACH transfer
    question: How do I tell the sender my account number changed for an inbound ACH transfer?
  - id: decline_an_inbound_ach_transfer
    intent: Decline an inbound ACH transfer
    question: How do I decline an inbound ACH transfer without returning it?
  - id: return_an_inbound_ach_transfer
    intent: Return an inbound ACH transfer
    question: How do I return an inbound ACH transfer to the sender?
  phrasing_ops: 5
  slug: increase-inbound-ach-transfers-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: Inbound Check Deposits are records of third-parties attempting to deposit checks against your account.
  name: Increase Inbound Check Deposits API
  phrasing_intents:
  - id: list_inbound_check_deposits
    intent: List inbound check deposits
    question: Which checks have been deposited into my account?
  - id: retrieve_an_inbound_check_deposit
    intent: Get an inbound check deposit
    question: What details are on a check deposit I received?
  - id: decline_an_inbound_check_deposit
    intent: Decline an inbound check deposit
    question: How do I reject a check deposit I received?
  - id: return_an_inbound_check_deposit
    intent: Return an inbound check deposit
    question: How do I return a check deposit to the sender?
  phrasing_ops: 4
  slug: increase-inbound-check-deposits-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: The Inbound Fednow Transfers API from Increase — 2 operation(s) for inbound fednow transfers.
  name: Increase Inbound Fednow Transfers API
  phrasing_intents:
  - id: list_inbound_fednow_transfers
    intent: List inbound FedNow transfers
    question: Which FedNow payments have come in to my account?
  - id: retrieve_an_inbound_fednow_transfer
    intent: Get an inbound FedNow transfer
    question: How do I look up one incoming FedNow payment?
  phrasing_ops: 2
  slug: increase-inbound-fednow-transfers-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: Inbound Mail Items represent pieces of physical mail delivered to a Lockbox Address.
  name: Increase Inbound Mail Items API
  phrasing_intents:
  - id: list_inbound_mail_items
    intent: List inbound mail items
    question: Which inbound mail items have arrived for a lockbox recipient?
  - id: retrieve_an_inbound_mail_item
    intent: Get an inbound mail item
    question: How do I look up one inbound mail item by ID?
  - id: action_an_inbound_mail_item
    intent: Take actions on an inbound mail item
    question: How do I approve or reject an inbound mail item?
  phrasing_ops: 3
  slug: increase-inbound-mail-items-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: The Inbound Real Time Payments Transfers API from Increase — 2 operation(s) for inbound real time payments transfers.
  name: Increase Inbound Real Time Payments Transfers API
  phrasing_intents:
  - id: list_inbound_real_time_payments_transfers
    intent: List inbound real-time payments transfers
    question: Which real-time payments transfers have come in to my account?
  - id: retrieve_an_inbound_real_time_payments_transfer
    intent: Get an inbound real-time payments transfer
    question: How do I look up one real-time payments transfer?
  - id: return_an_inbound_real_time_payments_transfer
    intent: Return an inbound real-time payments transfer
    question: How do I reverse a real-time payments transfer I received?
  phrasing_ops: 3
  slug: increase-inbound-real-time-payments-transfers-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: Inbound wire drawdown requests are requests from someone else to send them a wire. For more information, see our [Wire Drawdown Requests documentation](/documentation/wire-drawdown-requests).
  name: Increase Inbound Wire Drawdown Requests API
  phrasing_intents:
  - id: list_inbound_wire_drawdown_requests
    intent: List inbound wire drawdown requests
    question: Which wire drawdown requests have I received?
  - id: retrieve_an_inbound_wire_drawdown_request
    intent: Retrieve an inbound wire drawdown request
    question: What details are on a wire drawdown request I received?
  phrasing_ops: 2
  slug: increase-inbound-wire-drawdown-requests-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: An Inbound Wire Transfer is a wire transfer initiated outside of Increase to your account.
  name: Increase Inbound Wire Transfers API
  phrasing_intents:
  - id: list_inbound_wire_transfers
    intent: List inbound wire transfers
    question: Which inbound wire transfers came into an account?
  - id: retrieve_an_inbound_wire_transfer
    intent: Get an inbound wire transfer
    question: How do I look up one inbound wire transfer?
  - id: reverse_an_inbound_wire_transfer
    intent: Reverse an inbound wire transfer
    question: How do I reverse an inbound wire that was received by mistake?
  phrasing_ops: 3
  slug: increase-inbound-wire-transfers-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: The Intrafi Account Enrollments API from Increase — 3 operation(s) for intrafi account enrollments.
  name: Increase Intrafi Account Enrollments API
  phrasing_intents:
  - id: list_intrafi_account_enrollments
    intent: List accounts enrolled in IntraFi
    question: Which of my accounts are enrolled in the IntraFi deposit sweep network?
  - id: enroll_an_account_in_the_intrafi_deposit_sweep_network
    intent: Enroll an account in IntraFi
    question: How do I add an account to the IntraFi deposit sweep network?
  - id: get_an_intrafi_account_enrollment
    intent: Get an IntraFi account enrollment
    question: What are the details of one IntraFi enrollment?
  - id: unenroll_an_account_from_intrafi
    intent: Unenroll an account from IntraFi
    question: How do I remove an account from the IntraFi deposit sweep network?
  phrasing_ops: 4
  slug: increase-intrafi-account-enrollments-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: The Intrafi Exclusions API from Increase — 3 operation(s) for intrafi exclusions.
  name: Increase Intrafi Exclusions API
  phrasing_intents:
  - id: list_intrafi_exclusions
    intent: List IntraFi exclusions
    question: Which financial institutions are excluded from IntraFi?
  - id: create_an_intrafi_exclusion
    intent: Exclude a financial institution from IntraFi
    question: How do I exclude a bank's deposits from IntraFi?
  - id: get_an_intrafi_exclusion
    intent: Get an IntraFi exclusion
    question: Is a particular IntraFi exclusion still active?
  - id: archive_an_intrafi_exclusion
    intent: Archive an IntraFi exclusion
    question: How do I archive an IntraFi exclusion?
  phrasing_ops: 4
  slug: increase-intrafi-exclusions-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: Lockbox Addresses are physical locations that can receive mail containing paper checks.
  name: Increase Lockbox Addresses API
  phrasing_intents:
  - id: list_lockbox_addresses
    intent: List Lockbox Addresses
    question: Which Lockbox Addresses have been created in my account?
  - id: create_a_lockbox_address
    intent: Create a Lockbox Address
    question: How do I create a new Lockbox Address?
  - id: retrieve_a_lockbox_address
    intent: Get a Lockbox Address
    question: What is the status of a particular Lockbox Address?
  - id: update_a_lockbox_address
    intent: Update a Lockbox Address
    question: How do I change the status of a Lockbox Address?
  phrasing_ops: 4
  slug: increase-lockbox-addresses-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: Lockbox Recipients represent an inbox at a Lockbox Address. Checks received for a Lockbox Recipient are deposited into its associated Account.
  name: Increase Lockbox Recipients API
  phrasing_intents:
  - id: list_lockbox_recipients
    intent: List lockbox recipients
    question: Which lockbox recipients have I set up?
  - id: create_a_lockbox_recipient
    intent: Create a lockbox recipient
    question: How do I add a new recipient to a lockbox address?
  - id: retrieve_a_lockbox_recipient
    intent: Get a lockbox recipient
    question: What account and lockbox address does a lockbox recipient point to?
  - id: update_a_lockbox_recipient
    intent: Update a lockbox recipient
    question: Can I rename a lockbox recipient or change its status?
  phrasing_ops: 4
  slug: increase-lockbox-recipients-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: The Oauth Applications API from Increase — 2 operation(s) for oauth applications.
  name: Increase Oauth Applications API
  phrasing_intents:
  - id: list_oauth_applications
    intent: List OAuth applications
    question: Which OAuth applications have I registered?
  - id: retrieve_an_oauth_application
    intent: Get an OAuth application
    question: What are the details of one OAuth application?
  phrasing_ops: 2
  slug: increase-oauth-applications-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: The Oauth Connections API from Increase — 2 operation(s) for oauth connections.
  name: Increase Oauth Connections API
  phrasing_intents:
  - id: list_oauth_connections
    intent: List OAuth connections
    question: Which OAuth connections have I set up for my bank accounts?
  - id: retrieve_an_oauth_connection
    intent: Get one OAuth connection
    question: How do I look up a single OAuth connection by ID?
  phrasing_ops: 2
  slug: increase-oauth-connections-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: Pending Transactions are potential future additions and removals of money from your bank account. They impact your available balance, but not your current balance. To learn more, see [Transactions and
  name: Increase Pending Transactions API
  phrasing_intents:
  - id: list_pending_transactions
    intent: List pending transactions
    question: Which transactions are still pending on my account?
  - id: create_a_pending_transaction
    intent: Hold funds as a pending transaction
    question: How do I hold funds on an account without moving them?
  - id: retrieve_a_pending_transaction
    intent: Get a pending transaction
    question: What are the details of one pending transaction?
  - id: release_a_user_initiated_pending_transaction
    intent: Release a user-initiated hold
    question: How do I unlock funds held in a pending transaction?
  phrasing_ops: 4
  slug: increase-pending-transactions-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: This contains artwork and metadata relating to a Physical Card's appearance. For more information, see our guide on [physical card artwork](https://increase.com/documentation/card-art-physical-cards).
  name: Increase Physical Card Profiles API
  phrasing_intents:
  - id: list_physical_card_profiles
    intent: List physical card profiles
    question: Which card profiles exist for my program?
  - id: create_a_physical_card_profile
    intent: Create a physical card profile
    question: How do I create a card profile with a carrier image?
  - id: retrieve_a_card_profile
    intent: Get a physical card profile
    question: What are the details of one card profile?
  - id: archive_a_physical_card_profile
    intent: Archive a physical card profile
    question: How do I archive a card profile?
  - id: clone_a_physical_card_profile
    intent: Clone a physical card profile
    question: Can I duplicate an existing card profile?
  phrasing_ops: 5
  slug: increase-physical-card-profiles-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: Custom physical Visa cards that are shipped to your customers. The artwork is configurable by a connected [Card Profile](/documentation/api#card-profiles). The same Card can be used for multiple Physi
  name: Increase Physical Cards API
  phrasing_intents:
  - id: list_physical_cards
    intent: List physical cards
    question: Which physical cards have been issued to a cardholder?
  - id: create_a_physical_card
    intent: Issue a physical card
    question: How do I issue a physical card for a cardholder?
  - id: retrieve_a_physical_card
    intent: Get a physical card
    question: What is the status of a physical card?
  - id: update_a_physical_card
    intent: Change a physical card's status
    question: How do I change the status of a physical card?
  phrasing_ops: 4
  slug: increase-physical-cards-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: Programs determine the compliance and commercial terms of Accounts. By default, you have a Commercial Banking program for managing your own funds. If you are lending or managing funds on behalf of you
  name: Increase Programs API
  phrasing_intents:
  - id: list_programs
    intent: List programs
    question: Which programs are available to run?
  - id: retrieve_a_program
    intent: Get a program
    question: What are the details of a specific program?
  phrasing_ops: 2
  slug: increase-programs-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: The Real Time Decisions API from Increase — 2 operation(s) for real time decisions.
  name: Increase Real Time Decisions API
  phrasing_intents:
  - id: retrieve_a_real_time_decision
    intent: Get a real-time decision
    question: What did the real-time decision say about a card transaction?
  - id: action_a_real_time_decision
    intent: Respond to a real-time decision
    question: How do I accept or decline a card authorization decision?
  phrasing_ops: 2
  slug: increase-real-time-decisions-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: The Real Time Payments Transfers API from Increase — 4 operation(s) for real time payments transfers.
  name: Increase Real Time Payments Transfers API
  phrasing_intents:
  - id: list_real_time_payments_transfers
    intent: List real-time payments transfers
    question: Which real-time payments transfers have I sent?
  - id: create_a_real_time_payments_transfer
    intent: Send a real-time payments transfer
    question: How do I send a real-time payments transfer to a bank account?
  - id: retrieve_a_real_time_payments_transfer
    intent: Get a real-time payments transfer
    question: What is the status of a real-time payments transfer?
  - id: approve_a_real_time_payments_transfer
    intent: Approve a pending real-time payments transfer
    question: How do I approve a real-time payments transfer that is waiting for approval?
  - id: cancel_a_pending_real_time_payments_transfer
    intent: Cancel a pending real-time payments transfer
    question: How do I cancel a real-time payments transfer that hasn't been approved yet?
  phrasing_ops: 5
  slug: increase-real-time-payments-transfers-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: Routing numbers are used to identify your bank in a financial transaction.
  name: Increase Routing Numbers API
  phrasing_intents:
  - id: list_routing_numbers
    intent: Check whether a routing number is valid
    question: Is a routing number valid for a bank account?
  phrasing_ops: 1
  slug: increase-routing-numbers-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: The Simulations API from Increase — 48 operation(s) for simulations.
  name: Increase Simulations API
  phrasing_intents:
  - id: sandbox_create_an_account_revenue_payment
    intent: Simulate an account revenue payment
    question: How do I simulate an account revenue payment that would normally arrive on the first of the month?
  - id: sandbox_create_an_account_statement
    intent: Simulate an account statement
    question: How do I simulate a monthly account statement being generated?
  - id: sandbox_acknowledge_an_ach_transfer
    intent: Acknowledge an ACH transfer
    question: How do I simulate the Federal Reserve acknowledging an ACH transfer?
  - id: sandbox_create_a_notification_of_change_for_an_ach_transfer
    intent: Simulate a notification of change for an ACH transfer
    question: How do I simulate the Federal Reserve sending a notification of change for an ACH transfer?
  - id: sandbox_return_an_ach_transfer
    intent: Return an ACH transfer
    question: How do I simulate the Federal Reserve returning an ACH transfer?
  - id: sandbox_settle_an_ach_transfer
    intent: Settle an ACH transfer
    question: How do I simulate the Federal Reserve settling an ACH transfer?
  - id: sandbox_submit_an_ach_transfer
    intent: Submit an ACH transfer
    question: How do I simulate submitting an ACH transfer to the Federal Reserve?
  - id: sandbox_create_a_card_authentication_attempt
    intent: Simulate a card authentication attempt
    question: How do I simulate a card authentication attempt on a card?
  phrasing_ops: 53
  slug: increase-simulations-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: Swift Transfers send funds internationally.
  name: Increase Swift Transfers API
  phrasing_intents:
  - id: list_swift_transfers
    intent: List Swift transfers
    question: Which SWIFT transfers have I sent?
  - id: create_a_swift_transfer
    intent: Send a Swift transfer
    question: How do I send a SWIFT transfer to a creditor?
  - id: retrieve_a_swift_transfer
    intent: Get a Swift transfer
    question: What is the status of a Swift transfer?
  - id: approve_a_swift_transfer
    intent: Approve a pending Swift transfer
    question: How do I approve a Swift transfer that needs approval?
  - id: cancel_a_pending_swift_transfer
    intent: Cancel a pending Swift transfer
    question: Can I cancel a Swift transfer before it goes out?
  phrasing_ops: 5
  slug: increase-swift-transfers-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: Transactions are the immutable additions and removals of money from your bank account. They're the equivalent of line items on your bank statement. To learn more, see [Transactions and Transfers](/doc
  name: Increase Transactions API
  phrasing_intents:
  - id: list_transactions
    intent: List transactions
    question: Which transactions have I processed?
  - id: retrieve_a_transaction
    intent: Get a transaction
    question: What are the details of one transaction?
  phrasing_ops: 2
  slug: increase-transactions-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: 'Wire drawdown requests enable you to request that someone else send you a wire. Because there is nuance to making sure your counterparty''s bank processes these correctly, we ask that you reach out to '
  name: Increase Wire Drawdown Requests API
  phrasing_intents:
  - id: list_wire_drawdown_requests
    intent: List wire drawdown requests
    question: Which wire drawdown requests have I sent?
  - id: create_a_wire_drawdown_request
    intent: Request a wire drawdown
    question: How do I ask a debtor to wire me money?
  - id: retrieve_a_wire_drawdown_request
    intent: Get a wire drawdown request
    question: What are the details of one wire drawdown request?
  phrasing_ops: 3
  slug: increase-wire-drawdown-requests-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: Wire transfers move funds between your Increase account and any other account accessible by Fedwire.
  name: Increase Wire Transfers API
  phrasing_intents:
  - id: list_wire_transfers
    intent: List wire transfers
    question: Which wire transfers have been sent from my account?
  - id: create_a_wire_transfer
    intent: Send a wire transfer
    question: How do I wire money to a recipient's bank account?
  - id: retrieve_a_wire_transfer
    intent: Get a wire transfer
    question: What are the details of a wire transfer I sent?
  - id: approve_a_wire_transfer
    intent: Approve a pending wire transfer
    question: How do I approve a wire transfer that is waiting for approval?
  - id: cancel_a_pending_wire_transfer
    intent: Cancel a pending wire transfer
    question: Can I cancel a wire transfer that hasn't gone out yet?
  phrasing_ops: 5
  slug: increase-wire-transfers-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: The Oauth API from Increase — 1 operation(s) for oauth.
  name: Increase OAUTH API
  phrasing_intents:
  - id: create_an_oauth_token
    intent: Exchange an authorization code for an OAuth token
    question: How do I turn an authorization code into an OAuth access token?
  phrasing_ops: 1
  slug: increase-oauth-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: A Checkbook Check is a single check within a Checkbook.
  name: Increase Checkbook Checks API
  phrasing_intents:
  - id: list_checkbook_checks
    intent: List checks in a checkbook
    question: Which checks are in my checkbook?
  - id: retrieve_a_checkbook_check
    intent: Get a check in a checkbook
    question: What are the details of one check in my checkbook?
  - id: stop_a_checkbook_check
    intent: Stop a check in a checkbook
    question: Can I stop a check so it can't be deposited?
  phrasing_ops: 3
  slug: increase-checkbook-checks-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: Checkbooks are sets of blank checks that Increase prints and mails on your behalf.
  name: Increase Checkbooks API
  phrasing_intents:
  - id: list_checkbooks
    intent: List checkbooks
    question: Which checkbooks have I ordered?
  - id: create_a_checkbook
    intent: Order a checkbook
    question: How do I order a new checkbook for a bank account?
  - id: retrieve_a_checkbook
    intent: Get a checkbook
    question: What is the status of a checkbook I ordered?
  - id: stop_a_checkbook
    intent: Stop a checkbook
    question: How do I stop all checks on a checkbook?
  phrasing_ops: 4
  slug: increase-checkbooks-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: A Digital Wallet Token Request is created each time a digital wallet app, such as Apple Pay or Google Pay, requests to tokenize a Card.
  name: Increase Digital Wallet Token Requests API
  phrasing_intents:
  - id: list_digital_wallet_token_requests
    intent: List digital wallet token requests
    question: Which cards have digital wallet token requests pending?
  - id: retrieve_a_digital_wallet_token_request
    intent: Get a digital wallet token request
    question: What is the status of a digital wallet token request?
  phrasing_ops: 2
  slug: increase-digital-wallet-token-requests-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: The Inbound Real Time Payments Requests For Payment API from Increase, for inbound real time payments requests for payment.
  name: Increase Inbound Real Time Payments Requests For Payment API
  phrasing_intents:
  - id: list_inbound_real_time_payments_requests_for_payment
    intent: List incoming RTN requests for payment
    question: Which incoming real-time payment requests for payment have I received?
  - id: retrieve_an_inbound_real_time_payments_request_for_payment
    intent: Get an incoming RTN request for payment
    question: How do I look up one incoming real-time payment request for payment?
  phrasing_ops: 2
  slug: increase-inbound-real-time-payments-requests-for-payment-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: Physical Check Batches are groups of checks that are mailed in the same parcel. Tracking updates are propagated to every related Check Transfer.
  name: Increase Physical Check Batches API
  phrasing_intents:
  - id: create_a_physical_check_batch
    intent: Create a batch of physical checks
    question: How do I mail a batch of checks to a customer?
  - id: cancel_a_physical_check_batch
    intent: Cancel a pending check batch
    question: Can I cancel a check batch before it's mailed?
  - id: complete_a_physical_check_batch
    intent: Complete and mail a check batch
    question: How do I close a check batch so it gets printed and mailed?
  phrasing_ops: 3
  slug: increase-physical-check-batches-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: The Real Time Payments Requests For Payment API from Increase, for real time payments requests for payment.
  name: Increase Real Time Payments Requests For Payment API
  phrasing_intents:
  - id: list_real_time_payments_requests_for_payment
    intent: List real-time payment requests
    question: Which real-time payment requests have I sent?
  - id: create_a_real_time_payments_request_for_payment
    intent: Request a real-time payment
    question: How do I ask a customer to pay me in real time?
  - id: retrieve_a_real_time_payments_request_for_payment
    intent: Get a real-time payment request
    question: What are the details of a specific real-time payment request?
  - id: cancel_a_real_time_payments_request_for_payment
    intent: Cancel a real-time payment request
    question: How do I cancel a real-time payment request before it's paid?
  phrasing_ops: 4
  slug: increase-real-time-payments-requests-for-payment-api
- baseURL: https://api.increase.com
  baseurl_source: declared
  description: Security Audit Logs are generated by Increase when a user in your Group takes an important action, like inviting a new team member or revoking an API key. A best practice is to poll this API for new a
  name: Increase Security Audit Logs API
  phrasing_intents:
  - id: list_security_audit_logs
    intent: List security audit logs
    question: Who changed what in our account recently?
  - id: retrieve_a_security_audit_log
    intent: Retrieve a security audit log
    question: What did a specific security audit log record?
  phrasing_ops: 2
  slug: increase-security-audit-logs-api
artifact_total: 253
asyncapis:
- description: ''
  name: Increase Webhooks
  slug: increase-webhooks
collections:
- collection_type: open
  name: Increase Account Numbers API
  slug: open-increase-account-numbers-api
- collection_type: open
  name: Increase Account Numbers Account Statements API
  slug: open-increase-account-statements-api
- collection_type: open
  name: Increase Account Numbers Account Transfers API
  slug: open-increase-account-transfers-api
- collection_type: open
  name: Increase Account Numbers Accounts API
  slug: open-increase-accounts-api
- collection_type: open
  name: Increase Account Numbers Ach Prenotifications API
  slug: open-increase-ach-prenotifications-api
- collection_type: open
  name: Increase Account Numbers Ach Transfers API
  slug: open-increase-ach-transfers-api
- collection_type: open
  name: Increase Account Numbers Card Disputes API
  slug: open-increase-card-disputes-api
- collection_type: open
  name: Increase Account Numbers Card Payments API
  slug: open-increase-card-payments-api
- collection_type: open
  name: Increase Account Numbers Card Purchase Supplements API
  slug: open-increase-card-purchase-supplements-api
- collection_type: open
  name: Increase Account Numbers Card Push Transfers API
  slug: open-increase-card-push-transfers-api
- collection_type: open
  name: Increase Account Numbers Card Tokens API
  slug: open-increase-card-tokens-api
- collection_type: open
  name: Increase Account Numbers Card Validations API
  slug: open-increase-card-validations-api
- collection_type: open
  name: Increase Account Numbers Cards API
  slug: open-increase-cards-api
- collection_type: open
  name: Increase Account Numbers Check Deposits API
  slug: open-increase-check-deposits-api
- collection_type: open
  name: Increase Account Numbers Check Transfers API
  slug: open-increase-check-transfers-api
- collection_type: open
  name: Increase Account Numbers Declined Transactions API
  slug: open-increase-declined-transactions-api
- collection_type: open
  name: Increase Account Numbers Digital Card Profiles API
  slug: open-increase-digital-card-profiles-api
- collection_type: open
  name: Increase Account Numbers Digital Wallet Tokens API
  slug: open-increase-digital-wallet-tokens-api
- collection_type: open
  name: Increase Account Numbers Entities API
  slug: open-increase-entities-api
- collection_type: open
  name: Increase Account Numbers Entity Beneficial Owners API
  slug: open-increase-entity-beneficial-owners-api
- collection_type: open
  name: Increase Account Numbers Entity Onboarding Sessions API
  slug: open-increase-entity-onboarding-sessions-api
- collection_type: open
  name: Increase Account Numbers Entity Supplemental Documents API
  slug: open-increase-entity-supplemental-documents-api
- collection_type: open
  name: Increase Account Numbers Event Subscriptions API
  slug: open-increase-event-subscriptions-api
- collection_type: open
  name: Increase Account Numbers Events API
  slug: open-increase-events-api
- collection_type: open
  name: Increase Account Numbers Exports API
  slug: open-increase-exports-api
- collection_type: open
  name: Increase Account Numbers External Accounts API
  slug: open-increase-external-accounts-api
- collection_type: open
  name: Increase Account Numbers Fednow Transfers API
  slug: open-increase-fednow-transfers-api
- collection_type: open
  name: Increase Account Numbers File Links API
  slug: open-increase-file-links-api
- collection_type: open
  name: Increase Account Numbers Files API
  slug: open-increase-files-api
- collection_type: open
  name: Increase Account Numbers Groups API
  slug: open-increase-groups-api
- collection_type: open
  name: Increase Account Numbers Inbound Ach Transfers API
  slug: open-increase-inbound-ach-transfers-api
- collection_type: open
  name: Increase Account Numbers Inbound Check Deposits API
  slug: open-increase-inbound-check-deposits-api
- collection_type: open
  name: Increase Account Numbers Inbound Fednow Transfers API
  slug: open-increase-inbound-fednow-transfers-api
- collection_type: open
  name: Increase Account Numbers Inbound Mail Items API
  slug: open-increase-inbound-mail-items-api
- collection_type: open
  name: Increase Account Numbers Inbound Real Time Payments Transfers API
  slug: open-increase-inbound-real-time-payments-transfers-api
- collection_type: open
  name: Increase Account Numbers Inbound Wire Drawdown Requests API
  slug: open-increase-inbound-wire-drawdown-requests-api
- collection_type: open
  name: Increase Account Numbers Inbound Wire Transfers API
  slug: open-increase-inbound-wire-transfers-api
- collection_type: open
  name: Increase Account Numbers Intrafi Account Enrollments API
  slug: open-increase-intrafi-account-enrollments-api
- collection_type: open
  name: Increase Account Numbers Intrafi Exclusions API
  slug: open-increase-intrafi-exclusions-api
- collection_type: open
  name: Increase Account Numbers Lockbox Addresses API
  slug: open-increase-lockbox-addresses-api
- collection_type: open
  name: Increase Account Numbers Lockbox Recipients API
  slug: open-increase-lockbox-recipients-api
- collection_type: open
  name: Increase Account Numbers Oauth API
  slug: open-increase-oauth-api
- collection_type: open
  name: Increase Account Numbers Oauth Applications API
  slug: open-increase-oauth-applications-api
- collection_type: open
  name: Increase Account Numbers Oauth Connections API
  slug: open-increase-oauth-connections-api
- collection_type: open
  name: Increase Account Numbers Pending Transactions API
  slug: open-increase-pending-transactions-api
- collection_type: open
  name: Increase Account Numbers Physical Card Profiles API
  slug: open-increase-physical-card-profiles-api
- collection_type: open
  name: Increase Account Numbers Physical Cards API
  slug: open-increase-physical-cards-api
- collection_type: open
  name: Increase Account Numbers Programs API
  slug: open-increase-programs-api
- collection_type: open
  name: Increase Account Numbers Real Time Decisions API
  slug: open-increase-real-time-decisions-api
- collection_type: open
  name: Increase Account Numbers Real Time Payments Transfers API
  slug: open-increase-real-time-payments-transfers-api
- collection_type: open
  name: Increase Account Numbers Routing Numbers API
  slug: open-increase-routing-numbers-api
- collection_type: open
  name: Increase Account Numbers Simulations API
  slug: open-increase-simulations-api
- collection_type: open
  name: Increase Account Numbers Swift Transfers API
  slug: open-increase-swift-transfers-api
- collection_type: open
  name: Increase Account Numbers Transactions API
  slug: open-increase-transactions-api
- collection_type: open
  name: Increase Account Numbers Wire Drawdown Requests API
  slug: open-increase-wire-drawdown-requests-api
- collection_type: open
  name: Increase Account Numbers Wire Transfers API
  slug: open-increase-wire-transfers-api
- collection_type: open
  name: Increase API
  slug: open-increase
common:
- group: design
  href: https://artifacts.apis.io/increase/rules/increase-rules.yml
  title: ''
  type: Spectral
  url: rules/increase-rules.yml
- group: design
  href: https://artifacts.apis.io/increase/json-ld/increase-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/increase-context.jsonld
- group: design
  href: https://artifacts.apis.io/increase/vocabulary/increase-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/increase-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/increase/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/increase/asyncapi/increase-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/increase-webhooks.yml
- group: design
  href: https://artifacts.apis.io/increase/data-model/increase-data-model.yml
  title: ''
  type: DataModel
  url: data-model/increase-data-model.yml
- group: design
  href: https://artifacts.apis.io/increase/conventions/increase-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/increase-conventions.yml
- group: design
  href: https://artifacts.apis.io/increase/conventions/increase-conventions.yml
  title: ''
  type: Conventions
  url: conventions/increase-conventions.yml
- group: design
  href: https://artifacts.apis.io/increase/errors/increase-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/increase-problem-types.yml
- group: design
  href: https://artifacts.apis.io/increase/conformance/increase-conformance.yml
  title: ''
  type: Conformance
  url: conformance/increase-conformance.yml
- group: agent
  href: https://artifacts.apis.io/increase/llms/increase-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/increase-llms.txt
- group: auth
  href: https://artifacts.apis.io/increase/well-known/increase-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/increase-security.txt
- group: agent
  href: https://artifacts.apis.io/increase/well-known/increase-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/increase-well-known.yml
- group: other
  href: https://artifacts.apis.io/increase/hosts/increase-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/increase-hosts.yml
- group: build
  href: https://artifacts.apis.io/increase/integrations/increase-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/increase-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/increase/packages/increase-packages.yml
  title: ''
  type: SDKs
  url: packages/increase-packages.yml
- group: build
  href: https://artifacts.apis.io/increase/packages/increase-packages.yml
  title: ''
  type: Packages
  url: packages/increase-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://increase.com/press
- group: start
  title: ''
  type: Login
  url: https://dashboard.increase.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://increase.com/documentation
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dashboard.increase.com/developers/api_keys
- group: start
  title: ''
  type: GettingStarted
  url: https://increase.com/documentation/api/entity-onboarding-sessions
- group: commercial
  title: ''
  type: Pricing
  url: https://increase.com/fees
- group: other
  href: https://artifacts.apis.io/increase/capabilities/increase-capability-edges.yml
  title: Increase Business Capability Map
  type: X-CapabilityMap
  url: capabilities/increase-capability-edges.yml
- group: start
  title: ''
  type: Sandbox
  url: https://increase.com/documentation/sandbox
- group: docs
  title: ''
  type: APIReference
  url: https://increase.com/documentation/api/overview
- group: auth
  title: ''
  type: Security
  url: https://increase.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://increase.com/documentation/compliance-overview
- group: operate
  title: ''
  type: StatusPage
  url: https://status.increase.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://increase.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://increase.com/terms
- group: agent
  href: https://artifacts.apis.io/increase/agentic-access/increase-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/increase-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/increase/security/increase-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/increase-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/increase/security/increase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/increase-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/increase/authentication/increase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/increase-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Increase
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/increasebank
- group: company
  title: ''
  type: Website
  url: https://increase.com/
- group: commercial
  href: https://artifacts.apis.io/increase/plans/increase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/increase-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/increase/rate-limits/increase-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/increase-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/increase/finops/increase-finops.yml
  title: ''
  type: FinOps
  url: finops/increase-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://increase.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://increase.com/updates.xml
- group: other
  href: https://artifacts.apis.io/increase/privacy/increase-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/increase-privacy-policy.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://increase.com/.well-known/agent-skills/index.json
created: '2026-05-08'
description: Increase provides a comprehensive banking and payments platform offering direct ACH, wire, RTP, FedNow, check, and card programs. It enables developers to integrate bank‑direct connectivity without aggregators, supporting high‑volume transactions, real‑time payments, and robust financial product building for technology companies.
finops:
- has_sources: true
  method: derived
  name: Increase Finops
  primary_unit: transaction
  service_category: ''
  slug: increase-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/increase.png
json_schemas:
- name: Account List
  property_count: 2
  slug: increase-account-list
- name: Account Number List
  property_count: 2
  slug: increase-account-number-list
- name: Account Number
  property_count: 11
  slug: increase-account-number
- name: Account
  property_count: 16
  slug: increase-account
- name: Account Statement List
  property_count: 2
  slug: increase-account-statement-list
- name: Account Statement
  property_count: 10
  slug: increase-account-statement
- name: Account Transfer List
  property_count: 2
  slug: increase-account-transfer-list
- name: Account Transfer
  property_count: 16
  slug: increase-account-transfer
- name: ACH Prenotification List
  property_count: 2
  slug: increase-ach-prenotification-list
- name: ACH Prenotification
  property_count: 20
  slug: increase-ach-prenotification
- name: ACH Transfer List
  property_count: 2
  slug: increase-ach-transfer-list
- name: ACH Transfer
  property_count: 36
  slug: increase-ach-transfer
- name: action_an_inbound_mail_item_parameters
  property_count: 1
  slug: increase-action-an-inbound-mail-item-parameters
- name: Balance Lookup
  property_count: 5
  slug: increase-balance-lookup
- name: Card Details
  property_count: 7
  slug: increase-card-details
- name: Card Dispute List
  property_count: 2
  slug: increase-card-dispute-list
- name: Card Dispute
  property_count: 14
  slug: increase-card-dispute
- name: Card iframe URL
  property_count: 3
  slug: increase-card-iframe-url
- name: Card List
  property_count: 2
  slug: increase-card-list
- name: Card Payment List
  property_count: 2
  slug: increase-card-payment-list
- name: Card Payment
  property_count: 9
  slug: increase-card-payment
- name: Card Purchase Supplement List
  property_count: 2
  slug: increase-card-purchase-supplement-list
- name: Card Purchase Supplement
  property_count: 6
  slug: increase-card-purchase-supplement
- name: Card Push Transfer List
  property_count: 2
  slug: increase-card-push-transfer-list
- name: Card Push Transfer
  property_count: 29
  slug: increase-card-push-transfer
- name: Card
  property_count: 14
  slug: increase-card
- name: Card Token Capabilities
  property_count: 2
  slug: increase-card-token-capabilities
- name: Card Token List
  property_count: 2
  slug: increase-card-token-list
- name: Card Token
  property_count: 7
  slug: increase-card-token
- name: Card Validation List
  property_count: 2
  slug: increase-card-validation-list
- name: Card Validation
  property_count: 22
  slug: increase-card-validation
- name: Check Deposit List
  property_count: 2
  slug: increase-check-deposit-list
- name: Check Deposit
  property_count: 19
  slug: increase-check-deposit
- name: Check Transfer List
  property_count: 2
  slug: increase-check-transfer-list
- name: Check Transfer
  property_count: 25
  slug: increase-check-transfer
- name: clones_a_digital_card_profile_parameters
  property_count: 9
  slug: increase-clones-a-digital-card-profile-parameters
- name: create_a_beneficial_owner_parameters
  property_count: 4
  slug: increase-create-a-beneficial-owner-parameters
- name: create_a_card_dispute_parameters
  property_count: 6
  slug: increase-create-a-card-dispute-parameters
- name: create_a_card_parameters
  property_count: 6
  slug: increase-create-a-card-parameters
- name: create_a_card_push_transfer_parameters
  property_count: 23
  slug: increase-create-a-card-push-transfer-parameters
- name: create_a_card_validation_parameters
  property_count: 12
  slug: increase-create-a-card-validation-parameters
- name: create_a_check_deposit_parameters
  property_count: 5
  slug: increase-create-a-check-deposit-parameters
- name: create_a_check_transfer_parameters
  property_count: 10
  slug: increase-create-a-check-transfer-parameters
- name: create_a_digital_card_profile_parameters
  property_count: 9
  slug: increase-create-a-digital-card-profile-parameters
- name: create_a_fednow_transfer_parameters
  property_count: 11
  slug: increase-create-a-fednow-transfer-parameters
- name: create_a_file_link_parameters
  property_count: 2
  slug: increase-create-a-file-link-parameters
- name: create_a_file_parameters
  property_count: 3
  slug: increase-create-a-file-parameters
- name: create_a_notification_of_change_for_an_inbound_ach_transfer_parameters
  property_count: 2
  slug: increase-create-a-notification-of-change-for-an-inbound-ach-transfer-parameters
- name: create_a_supplemental_document_for_an_entity_parameters
  property_count: 2
  slug: increase-create-a-supplemental-document-for-an-entity-parameters
- name: create_an_account_number_parameters
  property_count: 4
  slug: increase-create-an-account-number-parameters
- name: create_an_account_parameters
  property_count: 6
  slug: increase-create-an-account-parameters
- name: create_an_account_transfer_parameters
  property_count: 5
  slug: increase-create-an-account-transfer-parameters
- name: create_an_ach_prenotification_parameters
  property_count: 13
  slug: increase-create-an-ach-prenotification-parameters
- name: create_an_ach_transfer_parameters
  property_count: 19
  slug: increase-create-an-ach-transfer-parameters
- name: create_an_entity_onboarding_session_parameters
  property_count: 3
  slug: increase-create-an-entity-onboarding-session-parameters
- name: create_an_entity_parameters
  property_count: 10
  slug: increase-create-an-entity-parameters
- name: create_an_event_subscription_parameters
  property_count: 5
  slug: increase-create-an-event-subscription-parameters
- name: create_an_export_parameters
  property_count: 11
  slug: increase-create-an-export-parameters
- name: create_an_external_account_parameters
  property_count: 5
  slug: increase-create-an-external-account-parameters
- name: decline_an_inbound_ach_transfer_parameters
  property_count: 1
  slug: increase-decline-an-inbound-ach-transfer-parameters
- name: Declined Transaction List
  property_count: 2
  slug: increase-declined-transaction-list
- name: Declined Transaction
  property_count: 10
  slug: increase-declined-transaction
- name: Digital Card Profile List
  property_count: 2
  slug: increase-digital-card-profile-list
- name: Digital Card Profile
  property_count: 14
  slug: increase-digital-card-profile
- name: Digital Wallet Token List
  property_count: 2
  slug: increase-digital-wallet-token-list
- name: Digital Wallet Token
  property_count: 10
  slug: increase-digital-wallet-token
- name: Beneficial Owner List
  property_count: 2
  slug: increase-entity-beneficial-owner-list
- name: Beneficial Owner
  property_count: 8
  slug: increase-entity-beneficial-owner
- name: Entity List
  property_count: 2
  slug: increase-entity-list
- name: Entity Onboarding Session List
  property_count: 2
  slug: increase-entity-onboarding-session-list
- name: Entity Onboarding Session
  property_count: 10
  slug: increase-entity-onboarding-session
- name: Entity
  property_count: 19
  slug: increase-entity
- name: Supplemental Document List
  property_count: 2
  slug: increase-entity-supplemental-document-list
- name: Supplemental Document
  property_count: 5
  slug: increase-entity-supplemental-document
- name: Event List
  property_count: 2
  slug: increase-event-list
- name: Event
  property_count: 6
  slug: increase-event
- name: Event Subscription List
  property_count: 2
  slug: increase-event-subscription-list
- name: Event Subscription
  property_count: 8
  slug: increase-event-subscription
- name: Export List
  property_count: 2
  slug: increase-export-list
- name: Export
  property_count: 22
  slug: increase-export
- name: External Account List
  property_count: 2
  slug: increase-external-account-list
- name: External Account
  property_count: 10
  slug: increase-external-account
- name: FedNow Transfer List
  property_count: 2
  slug: increase-fednow-transfer-list
- name: FedNow Transfer
  property_count: 23
  slug: increase-fednow-transfer
- name: File Link
  property_count: 7
  slug: increase-file-link
- name: File List
  property_count: 2
  slug: increase-file-list
- name: File
  property_count: 9
  slug: increase-file
- name: Group
  property_count: 3
  slug: increase-group
- name: Inbound ACH Transfer List
  property_count: 2
  slug: increase-inbound-ach-transfer-list
- name: Inbound ACH Transfer
  property_count: 27
  slug: increase-inbound-ach-transfer
- name: Inbound Check Deposit List
  property_count: 2
  slug: increase-inbound-check-deposit-list
- name: Inbound Check Deposit
  property_count: 20
  slug: increase-inbound-check-deposit
- name: Inbound FedNow Transfer List
  property_count: 2
  slug: increase-inbound-fednow-transfer-list
- name: Inbound FedNow Transfer
  property_count: 16
  slug: increase-inbound-fednow-transfer
- name: Inbound Mail Item List
  property_count: 2
  slug: increase-inbound-mail-item-list
- name: Inbound Mail Item
  property_count: 10
  slug: increase-inbound-mail-item
- name: Inbound Real-Time Payments Transfer List
  property_count: 2
  slug: increase-inbound-real-time-payments-transfer-list
- name: Inbound Real-Time Payments Transfer
  property_count: 16
  slug: increase-inbound-real-time-payments-transfer
- name: Inbound Wire Drawdown Request List
  property_count: 2
  slug: increase-inbound-wire-drawdown-request-list
- name: Inbound Wire Drawdown Request
  property_count: 21
  slug: increase-inbound-wire-drawdown-request
- name: Inbound Wire Transfer List
  property_count: 2
  slug: increase-inbound-wire-transfer-list
- name: Inbound Wire Transfer
  property_count: 25
  slug: increase-inbound-wire-transfer
- name: IntraFi Balance
  property_count: 5
  slug: increase-intrafi-balance
- name: Real-Time Decision
  property_count: 12
  slug: increase-real-time-decision
- name: return_an_inbound_ach_transfer_parameters
  property_count: 1
  slug: increase-return-an-inbound-ach-transfer-parameters
- name: return_an_inbound_check_deposit_parameters
  property_count: 1
  slug: increase-return-an-inbound-check-deposit-parameters
- name: stop_payment_on_a_check_transfer_parameters
  property_count: 1
  slug: increase-stop-payment-on-a-check-transfer-parameters
- name: submit_a_user_submission_for_a_card_dispute_parameters
  property_count: 5
  slug: increase-submit-a-user-submission-for-a-card-dispute-parameters
- name: Transaction
  property_count: 10
  slug: increase-transaction
- name: update_a_beneficial_owner_parameters
  property_count: 4
  slug: increase-update-a-beneficial-owner-parameters
- name: update_a_card_parameters
  property_count: 6
  slug: increase-update-a-card-parameters
- name: update_an_account_number_parameters
  property_count: 4
  slug: increase-update-an-account-number-parameters
- name: update_an_account_parameters
  property_count: 2
  slug: increase-update-an-account-parameters
- name: update_an_entity_parameters
  property_count: 8
  slug: increase-update-an-entity-parameters
- name: update_an_event_subscription_parameters
  property_count: 1
  slug: increase-update-an-event-subscription-parameters
- name: update_an_external_account_parameters
  property_count: 4
  slug: increase-update-an-external-account-parameters
- name: withdraw_a_card_dispute_parameters
  property_count: 1
  slug: increase-withdraw-a-card-dispute-parameters
jsonld:
- class_count: 120
  name: Increase Context
  property_count: 312
  slug: increase-context
layout: provider
modified: '2026-09-16'
name: Increase
nav: Providers
network: true
overview: 'Increase publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 63 APIs, including Account Numbers API, Account Statements API, Account Transfers API, and 60 more. Tagged areas include Fintech, Banking, Payments, ACH, and Wires.


  The Increase catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Increase''s developer surface includes documentation, getting-started guide, pricing, sandbox, API reference, authentication, engineering blog, and 38 more developer resources.'
plans:
- name: Increase Plans Pricing
  plan_count: 25
  slug: increase-plans-pricing
- name: Increase Price Estimates
  plan_count: 0
  slug: increase-price-estimates
random_paper: 2
rate_limits:
- limit_count: 2
  name: Increase Rate Limits
  slug: increase-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Increase API Rules
  rule_count: 55
  severity_counts:
    error: 40
    hint: 0
    info: 3
    warn: 12
  slug: increase-rules
score:
  band: exemplar
  composite: 68.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 20.4
      score: 28.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.0
  coverage:
    artifact_dirs: 40
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 79.9
    developer_ergonomics: 66.9
    discoverability: 85.7
    operational_transparency: 54.8
  previous_composite: 68.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 79.4
      total: 63
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/increase/increase-2026-06-20T183309.png
security:
- kind: authentication
  name: Increase Authentication
  slug: increase-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Increase Domain Security
  slug: increase-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Increase Vulnerability Disclosure
  slug: increase-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: increase-ach-transfer-create-and-approve
  slug: increase-ach-transfer-create-and-approve
  url: https://artifacts.apis.io/increase/skills/increase-ach-transfer-create-and-approve.md
- name: increase-create-and-approve-wire-transfer
  slug: increase-create-and-approve-wire-transfer
  url: https://artifacts.apis.io/increase/skills/increase-create-and-approve-wire-transfer.md
- name: increase-create-and-retrieve-account
  slug: increase-create-and-retrieve-account
  url: https://artifacts.apis.io/increase/skills/increase-create-and-retrieve-account.md
- name: increase-create-and-retrieve-card
  slug: increase-create-and-retrieve-card
  url: https://artifacts.apis.io/increase/skills/increase-create-and-retrieve-card.md
- name: increase-manage-event-subscriptions
  slug: increase-manage-event-subscriptions
  url: https://artifacts.apis.io/increase/skills/increase-manage-event-subscriptions.md
slug: increase
tags:
- Fintech
- Banking
- Payments
- ACH
- Wires
- Embedded Finance
website: https://increase.com/
---
