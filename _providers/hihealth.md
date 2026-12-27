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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 237
  human_in_the_loop: 9
  name: hi.health Agentic Access
  operation_count: 357
  slug: hihealth-agentic-access
  summary_line: 357 operations · 237 acting · 9 human-in-the-loop
api_count: 2
apis:
- description: The embedded credit-card API that powers hi.health. Partners issue and manage cards, cardholders, transactions, receipts, payments, statements and external transfers, with OAuth2 client-credentials au
  name: Pliant Cards-as-a-Service (CaaS) API
  slug: pliant-cards-as-a-service-caas-api
- description: The customer-facing Pro API for programmatic access to Pliant credit-card data and features (cards, cardholders, transactions, receipts, accounting, payments).
  name: Pliant Pro API
  slug: pliant-pro-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: Create and revoke a shareable access link for a card. The person who opens the link does not need a Pliant account.
  name: hi.health Access Links API
  phrasing_intents:
  - id: create-access-link
    intent: Create a shareable card access link
    question: Can someone without an account view card details and lock the card via a link?
  - id: revoke-access-link
    intent: Revoke a card access link
    question: How do I kill a shared card link so it stops working?
  phrasing_ops: 2
  slug: hihealth-access-links-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to account entries
  name: hi.health Account Entries API
  phrasing_intents:
  - id: get-account-entries
    intent: List booked account entries
    question: What money movements were booked on our card account?
  - id: create-account-entry-subscription
    intent: Subscribe to account entry callbacks
    question: How do I get webhook callbacks when account entries change?
  - id: remove-account-entry-subscription
    intent: Stop account entry callbacks
    question: How do I unsubscribe from account entry callback events?
  phrasing_ops: 3
  slug: hihealth-account-entries-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to accounting projects
  name: hi.health Accounting Projects API
  phrasing_intents:
  - id: get-projects
    intent: List projects (cost units)
    question: Which projects are set up as cost units?
  - id: create-project
    intent: Create a project
    question: How do I add a project for cost tracking?
  - id: create-accounting-project-subscription
    intent: Subscribe to project callbacks
    question: How do I get webhook callbacks when projects change?
  - id: remove-accounting-project-subscription
    intent: Stop project callbacks
    question: How do I unsubscribe from project callback events?
  - id: assign-project-team
    intent: Restrict a project to a team
    question: How do I limit a project so only one team can use it?
  - id: unassign-project-team
    intent: Remove a team restriction from a project
    question: How do I lift a team restriction on a project?
  - id: update-project
    intent: Update a project
    question: Can I rename a project or change its status?
  - id: delete-project
    intent: Delete a project
    question: Does a project need to be inactive before I delete it?
  phrasing_ops: 9
  slug: hihealth-accounting-projects-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to accounting teams
  name: hi.health Accounting Teams API
  phrasing_intents:
  - id: get-teams
    intent: List teams (cost centers)
    question: Which teams are set up as cost centers?
  - id: create-team
    intent: Create a team
    question: How do I add a new team as a cost center?
  - id: create-accounting-team-subscription
    intent: Subscribe to team callbacks
    question: How do I get webhook callbacks when teams change?
  - id: remove-accounting-team-subscription
    intent: Stop team callbacks
    question: How do I unsubscribe from team callback events?
  - id: update-team
    intent: Update a team
    question: Can I rename a team or change its cost center?
  - id: delete-team
    intent: Delete a team
    question: Do I need to deactivate a team before deleting it?
  - id: get-team
    intent: Get a team's details
    question: What are the details of a specific team?
  - id: assign-to-team
    intent: Add cardholders to a team
    question: How do I put cardholders into a team?
  phrasing_ops: 10
  slug: hihealth-accounting-teams-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to accounting transactions
  name: hi.health Accounting Transactions API
  phrasing_intents:
  - id: get-accounting-transactions-batch
    intent: Fetch accounting transactions for export
    question: How do I get the accounting split lines for my card transactions?
  - id: create-accounting-transaction-subscription
    intent: Subscribe to accounting transaction callbacks
    question: Can I get notified when accounting transactions change?
  - id: remove-accounting-transaction-subscription
    intent: Remove accounting transaction callbacks
    question: How do I stop accounting transaction webhooks?
  - id: update-custom-fields-on-accounting-transaction
    intent: Set custom fields on an accounting line
    question: How do I fill in our custom fields on an accounting transaction?
  - id: update-accounting-fields-on-accounting-transaction
    intent: Set G/L account, VAT rate or project on a line
    question: How do I assign a G/L account and VAT rate to a split line?
  phrasing_ops: 5
  slug: hihealth-accounting-transactions-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to beneficiaries
  name: hi.health Beneficiaries API
  phrasing_intents:
  - id: get-beneficiaries
    intent: List an organization's beneficiaries
    question: Who can my organization send external transfers to?
  - id: create-beneficiary
    intent: Add a beneficiary
    question: How do I add a new payee my company can transfer money to?
  - id: create-beneficiary-subscription
    intent: Subscribe to beneficiary callbacks
    question: Can I get webhooks when beneficiaries are created or changed?
  - id: remove-beneficiary-subscription
    intent: Remove beneficiary callbacks
    question: How do I stop beneficiary webhooks?
  - id: get-beneficiary-details
    intent: Get a beneficiary's details
    question: What information is stored about a specific payee?
  - id: update-beneficiary
    intent: Update a beneficiary's details
    question: How do I change a payee's address or contact email?
  - id: update-beneficiary-activation
    intent: Activate or deactivate a beneficiary
    question: Can I deactivate a payee without deleting them?
  - id: get-beneficiary-payment-details
    intent: List a beneficiary's bank details
    question: Which bank accounts are saved for this payee?
  phrasing_ops: 11
  slug: hihealth-beneficiaries-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to callbacks
  name: hi.health Callbacks API
  phrasing_intents:
  - id: search-callbacks
    intent: Search sent webhook callbacks
    question: Which webhook callbacks failed to deliver?
  - id: resend-callbacks
    intent: Resend webhook callbacks
    question: How do I re-deliver webhooks my server missed?
  - id: get-callback
    intent: Get a callback and its payload
    question: How do I see the payload of a specific callback for debugging?
  - id: get-callback-subscriptions
    intent: List my callback subscriptions
    question: Which callback events am I currently subscribed to?
  - id: bulk-upsert-subscriptions
    intent: Add multiple callback subscriptions
    question: Can I create several webhook subscriptions in one request?
  - id: get-callback-log
    intent: Search the callback log (deprecated)
    question: Is the older callback log endpoint still available?
  - id: get-callback-details
    intent: Get callback log details (deprecated)
    question: How do I read one entry from the deprecated callback log?
  - id: delete-subscription
    intent: Delete a callback subscription
    question: How do I delete one callback subscription by its ID?
  phrasing_ops: 8
  slug: hihealth-callbacks-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to card accounts
  name: hi.health Card Accounts API
  phrasing_intents:
  - id: get-card-accounts
    intent: List an organization's card accounts
    question: Which card accounts does my organization have?
  - id: create-card-account
    intent: Create a card account
    question: How do I open an additional card account in another currency?
  - id: get-card-accounts-available-currencies
    intent: List currencies available for new card accounts
    question: What currencies can I open a card account in?
  - id: create-card-account-subscription
    intent: Subscribe to card account callbacks
    question: Can I receive webhooks when card accounts change?
  - id: remove-card-account-subscription
    intent: Remove card account callbacks
    question: How do I unsubscribe from card account webhooks?
  - id: create-card-account-transfer
    intent: Move money between card accounts
    question: Can I move funds from one of our card accounts to another?
  - id: get-card-account-details
    intent: Get a card account's details
    question: What are the details of a specific card account?
  - id: update-card-account
    intent: Rename a card account
    question: How do I rename a card account?
  phrasing_ops: 11
  slug: hihealth-card-accounts-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to card controls
  name: hi.health Card Controls API
  phrasing_intents:
  - id: update-card-controls-by-card
    intent: Set a card's spending controls
    question: Can I restrict a card to certain countries or currencies?
  - id: get-card-controls-by-card
    intent: View a card's spending controls
    question: What merchant or country restrictions are set on a card?
  - id: create-card-control-subscription
    intent: Subscribe to card control callbacks
    question: How do I get webhook callbacks when card controls change?
  - id: remove-card-control-subscription
    intent: Stop card control callbacks
    question: How do I unsubscribe from card control callback events?
  - id: get-card-controls-supported-countries
    intent: List countries usable in card controls
    question: Which countries can I use in a country card control?
  - id: get-card-controls-supported-currencies
    intent: List currencies usable in card controls
    question: Which currencies can a currency card control use?
  phrasing_ops: 6
  slug: hihealth-card-controls-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to card copilots
  name: hi.health Card Copilots API
  phrasing_intents:
  - id: create-card-copilot-subscription
    intent: Subscribe to card copilot callbacks
    question: How do I get webhook callbacks when card copilots change?
  - id: remove-card-copilot-subscription
    intent: Stop card copilot callbacks
    question: How do I unsubscribe from card copilot callback events?
  - id: update-card-copilots
    intent: Set who co-manages a card
    question: How do I give colleagues copilot access to a card?
  - id: claim-card-as-copilot
    intent: Take over a card as its copilot
    question: Can a copilot become the new cardholder of a card?
  phrasing_ops: 4
  slug: hihealth-card-copilots-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to card limit requests
  name: hi.health Card Limit Requests API
  phrasing_intents:
  - id: list-card-limit-requests
    intent: List card limit requests
    question: Which card limit increase requests are pending?
  - id: create-card-limit-requests
    intent: Request a new card limit
    question: How do I ask for a higher spending limit on a card?
  - id: create-card-limit-request-subscriptions
    intent: Subscribe to card limit request callbacks
    question: Can I get notified when a card limit request is created or decided?
  - id: remove-card-limit-request-subscription
    intent: Remove card limit request callbacks
    question: How do I stop limit request webhooks?
  - id: get-card-limit-request-detail
    intent: Get a card limit request
    question: What's the status of a specific card limit request?
  - id: delete-card-limit-requests
    intent: Cancel a card limit request
    question: Can I withdraw a card limit request before it's decided?
  - id: approve-card-limit-requests
    intent: Approve a card limit request
    question: How do I approve a cardholder's limit request?
  - id: reject-card-limit-requests
    intent: Reject a card limit request
    question: How do I decline a cardholder's limit increase?
  phrasing_ops: 8
  slug: hihealth-card-limit-requests-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to card requests
  name: hi.health Card Requests API
  phrasing_intents:
  - id: get-card-requests
    intent: List card requests
    question: Which card requests are waiting for approval?
  - id: create-card-request
    intent: Request a card for a cardholder
    question: How do I submit a card request on behalf of a cardholder?
  - id: create-card-request-subscription
    intent: Subscribe to card request callbacks
    question: How do I get webhook callbacks when card requests change?
  - id: remove-card-request-subscription
    intent: Stop card request callbacks
    question: How do I unsubscribe from card request callback events?
  - id: get-card-request-details
    intent: Get a card request's details
    question: What did a specific card request ask for?
  - id: delete-card-request
    intent: Cancel a card request
    question: How do I withdraw a card request that's no longer needed?
  - id: approve-card-request
    intent: Approve a card request
    question: How do I approve a cardholder's card request?
  - id: reject-card-request
    intent: Reject a card request
    question: How do I decline a cardholder's card request?
  phrasing_ops: 8
  slug: hihealth-card-requests-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to card sensitive data
  name: hi.health Card Sensitive Data API
  phrasing_intents:
  - id: get-otp-for-pci-widget
    intent: Get a one-time code for the PCI widget
    question: How do I get an OTP to show card details in the PCI widget?
  - id: card-pan-and-cvv-pci-vault
    intent: Get full card number and CVV (PCI-DSS)
    question: As a PCI-DSS certified company, can I retrieve a card's full number and CVV directly?
  - id: get-card-pin
    intent: Get a physical card's PIN
    question: How can a cardholder see the PIN of their physical card?
  - id: card-pan-tokenized-from-pci-proxy
    intent: Get a tokenized card number via PCI proxy
    question: Can I use card numbers without being PCI-DSS compliant?
  phrasing_ops: 4
  slug: hihealth-card-sensitive-data-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to cardholders
  name: hi.health Cardholders API
  phrasing_intents:
  - id: list-cardholders
    intent: List cardholders
    question: Which cardholders does an organization have?
  - id: invite-cardholders
    intent: Invite a new cardholder by email
    question: How do I invite an employee to become a cardholder?
  - id: register-cardholders
    intent: Register an active cardholder directly
    question: Can I create an active cardholder without sending an invitation?
  - id: create-cardholder-subscription
    intent: Subscribe to cardholder callbacks
    question: How do I get webhook callbacks when cardholders change?
  - id: remove-cardholder-subscription
    intent: Stop cardholder callbacks
    question: How do I unsubscribe from cardholder callback events?
  - id: get-cardholder-details
    intent: Get a cardholder's details
    question: What details do you hold for a specific cardholder?
  - id: update-cardholders
    intent: Update a cardholder's details
    question: Can I change a cardholder's email or phone number?
  - id: deactivate-cardholder
    intent: Deactivate a cardholder and their cards
    question: What happens to a cardholder's cards when I deactivate them?
  phrasing_ops: 11
  slug: hihealth-cardholders-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to cards
  name: hi.health Cards API
  phrasing_intents:
  - id: get-cards
    intent: List cards in an organization
    question: Which cards has organization issued, filtered by status?
  - id: issue-card-with-cardholder
    intent: Issue a card and create its cardholder
    question: How do I issue a card to someone who isn't a cardholder yet?
  - id: get-available-cards
    intent: List card configs I can issue
    question: Which card configurations am I allowed to issue for an organization?
  - id: get-multiple-card-details
    intent: Get details for several cards at once
    question: Can I fetch details for many cards in one batch request?
  - id: issue-card-with-cardholder-instant
    intent: Instantly issue a card with a new cardholder
    question: Is there an instant way to issue a card together with a new cardholder?
  - id: issue-card-with-cardholder-instant-with-pci
    intent: Instantly issue card plus cardholder with PCI data
    question: As a PCI-DSS certified company, can I get card data back when instantly issuing a card with a new cardholder?
  - id: update-card-limit
    intent: Change a card's spending limit
    question: How do I raise the spending limit on an existing card?
  - id: load-cards-batch
    intent: Load money onto benefit cards
    question: How do I top up a batch of benefit cards with money?
  phrasing_ops: 28
  slug: hihealth-cards-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to cashback
  name: hi.health Cashback API
  phrasing_intents:
  - id: create-cashback-subscription
    intent: Subscribe to cashback callbacks
    question: Can I get notified about cashback events?
  - id: remove-cashback-subscription
    intent: Remove cashback callbacks
    question: How do I stop cashback webhooks?
  - id: get-cashback-amounts
    intent: Check an organization's cashback balance
    question: How much cashback has my company earned so far?
  - id: get-cashback-configuration
    intent: Get an organization's cashback configuration
    question: What cashback rates and settings apply to my organization?
  - id: get-cashback-history
    intent: List past cashback redemptions
    question: When did we last redeem cashback, and how much?
  - id: get-cashback-receipt
    intent: Download a cashback receipt PDF
    question: Can I get a PDF receipt for a cashback redemption?
  - id: redeem-cashback
    intent: Redeem cashback to a bank account
    question: How do I cash out earned cashback to our bank account?
  - id: get-cashback-transactions
    intent: Get cashback earned per transaction
    question: How much cashback did specific transactions earn?
  phrasing_ops: 8
  slug: hihealth-cashback-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to custom fields
  name: hi.health Custom Fields API
  phrasing_intents:
  - id: get-custom-fields
    intent: List transaction custom fields
    question: Which custom fields exist for tagging transactions?
  - id: create-custom-field
    intent: Create a transaction custom field
    question: How do I add a custom field to capture extra transaction data?
  - id: update-custom-field
    intent: Update a custom field
    question: Can I rename an existing custom field or change its status?
  - id: delete-custom-field
    intent: Delete a custom field
    question: Which custom fields am I allowed to delete?
  - id: get-custom-field-options
    intent: List options of a select custom field
    question: What options does a select-type custom field offer?
  - id: create-custom-field-option
    intent: Add an option to a select custom field
    question: How do I add a new choice to a select custom field?
  - id: update-custom-field-option
    intent: Update a custom field option
    question: Can I rename an option on a select custom field?
  - id: delete-custom-field-option
    intent: Delete a custom field option
    question: How do I remove a choice from a select custom field?
  phrasing_ops: 8
  slug: hihealth-custom-fields-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to external transfers
  name: hi.health External Transfers API
  phrasing_intents:
  - id: get-external-transfers
    intent: List external transfers
    question: Which outgoing payments to beneficiaries has my organization made?
  - id: create-external-transfer
    intent: Create a transfer to a beneficiary
    question: How do I pay a supplier from our account?
  - id: create-external-transfer-subscription
    intent: Subscribe to external transfer callbacks
    question: Can I get notified when an external transfer changes status?
  - id: remove-external-transfer-subscription
    intent: Remove external transfer callbacks
    question: How do I stop external transfer webhooks?
  - id: get-external-transfer-details
    intent: Get an external transfer's details
    question: What's the status of a specific outgoing transfer?
  - id: update-external-transfer
    intent: Edit an external transfer
    question: Can I change the amount or beneficiary of a transfer I've drafted?
  - id: update-external-transfer-status
    intent: Approve or reject an external transfer
    question: How do I approve a pending external transfer?
  - id: submit-external-transfer
    intent: Submit a draft transfer for processing
    question: How do I move a draft transfer forward to approval?
  phrasing_ops: 8
  slug: hihealth-external-transfers-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to identity verification
  name: hi.health Identity Verification API
  phrasing_intents:
  - id: list-identity-verifications
    intent: List identity verifications for a person
    question: Has this member or representative already been ID-verified?
  - id: start-identity-verification
    intent: Start an identity verification
    question: How do I kick off an ID check for a company representative?
  - id: stop-identity-verification
    intent: Stop an ongoing identity verification
    question: Can I stop an identity check that's still in progress?
  phrasing_ops: 3
  slug: hihealth-identity-verification-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for miscellaneous operations
  name: hi.health Misc API
  phrasing_intents:
  - id: create-lead
    intent: Refer a customer lead
    question: How do I refer a new customer as a partner?
  - id: activate-partner-organization-authorization
    intent: Activate data sharing with a customer
    question: How do I activate data sharing with an existing customer organization?
  - id: deactivate-partner-organization-authorization
    intent: Deactivate data sharing with a customer
    question: How do I stop sharing data with a customer organization?
  - id: get-payment-program
    intent: Get my partner payment program
    question: What payment program am I on as a partner?
  - id: get-partner-signing-jwks
    intent: Get the partner signing public key
    question: Where can I get the public key to verify partner signatures?
  - id: update-partner-settings
    intent: Update partner callback settings
    question: How do I configure callback settings for my partner account?
  phrasing_ops: 6
  slug: hihealth-misc-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to mobile wallet tokenization
  name: hi.health Mobile Wallet Tokenization API
  phrasing_intents:
  - id: get-mobile-wallet-tokenization
    intent: List mobile wallet tokens for a card
    question: Which phones have this card added to a mobile wallet?
  - id: create-mobile-wallet-tokenization-subscription
    intent: Subscribe to wallet tokenization callbacks
    question: Can I get notified when a card is added to a mobile wallet?
  - id: remove-mobile-wallet-tokenization-subscription
    intent: Remove wallet tokenization callbacks
    question: How do I stop mobile wallet webhooks?
  - id: get-mobile-wallet-tokenization-details
    intent: Get a mobile wallet token's details
    question: What are the details of a specific wallet token?
  phrasing_ops: 4
  slug: hihealth-mobile-wallet-tokenization-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to onboarding submissions, including submission lifecycle management, validation, callbacks, and reference data
  name: hi.health Onboarding Submissions API
  phrasing_intents:
  - id: create-onboarding-submission
    intent: Start an onboarding submission for an organization
    question: How do I open a draft onboarding submission for a company I'm onboarding?
  - id: list-onboarding-submissions
    intent: List onboarding submissions
    question: Which onboarding submissions are still waiting on a decision?
  - id: create-and-submit-onboarding-submission
    intent: Create and submit onboarding in one step
    question: Can I validate, create and submit an onboarding submission in a single call?
  - id: get-onboarding-reference-data-activity-codes
    intent: Look up valid industry activity codes
    question: Where do I get valid activity codes for the onboarding business classification?
  - id: get-onboarding-reference-data-industry
    intent: List industry types and subtypes
    question: What industry types and subtypes are accepted on an onboarding submission?
  - id: create-onboarding-submission-subscription
    intent: Subscribe to onboarding submission callbacks
    question: Can I get notified at my URL when an onboarding submission changes?
  - id: remove-onboarding-submission-subscription
    intent: Remove onboarding submission callbacks
    question: How do I stop receiving onboarding submission callbacks?
  - id: get-onboarding-submission
    intent: Check an onboarding submission's status
    question: What's the current status of my onboarding submission?
  phrasing_ops: 12
  slug: hihealth-onboarding-submissions-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to organizations
  name: hi.health Organizations API
  phrasing_intents:
  - id: list-organizations
    intent: List organizations
    question: Which organizations are onboarded under my partner account?
  - id: create-organization
    intent: Create an organization for onboarding
    question: How do I register a new company to onboard through a partner integration?
  - id: get-organization-details
    intent: Get an organization's details
    question: What details are stored about one organization?
  - id: update-organization
    intent: Update an organization
    question: How do I change an organization's billing email?
  - id: create-organization-subscription
    intent: Subscribe to organization callbacks
    question: Can I get notified when an organization's status changes?
  - id: remove-organization-subscription
    intent: Remove organization callbacks
    question: How do I stop organization webhooks?
  - id: get-organizations-external-bank-accounts
    intent: List an organization's own bank accounts
    question: Which external bank accounts does an organization have on file?
  - id: get-organization-external-bank-account
    intent: Get one external bank account
    question: Can I view a single external bank account of an organization?
  phrasing_ops: 9
  slug: hihealth-organizations-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to payments
  name: hi.health Payments API
  phrasing_intents:
  - id: get-payments
    intent: List an organization's payments
    question: Which card bill payments has my organization made?
  - id: create-payment-subscription
    intent: Subscribe to payment callbacks
    question: Can I get notified when a payment is made?
  - id: remove-payment-subscription
    intent: Remove payment callbacks
    question: How do I stop payment webhooks?
  - id: get-payments-detail
    intent: Get one payment's details
    question: What are the details of a specific payment?
  - id: update-payments-partner-submission-status-batch
    intent: Mark many payments as synced
    question: Can I mark a batch of payments as exported to my system?
  - id: update-payments-partner-submission-status
    intent: Mark one payment as synced
    question: How do I flag a single payment as exported?
  phrasing_ops: 6
  slug: hihealth-payments-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to receipt automatching
  name: hi.health Receipt Automatching API
  phrasing_intents:
  - id: upload-receipt-to-automatcher
    intent: Upload a receipt and auto-attach it
    question: Can I send a receipt without knowing which transaction it belongs to?
  - id: metadata-receipt-to-automatcher
    intent: Match receipt metadata to a transaction
    question: Can I find the transaction for a receipt using only its amount and date?
  - id: create-receipt-automatching-subscription
    intent: Subscribe to automatching callbacks
    question: Can I get notified when a receipt automatching task finishes?
  - id: remove-receipt-automatching-subscription
    intent: Remove automatching callbacks
    question: How do I stop automatching webhooks?
  - id: get-receipt-automatcher-status
    intent: Check a receipt automatching task
    question: Did my uploaded receipt get matched to a transaction yet?
  phrasing_ops: 5
  slug: hihealth-receipt-automatching-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to receipts
  name: hi.health Receipts API
  phrasing_intents:
  - id: get-receipts
    intent: List receipts on a transaction
    question: Which receipts are attached to a transaction?
  - id: upload-receipt
    intent: Attach a receipt to a transaction
    question: How do I upload a receipt to a specific transaction?
  - id: create-receipt-subscription
    intent: Subscribe to receipt callbacks
    question: Can I be notified when receipts are uploaded?
  - id: remove-receipt-subscription
    intent: Remove receipt callbacks
    question: How do I stop receipt webhooks?
  - id: get-receipt-detail
    intent: Get a receipt's metadata
    question: What metadata is stored for a particular receipt?
  - id: delete-receipt
    intent: Delete a receipt
    question: How do I remove a wrong receipt from a transaction?
  - id: receipt-original
    intent: Download a receipt's original file
    question: Can I download the receipt exactly as it was uploaded?
  - id: receipt-as-pdf
    intent: Download a receipt as PDF
    question: Can I get any receipt converted to a PDF?
  phrasing_ops: 10
  slug: hihealth-receipts-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to statements
  name: hi.health Statements API
  phrasing_intents:
  - id: get-statements
    intent: List card statements
    question: Which statements exist for an organization?
  - id: get-statement-csv
    intent: Export statement data as CSV
    question: Can I export statement data for a date range as CSV?
  - id: create-statement-subscription
    intent: Subscribe to statement callbacks
    question: How do I get webhook callbacks when statements change?
  - id: remove-statement-subscription
    intent: Stop statement callbacks
    question: How do I unsubscribe from statement callback events?
  - id: get-statement-detail
    intent: Get a statement's details
    question: What's in a specific statement?
  - id: get-statementPDF
    intent: Download a statement PDF
    question: How do I download a statement as a PDF?
  phrasing_ops: 6
  slug: hihealth-statements-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to test data generation
  name: hi.health Test Data Generator (Sandbox-only) API
  slug: hihealth-test-data-generator-sandbox-only-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to transactions
  name: hi.health Transactions API
  phrasing_intents:
  - id: get-transactions
    intent: List an organization's card transactions
    question: Which card transactions haven't we synced to our system yet?
  - id: get-transactions-detail-batch
    intent: Fetch details for many transactions at once
    question: Can I pull full details for a batch of transaction IDs in one request?
  - id: update-transaction-partner-submission-status-batch
    intent: Mark many transactions as synced
    question: Can I mark a batch of transactions as exported to my system at once?
  - id: create-transaction-subscription
    intent: Subscribe to transaction callbacks
    question: Can I get a webhook every time a card transaction happens?
  - id: remove-transaction-subscription
    intent: Remove transaction callbacks
    question: How do I stop transaction webhooks?
  - id: get-transactions-detail
    intent: Get one transaction's details
    question: What are the full details of a single card transaction?
  - id: update-transaction-category
    intent: Recategorize a transaction
    question: How do I change the category of a card transaction?
  - id: update-transaction-comment
    intent: Comment on a transaction
    question: How do I add or change a note on a card transaction?
  phrasing_ops: 11
  slug: hihealth-transactions-api
- baseURL: https://partner-api.getpliant.com/api/
  baseurl_source: declared
  description: This tag is for operations related to Verification of Payee (VoP) — name-check service mandatory under the SEPA Instant Payments Regulation
  name: hi.health Verification of Payee API
  phrasing_intents:
  - id: create-vop-verification
    intent: Verify a payee's name matches their account
    question: Can I check a bank account belongs to the named company before paying?
  - id: get-vop-verification
    intent: Get a payee verification result
    question: What was the result of a payee verification I ran earlier?
  phrasing_ops: 2
  slug: hihealth-verification-of-payee-api
artifact_total: 50
asyncapis:
- description: ''
  name: Hihealth Webhooks
  slug: hihealth-webhooks
common:
- group: other
  href: https://artifacts.apis.io/hihealth/capabilities/hihealth-capability-edges.yml
  title: hi.health Business Capability Map
  type: CapabilityMap
  url: capabilities/hihealth-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/hihealth/plans/hihealth-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hihealth-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/hihealth/agentic-access/hihealth-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hihealth-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/hihealth/rules/hihealth-rules.yml
  title: ''
  type: Spectral
  url: rules/hihealth-rules.yml
- group: design
  href: https://artifacts.apis.io/hihealth/json-ld/hihealth-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hihealth-context.jsonld
- group: design
  href: https://artifacts.apis.io/hihealth/vocabulary/hihealth-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hihealth-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hihealth/data-model/hihealth-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hihealth-data-model.yml
- group: design
  href: https://artifacts.apis.io/hihealth/conventions/hihealth-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hihealth-conventions.yml
- group: other
  href: https://artifacts.apis.io/hihealth/hosts/hihealth-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hihealth-hosts.yml
- group: other
  href: https://artifacts.apis.io/hihealth/vendors/hihealth-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hihealth-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.getpliant.com/en/press
- group: company
  title: ''
  type: Blog
  url: https://getpliant.com/en/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://getpliant.com/en/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.getpliant.com/?language=en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getpliant.com/en/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getpliant.com/en/imprint
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getpliant
- group: company
  title: ''
  type: Website
  url: https://www.getpliant.com/en/industry/insurance-payments/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://partner.getpliant.com/
- group: docs
  title: ''
  type: Documentation
  url: https://partner.getpliant.com/
- group: docs
  title: ''
  type: APIReference
  url: https://partner.getpliant.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://partner.getpliant.com/docs/introduction.md
- group: operate
  title: ''
  type: Support
  url: https://help.getpliant.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://help.getpliant.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://partner.getpliant.com/docs/versioning.md
- group: auth
  href: https://artifacts.apis.io/hihealth/authentication/hihealth-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hihealth-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hihealth/scopes/hihealth-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hihealth-scopes.yml
- group: design
  href: https://artifacts.apis.io/hihealth/conventions/hihealth-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hihealth-conventions.yml
- group: operate
  href: https://artifacts.apis.io/hihealth/rate-limits/hihealth-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hihealth-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/hihealth/errors/hihealth-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hihealth-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hihealth/lifecycle/hihealth-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hihealth-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/hihealth/sandbox/hihealth-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/hihealth-sandbox.yml
- group: design
  href: https://artifacts.apis.io/hihealth/asyncapi/hihealth-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hihealth-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/hihealth/mcp/hihealth-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hihealth-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hihealth/llms/hihealth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hihealth-llms.txt
- group: agent
  href: https://artifacts.apis.io/hihealth/well-known/hihealth-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hihealth-well-known.yml
- group: auth
  href: https://artifacts.apis.io/hihealth/well-known/hihealth-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hihealth-security.txt
- group: auth
  href: https://artifacts.apis.io/hihealth/security/hihealth-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hihealth-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.getpliant.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/hihealth/security/hihealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hihealth-domain-security.yml
- group: design
  href: https://artifacts.apis.io/hihealth/conformance/hihealth-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hihealth-conformance.yml
- group: auth
  href: https://artifacts.apis.io/hihealth/conformance/hihealth-conformance.yml
  title: ''
  type: Compliance
  url: conformance/hihealth-conformance.yml
- group: operate
  href: https://artifacts.apis.io/hihealth/changelog/hihealth-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hihealth-changelog.yml
created: '2026-07-17'
description: 'hi.health is a cashless, real-time claims and payments platform for the insurance industry, now operated as "hi.health by Pliant" after joining Pliant. It replaces legacy reimbursement models with instantly issued virtual and physical cards whose spend is programmatically controlled per policy, merchant, currency and country. Members pay nothing upfront: eligible claims are settled in real time at the point of care across health, home, travel, corporate and auto insurance lines, and structured transaction data is streamed back to insurers for dashboards, reconciliation and fraud prevention. The developer surface is Pliant''s PCI-DSS-certified Cards-as-a-Service (CaaS) and Pro API: OAuth2 client-credentials access, asynchronous callback/webhook events, and a full sandbox, which partners embed to issue and manage cards, cardholders, transactions, receipts, payments and external transfers.'
finops:
- has_sources: true
  method: derived
  name: hi.health Finops
  primary_unit: ''
  service_category: ''
  slug: hihealth-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hihealth.png
json_schemas:
- name: CardDetailBatch
  property_count: 47
  slug: hihealth-card-detail-batch
- name: CardDetail
  property_count: 40
  slug: hihealth-card-detail
- name: OrganizationCreate
  property_count: 12
  slug: hihealth-organization-create
- name: OrganizationDetail
  property_count: 32
  slug: hihealth-organization-detail
- name: TransactionDetailBatch
  property_count: 37
  slug: hihealth-transaction-detail-batch
- name: TransactionDetail
  property_count: 35
  slug: hihealth-transaction-detail
jsonld:
- class_count: 120
  name: Hihealth Context
  property_count: 321
  slug: hihealth-context
layout: provider
mcp_servers:
- description: Remote MCP server at partner.getpliant.com.
  name: hi.health MCP Server
  slug: hihealth-mcp-yml
modified: '2026-07-19'
name: hi.health
nav: Providers
network: true
overview: 'hi.health publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Access Links API, Account Entries API, Accounting Projects API, and 29 more. Tagged areas include Company, Insurance, Payments, Cards, and Fintech.


  The hi.health catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  hi.health''s developer surface includes engineering blog, pricing, signup flow, documentation, API reference, getting-started guide, support, and 36 more developer resources.'
plans:
- name: hi.health Plans Pricing
  plan_count: 3
  slug: hihealth-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 1
  name: hi.health Rate Limits
  slug: hihealth-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: hi.health API Rules
  rule_count: 16
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 3
  slug: hihealth-rules
scopes:
- name: hi.health Scopes
  scope_count: 3
  slug: hihealth-scopes
  summary_line: 3 scopes
score:
  band: exemplar
  composite: 68.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.55
      facet: regulatory
      mean: 16.6
      score: 40.3
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 62.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.37
  coverage:
    artifact_dirs: 37
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 35.6
    contract_quality: 77.6
    developer_ergonomics: 53.5
    discoverability: 76.7
    operational_transparency: 66.7
  previous_composite: 68.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 30
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 40.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/hihealth/hihealth-2026-07-25T221215.png
security:
- kind: authentication
  name: hi.health Authentication
  slug: hihealth-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: hi.health Domain Security
  slug: hihealth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: hi.health Vulnerability Disclosure
  slug: hihealth-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: hihealth
tags:
- Company
- Insurance
- Payments
- Cards
- Fintech
- Health
- Cards-as-a-Service
- Embedded Finance
- Reimbursement
- Claims
website: https://www.getpliant.com/en/industry/insurance-payments/
---
