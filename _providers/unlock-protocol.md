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
    agent_skills: documented
    agentic_access: false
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL subgraphs deployed on The Graph for each Unlock Protocol network, indexing locks, keys, and protocol data from the smart contracts. Unlock hosts a development endpoint per chain; production us
  name: Unlock Subgraphs (GraphQL)
  slug: unlock-subgraphs-graphql
- baseURL: https://locksmith.unlock-protocol.com
  baseurl_source: declared
  description: The Applications API from Unlock Protocol — 3 operation(s) for applications.
  name: Unlock Protocol Applications API
  phrasing_intents:
  - id: applications
    intent: List my Locksmith applications
    question: Which applications have I created in Locksmith?
  - id: createApplication
    intent: Create a Locksmith application
    question: How do I create a new application in Locksmith?
  - id: deleteApplication
    intent: Delete a Locksmith application
    question: How do I delete an application I no longer use?
  - id: updateApplication
    intent: Update a Locksmith application
    question: Can I rename an existing Locksmith application?
  phrasing_ops: 4
  slug: unlock-protocol-applications-api
- baseURL: https://locksmith.unlock-protocol.com
  baseurl_source: declared
  description: The Auth API from Unlock Protocol — 6 operation(s) for auth.
  name: Unlock Protocol Auth API
  phrasing_intents:
  - id: nonce
    intent: Get a sign-in nonce
    question: How do I get a unique nonce for signing in with my Ethereum wallet?
  - id: login
    intent: Sign in with Ethereum
    question: How do I sign in to Locksmith using a message signed by my Ethereum wallet?
  - id: loginWithPrivy
    intent: Log in with a Privy access token
    question: How do I authenticate a user with a Privy access token?
  - id: logout
    intent: Log out of Locksmith
    question: How do I log out of Locksmith and invalidate all my session tokens?
  - id: revoke
    intent: Invalidate a session
    question: How do I invalidate a single session without logging out?
  - id: user
    intent: Get the current user's account details
    question: Which account is the user signed in with?
  phrasing_ops: 6
  slug: unlock-protocol-auth-api
- baseURL: https://locksmith.unlock-protocol.com
  baseurl_source: declared
  description: The Captcha API from Unlock Protocol — 1 operation(s) for captcha.
  name: Unlock Protocol Captcha API
  phrasing_intents:
  - id: getDataForRecipientsAndCaptcha
    intent: Get captcha data for recipients
    question: How do I get the captcha data needed to unlock a lock for recipients?
  phrasing_ops: 1
  slug: unlock-protocol-captcha-api
- baseURL: https://locksmith.unlock-protocol.com
  baseurl_source: declared
  description: The Certificate API from Unlock Protocol — 1 operation(s) for certificate.
  name: Unlock Protocol Certificate API
  phrasing_intents:
  - id: generateCertificate
    intent: Generate a certificate for a key
    question: How do I generate a certificate for a specific key on a lock?
  phrasing_ops: 1
  slug: unlock-protocol-certificate-api
- baseURL: https://locksmith.unlock-protocol.com
  baseurl_source: declared
  description: The Charges API from Unlock Protocol — 1 operation(s) for charges.
  name: Unlock Protocol Charges API
  phrasing_intents:
  - id: getChargesForLock
    intent: Get the price breakdown for a lock
    question: What would a member pay to purchase a key on a lock, including fees?
  phrasing_ops: 1
  slug: unlock-protocol-charges-api
- baseURL: https://locksmith.unlock-protocol.com
  baseurl_source: declared
  description: The Checkout API from Unlock Protocol — 2 operation(s) for checkout.
  name: Unlock Protocol Checkout API
  phrasing_intents:
  - id: deleteCheckoutConfig
    intent: Delete a checkout configuration
    question: Can I delete a checkout config I no longer use?
  - id: getCheckoutConfig
    intent: Get a checkout configuration
    question: What does a particular checkout config contain?
  - id: updateCheckoutConfig
    intent: Create or update a checkout configuration
    question: How do I create a new checkout config?
  - id: listCheckoutConfigs
    intent: List checkout configurations
    question: Which checkout configs have I created?
  phrasing_ops: 4
  slug: unlock-protocol-checkout-api
- baseURL: https://locksmith.unlock-protocol.com
  baseurl_source: declared
  description: The Claim API from Unlock Protocol — 2 operation(s) for claim.
  name: Unlock Protocol Claim API
  phrasing_intents:
  - id: claim
    intent: Claim a membership key for a lock
    question: How do I claim a membership key for a lock on a network?
  - id: checkClaim
    intent: Check if a lock claim is possible
    question: Can I check whether a membership key can be claimed for a lock?
  phrasing_ops: 2
  slug: unlock-protocol-claim-api
- baseURL: https://locksmith.unlock-protocol.com
  baseurl_source: declared
  description: The Contracts API from Unlock Protocol — 1 operation(s) for contracts.
  name: Unlock Protocol Contracts API
  phrasing_intents:
  - id: createLockContract
    intent: Create a lock contract
    question: How do I create a new lock contract on a network?
  phrasing_ops: 1
  slug: unlock-protocol-contracts-api
- baseURL: https://locksmith.unlock-protocol.com
  baseurl_source: declared
  description: The Credit Card Details API from Unlock Protocol — 1 operation(s) for credit card details.
  name: Unlock Protocol Credit Card Details API
  phrasing_intents:
  - id: isCardPaymentEnabledForLock
    intent: Check if a lock accepts credit card payments
    question: Can members pay for a lock with a credit card?
  phrasing_ops: 1
  slug: unlock-protocol-credit-card-details-api
- baseURL: https://locksmith.unlock-protocol.com
  baseurl_source: declared
  description: The Email API from Unlock Protocol — 3 operation(s) for email.
  name: Unlock Protocol Email API
  phrasing_intents:
  - id: getCustomEmailContent
    intent: Get a lock's custom email template
    question: What custom email content is set for a lock on a given network?
  - id: saveCustomEmailContent
    intent: Save custom email text for a lock template
    question: How do I change the personalized text in a lock's welcome email?
  - id: sendCustomEmail
    intent: Send a custom email to a lock's recipients
    question: How do I send a custom email to a lock's members?
  - id: sendEventInvites
    intent: Send event invites to a list of recipients
    question: How do I invite people to an event?
  phrasing_ops: 4
  slug: unlock-protocol-email-api
- baseURL: https://locksmith.unlock-protocol.com
  baseurl_source: declared
  description: The Email Subscriptions API from Unlock Protocol — 2 operation(s) for email subscriptions.
  name: Unlock Protocol Email Subscriptions API
  phrasing_intents:
  - id: unsubscribeEmail
    intent: Unsubscribe an email from a lock
    question: How do I stop email notifications going to a subscriber of a lock?
  - id: reSubscribeEmail
    intent: Resubscribe an email to a lock
    question: How do I bring back email notifications for a subscriber of a lock?
  phrasing_ops: 2
  slug: unlock-protocol-email-subscriptions-api
- baseURL: https://locksmith.unlock-protocol.com
  baseurl_source: declared
  description: The Event Collection API from Unlock Protocol — 9 operation(s) for event collection.
  name: Unlock Protocol Event Collection API
  phrasing_intents:
  - id: createEventCollection
    intent: Create an event collection
    question: How do I create a new event collection with a cover image and managers?
  - id: getEventCollection
    intent: Get an event collection
    question: What are the details of an event collection?
  - id: updateEventCollection
    intent: Update an event collection
    question: How do I rename an event collection or change its managers?
  - id: addEventToCollection
    intent: Add an event to an event collection
    question: How do I add an event to an existing event collection?
  - id: getEventsInCollection
    intent: List events in an event collection
    question: Which events are in a given event collection?
  - id: removeEventFromCollection
    intent: Remove one event from an event collection
    question: How do I take a single event out of an event collection?
  - id: addManagerToEventCollection
    intent: Add a manager to an event collection
    question: How do I add a new manager to an event collection?
  - id: removeManagerFromEventCollection
    intent: Remove a manager from an event collection
    question: How do I take away manager access from someone?
  phrasing_ops: 13
  slug: unlock-protocol-event-collection-api
- baseURL: https://locksmith.unlock-protocol.com
  baseurl_source: declared
  description: The Events API from Unlock Protocol — 9 operation(s) for events.
  name: Unlock Protocol Events API
  phrasing_intents:
  - id: eventVerifiers
    intent: List an event's verifiers
    question: Who is authorized to verify tickets for my event?
  - id: addEventVerifier
    intent: Add a verifier to an event
    question: How do I add a new address as a ticket verifier for an event?
  - id: deleteEventVerifier
    intent: Remove a verifier from an event
    question: Can I take away someone's ticket verification rights on an event?
  - id: approveRefunds
    intent: Approve refunds for an event
    question: How do I approve refunds for tickets sold through an event?
  - id: approvedRefunds
    intent: Get a refund's Merkle proof
    question: Where do I get the Merkle proof for an approved refund?
  - id: getEventDetails
    intent: Get an event's details from its lock
    question: How do I read the details of an event from its lock address?
  - id: saveEventData
    intent: Save event data
    question: Can I save event data that isn't tied to a lock?
  - id: updateEventData
    intent: Update an event's data
    question: How do I change the status or checkout config of an event?
  phrasing_ops: 10
  slug: unlock-protocol-events-api
- baseURL: https://locksmith.unlock-protocol.com
  baseurl_source: declared
  description: The Hooks API from Unlock Protocol — 2 operation(s) for hooks.
  name: Unlock Protocol Hooks API
  phrasing_intents:
  - id: getDataForRecipientsAndGuild
    intent: Get data for recipients and guild
    question: How do I get the guild data for a list of recipients on a lock?
  - id: getDataForRecipientsAndGitcoinPassport
    intent: Get data for recipients and Gitcoin Passport
    question: How do I get the Gitcoin Passport score for recipients on a lock?
  phrasing_ops: 2
  slug: unlock-protocol-hooks-api
- baseURL: https://locksmith.unlock-protocol.com
  baseurl_source: declared
  description: The Images API from Unlock Protocol — 1 operation(s) for images.
  name: Unlock Protocol Images API
  phrasing_intents:
  - id: uploadImages
    intent: Upload images to Locksmith
    question: How do I upload images so they can be used in ticketing?
  phrasing_ops: 1
  slug: unlock-protocol-images-api
- baseURL: https://locksmith.unlock-protocol.com
  baseurl_source: declared
  description: The Lock API from Unlock Protocol — 2 operation(s) for lock.
  name: Unlock Protocol Lock API
  phrasing_intents:
  - id: disconnectStripe
    intent: Disconnect a lock's Stripe account
    question: How do I disconnect Stripe from a lock?
  - id: getLockStripeConnectionDetails
    intent: Get a lock's Stripe connection details
    question: Is a lock connected to Stripe, and on which network?
  phrasing_ops: 2
  slug: unlock-protocol-lock-api
- baseURL: https://locksmith.unlock-protocol.com
  baseurl_source: declared
  description: The Lock Settings API from Unlock Protocol — 2 operation(s) for lock settings.
  name: Unlock Protocol Lock Settings API
  phrasing_intents:
  - id: getLockSettingsBySlug
    intent: Get a lock's settings by slug
    question: What settings are saved for a lock with a given slug?
  - id: getLockSettings
    intent: Get a lock's settings by network and address
    question: How do I fetch the settings of a lock on a specific network?
  - id: saveLockSetting
    intent: Save a lock's settings
    question: How do I change the settings of an existing lock?
  phrasing_ops: 3
  slug: unlock-protocol-lock-settings-api
- baseURL: https://locksmith.unlock-protocol.com
  baseurl_source: declared
  description: The Locks API from Unlock Protocol — 4 operation(s) for locks.
  name: Unlock Protocol Locks API
  phrasing_intents:
  - id: keys
    intent: List keys of a lock (legacy)
    question: How do I look up who holds a key to a lock on a network?
  - id: keysByPage
    intent: Search a lock's keys
    question: How do I find which keys were minted in a specific lock on Ethereum?
  - id: exportKeys
    intent: Export all keys of a lock
    question: How do I download every key for a lock at once?
  - id: getExportedKeys
    intent: Get a key export job's result
    question: Has my key export finished, and where do I get the file?
  phrasing_ops: 4
  slug: unlock-protocol-locks-api
- baseURL: https://locksmith.unlock-protocol.com
  baseurl_source: declared
  description: The Merkle Tree API from Unlock Protocol — 1 operation(s) for merkle tree.
  name: Unlock Protocol Merkle Tree API
  phrasing_intents:
  - id: saveMerkleTree
    intent: Save a Merkle tree for a list of addresses
    question: How do I save a Merkle tree from a list of addresses?
  phrasing_ops: 1
  slug: unlock-protocol-merkle-tree-api
- baseURL: https://locksmith.unlock-protocol.com
  baseurl_source: declared
  description: The Metadata API from Unlock Protocol — 4 operation(s) for metadata.
  name: Unlock Protocol Metadata API
  phrasing_intents:
  - id: lockMetadata
    intent: Get a lock's metadata
    question: What metadata is stored on a lock?
  - id: updateLockMetadata
    intent: Update or create a lock's metadata
    question: How do I set metadata on a lock?
  - id: keyMetadata
    intent: Get a key's metadata
    question: What metadata is stored on a key?
  - id: updateKeyMetadata
    intent: Update or create a key's metadata
    question: How do I set metadata on a key?
  - id: updateUserMetadata
    intent: Update or create a user's metadata on a lock
    question: How do I set metadata for a user on a lock?
  - id: getUserMetadata
    intent: Get a user's metadata on a lock
    question: What metadata is stored for a user on a lock?
  - id: updateUsersMetadata
    intent: Bulk update metadata for several users
    question: Can I update metadata for many users in one call?
  phrasing_ops: 7
  slug: unlock-protocol-metadata-api
- baseURL: https://locksmith.unlock-protocol.com
  baseurl_source: declared
  description: The Pass API from Unlock Protocol — 2 operation(s) for pass.
  name: Unlock Protocol Pass API
  phrasing_intents:
  - id: generateAppleWalletPass
    intent: Get an Apple Wallet pass for a key
    question: How do I get an Apple Wallet pass for a member's key on a lock?
  - id: generateGoogleWalletPass
    intent: Get a Google Wallet pass for a key
    question: How do I get a Google Wallet pass for a member's key on a lock?
  phrasing_ops: 2
  slug: unlock-protocol-pass-api
- baseURL: https://locksmith.unlock-protocol.com
  baseurl_source: declared
  description: The Price API from Unlock Protocol — 1 operation(s) for price.
  name: Unlock Protocol Price API
  phrasing_intents:
  - id: price
    intent: Get the price of a token on a network
    question: How much would it cost to buy a certain amount of tokens on a given network?
  phrasing_ops: 1
  slug: unlock-protocol-price-api
- baseURL: https://locksmith.unlock-protocol.com
  baseurl_source: declared
  description: The Privy API from Unlock Protocol — 1 operation(s) for privy.
  name: Unlock Protocol Privy API
  phrasing_intents:
  - id: checkPrivyUser
    intent: Check whether a user exists in Privy
    question: Has a user with this email or wallet address already signed up in Privy?
  phrasing_ops: 1
  slug: unlock-protocol-privy-api
- baseURL: https://locksmith.unlock-protocol.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Purchase API from Unlock Protocol — 6 operation(s) for purchase.
  name: Unlock Protocol Purchase API
  phrasing_intents:
  - id: balance
    intent: Check my purchase balance
    question: How much do I have left on my purchase balance?
  - id: purchase
    intent: Buy a membership with a Stripe token
    question: How do I buy a membership for a lock with a Stripe token?
  - id: setupPayment
    intent: Set up a payment method for a user
    question: How do I set up a payment method for a user?
  - id: listPaymentMethods
    intent: List a user's saved payment methods
    question: Which payment methods are saved for this user?
  - id: removePaymentMethods
    intent: Remove all saved payment methods
    question: How do I clear every saved payment method for a user?
  - id: capturePurchase
    intent: Capture a pending purchase
    question: How do I capture a purchase that's already been created?
  phrasing_ops: 6
  slug: unlock-protocol-purchase-api
- baseURL: https://locksmith.unlock-protocol.com
  baseurl_source: declared
  description: The Receipts API from Unlock Protocol — 4 operation(s) for receipts.
  name: Unlock Protocol Receipts API
  phrasing_intents:
  - id: getReceiptsStatus
    intent: Check receipt generation status for a lock
    question: Has the receipt generation finished for my lock?
  - id: createDownloadReceiptsRequest
    intent: Request a ZIP of all receipts for a lock
    question: How do I get every receipt for a lock as one ZIP file?
  - id: downloadReceipts
    intent: Download the ZIP of all receipts for a lock
    question: Where do I download the ZIP file of all receipts for a lock?
  - id: getReceipts
    intent: List all receipts for a lock
    question: What receipts have been issued for a lock?
  - id: getReceipt
    intent: Get one receipt for a lock
    question: Can I look up a single receipt by its hash?
  - id: saveReceipt
    intent: Record purchaser details on a receipt
    question: How do I save the purchaser's details on a receipt?
  phrasing_ops: 6
  slug: unlock-protocol-receipts-api
- baseURL: https://locksmith.unlock-protocol.com
  baseurl_source: declared
  description: The Receipts Base API from Unlock Protocol — 1 operation(s) for receipts base.
  name: Unlock Protocol Receipts Base API
  phrasing_intents:
  - id: getReceiptsBase
    intent: Get a lock's receipts base
    question: Where are the receipts base details for a lock on a given network?
  - id: saveReceiptsBase
    intent: Save a lock's receipts base
    question: How do I set the receipts base for a lock on a network?
  phrasing_ops: 2
  slug: unlock-protocol-receipts-base-api
- baseURL: https://locksmith.unlock-protocol.com
  baseurl_source: declared
  description: The Rsvp API from Unlock Protocol — 5 operation(s) for rsvp.
  name: Unlock Protocol Rsvp API
  phrasing_intents:
  - id: rsvp
    intent: Apply to attend an event
    question: How do I apply to attend an event through a lock?
  - id: approveRsvp
    intent: Approve one attendee to an event
    question: How do I approve a single attendee to an event?
  - id: denyRsvp
    intent: Deny one attendee to an event
    question: How do I deny a single attendee from attending an event?
  - id: approveAttendeesRsvp
    intent: Approve attendees to an event
    question: How do I approve specific attendees to an event on a lock?
  - id: denyAttendeesRsvp
    intent: Deny attendees from an event
    question: Can I block attendees from an event without airdropping?
  phrasing_ops: 5
  slug: unlock-protocol-rsvp-api
- baseURL: https://locksmith.unlock-protocol.com
  baseurl_source: declared
  description: The Stripe API from Unlock Protocol — 2 operation(s) for stripe.
  name: Unlock Protocol Stripe API
  phrasing_intents:
  - id: connectStripeAccount
    intent: Connect a Stripe account to a lock
    question: How do I connect my Stripe account to a lock so members can pay with cards?
  - id: getStripeConnections
    intent: List locks connected to Stripe
    question: Which locks on my account have a Stripe account connected?
  phrasing_ops: 2
  slug: unlock-protocol-stripe-api
- baseURL: https://locksmith.unlock-protocol.com
  baseurl_source: declared
  description: The Subscriptions API from Unlock Protocol — 1 operation(s) for subscriptions.
  name: Unlock Protocol Subscriptions API
  phrasing_intents:
  - id: cancelSubscription
    intent: Cancel a subscription
    question: How do I cancel a subscriber's subscription?
  - id: getSubscription
    intent: Get a subscription by key
    question: What is the status of a subscription tied to a key?
  phrasing_ops: 2
  slug: unlock-protocol-subscriptions-api
- baseURL: https://locksmith.unlock-protocol.com
  baseurl_source: declared
  description: The Ticket API from Unlock Protocol — 9 operation(s) for ticket.
  name: Unlock Protocol Ticket API
  phrasing_intents:
  - id: signTicket
    intent: Sign a ticket for a lock key
    question: How do I get a signature proving a lock key ticket is valid?
  - id: checkTicket
    intent: Mark a lock key ticket as checked in
    question: How do I check a member into a lock using their key ticket?
  - id: checkEventTicket
    intent: Check in an event ticket
    question: How do I check a guest into an event with their ticket?
  - id: getEventTicket
    intent: Get an event ticket
    question: What does a guest's event ticket contain?
  - id: emailTicket
    intent: Email a ticket to a guest
    question: How do I email a guest their ticket?
  - id: ticketQRCode
    intent: Get a ticket's QR code
    question: What does the QR code on a ticket look like?
  - id: ticketVerificationUrl
    intent: Get a ticket's verification URL
    question: Where can a guest verify their ticket?
  - id: generateTicket
    intent: Generate a ticket for a key
    question: How do I generate a ticket for a lock key?
  phrasing_ops: 9
  slug: unlock-protocol-ticket-api
- baseURL: https://locksmith.unlock-protocol.com
  baseurl_source: declared
  description: The Transfer API from Unlock Protocol — 2 operation(s) for transfer.
  name: Unlock Protocol Transfer API
  phrasing_intents:
  - id: createTransferCode
    intent: Create a transfer code for an airdropped key
    question: How do I let someone else take over an airdropped key?
  - id: transferDone
    intent: Finalize a key transfer to a recipient
    question: How do I finish transferring a key to someone else?
  phrasing_ops: 2
  slug: unlock-protocol-transfer-api
- baseURL: https://locksmith.unlock-protocol.com
  baseurl_source: declared
  description: The Users API from Unlock Protocol — 8 operation(s) for users.
  name: Unlock Protocol Users API
  phrasing_intents:
  - id: getWaasToken
    intent: Get a Coinbase WAAS token for a user
    question: How do I get a Coinbase Wallet Access Service token for a user by email?
  - id: getUserAccountType
    intent: Check a user's account type
    question: What type of account does a user have?
  - id: sendVerificationCode
    intent: Send a verification code to a user's email
    question: How do I resend a verification code to a user's email?
  - id: verifyEmailCode
    intent: Verify a user's email verification code
    question: How do I confirm the code a user received in their email?
  - id: updateUserEncryptedPrivateKey
    intent: Update a user's encrypted private key
    question: How do I rotate a user's encrypted private key?
  - id: getUserPrivateKey
    intent: Get a user's private key
    question: How do I retrieve a user's private key from their email?
  - id: getUserRecoveryPhrase
    intent: Get a user's recovery phrase
    question: How do I recover a user's wallet recovery phrase?
  - id: ejectUser
    intent: Eject a user from the wallet
    question: How do I remove a user from their wallet?
  phrasing_ops: 8
  slug: unlock-protocol-users-api
- baseURL: https://locksmith.unlock-protocol.com
  baseurl_source: declared
  description: The Verifier API from Unlock Protocol — 3 operation(s) for verifier.
  name: Unlock Protocol Verifier API
  phrasing_intents:
  - id: verifiers
    intent: List verifiers for a lock
    question: Which addresses are set up as verifiers for a lock?
  - id: createVerifier
    intent: Add a verifier to a lock
    question: How do I add a new address as a verifier for a lock?
  - id: deleteVerifier
    intent: Remove a verifier from a lock
    question: How do I stop an address from verifying a lock?
  - id: verifier
    intent: Check if an address verifies a lock
    question: Is a particular address already a verifier of my lock?
  phrasing_ops: 4
  slug: unlock-protocol-verifier-api
artifact_total: 74
asyncapis:
- description: ''
  name: Unlock Protocol Websub Webhooks
  slug: unlock-protocol-websub-webhooks
collections:
- collection_type: open
  name: Unlock Locksmith Applications API
  slug: open-unlock-protocol-applications-api
- collection_type: open
  name: Unlock Locksmith Applications Auth API
  slug: open-unlock-protocol-auth-api
- collection_type: open
  name: Unlock Locksmith Applications Captcha API
  slug: open-unlock-protocol-captcha-api
- collection_type: open
  name: Unlock Locksmith Applications Certificate API
  slug: open-unlock-protocol-certificate-api
- collection_type: open
  name: Unlock Locksmith Applications Charges API
  slug: open-unlock-protocol-charges-api
- collection_type: open
  name: Unlock Locksmith Applications Checkout API
  slug: open-unlock-protocol-checkout-api
- collection_type: open
  name: Unlock Locksmith Applications Claim API
  slug: open-unlock-protocol-claim-api
- collection_type: open
  name: Unlock Locksmith Applications Contracts API
  slug: open-unlock-protocol-contracts-api
- collection_type: open
  name: Unlock Locksmith Applications Credit Card Details API
  slug: open-unlock-protocol-credit-card-details-api
- collection_type: open
  name: Unlock Locksmith Applications Email API
  slug: open-unlock-protocol-email-api
- collection_type: open
  name: Unlock Locksmith Applications Email Subscriptions API
  slug: open-unlock-protocol-email-subscriptions-api
- collection_type: open
  name: Unlock Locksmith Applications Event Collection API
  slug: open-unlock-protocol-event-collection-api
- collection_type: open
  name: Unlock Locksmith Applications Events API
  slug: open-unlock-protocol-events-api
- collection_type: open
  name: Unlock Locksmith Applications Hooks API
  slug: open-unlock-protocol-hooks-api
- collection_type: open
  name: Unlock Locksmith Applications Images API
  slug: open-unlock-protocol-images-api
- collection_type: open
  name: Unlock Locksmith Applications Lock API
  slug: open-unlock-protocol-lock-api
- collection_type: open
  name: Unlock Locksmith Applications Lock Settings API
  slug: open-unlock-protocol-lock-settings-api
- collection_type: open
  name: Unlock Locksmith Applications Locks API
  slug: open-unlock-protocol-locks-api
- collection_type: open
  name: Unlock Locksmith Applications Merkle Tree API
  slug: open-unlock-protocol-merkle-tree-api
- collection_type: open
  name: Unlock Locksmith Applications Metadata API
  slug: open-unlock-protocol-metadata-api
- collection_type: open
  name: Unlock Locksmith Applications Pass API
  slug: open-unlock-protocol-pass-api
- collection_type: open
  name: Unlock Locksmith Applications Price API
  slug: open-unlock-protocol-price-api
- collection_type: open
  name: Unlock Locksmith Applications Privy API
  slug: open-unlock-protocol-privy-api
- collection_type: open
  name: Unlock Locksmith Applications Purchase API
  slug: open-unlock-protocol-purchase-api
- collection_type: open
  name: Unlock Locksmith Applications Receipts API
  slug: open-unlock-protocol-receipts-api
- collection_type: open
  name: Unlock Locksmith Applications Receipts Base API
  slug: open-unlock-protocol-receipts-base-api
- collection_type: open
  name: Unlock Locksmith Applications Rsvp API
  slug: open-unlock-protocol-rsvp-api
- collection_type: open
  name: Unlock Locksmith Applications Stripe API
  slug: open-unlock-protocol-stripe-api
- collection_type: open
  name: Unlock Locksmith Applications Subscriptions API
  slug: open-unlock-protocol-subscriptions-api
- collection_type: open
  name: Unlock Locksmith Applications Ticket API
  slug: open-unlock-protocol-ticket-api
- collection_type: open
  name: Unlock Locksmith Applications Transfer API
  slug: open-unlock-protocol-transfer-api
- collection_type: open
  name: Unlock Locksmith Applications Users API
  slug: open-unlock-protocol-users-api
- collection_type: open
  name: Unlock Locksmith Applications Verifier API
  slug: open-unlock-protocol-verifier-api
common:
- group: other
  href: https://artifacts.apis.io/unlock-protocol/capabilities/unlock-protocol-capability-edges.yml
  title: Unlock Protocol Business Capability Map
  type: CapabilityMap
  url: capabilities/unlock-protocol-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://unlock-protocol.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.unlock-protocol.com/dashboard
- group: docs
  title: ''
  type: Documentation
  url: https://docs.unlock-protocol.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.unlock-protocol.com/category/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.unlock-protocol.com/getting-started/what-is-unlock/
- group: operate
  title: ''
  type: Support
  url: https://docs.unlock-protocol.com/getting-started/getting-help
- group: company
  title: ''
  type: Blog
  url: https://unlock-protocol.com/blog
- group: docs
  title: ''
  type: Guides
  url: https://unlock-protocol.com/guides
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unlock-protocol
- group: operate
  title: ''
  type: Roadmap
  url: https://docs.unlock-protocol.com/governance/roadmap
- group: start
  title: ''
  type: Login
  url: https://app.unlock-protocol.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unlock-protocol.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unlock-protocol.com/privacy
- group: build
  href: https://artifacts.apis.io/unlock-protocol/packages/unlock-protocol-packages.yml
  title: ''
  type: Packages
  url: packages/unlock-protocol-packages.yml
- group: build
  href: https://artifacts.apis.io/unlock-protocol/packages/unlock-protocol-packages.yml
  title: ''
  type: SDKs
  url: packages/unlock-protocol-packages.yml
- group: agent
  href: https://artifacts.apis.io/unlock-protocol/mcp/unlock-protocol-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/unlock-protocol-mcp.yml
- group: agent
  href: https://artifacts.apis.io/unlock-protocol/llms/unlock-protocol-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unlock-protocol-llms.txt
- group: other
  href: https://artifacts.apis.io/unlock-protocol/overlays/unlock-protocol-locksmith-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/unlock-protocol-locksmith-overlay.yaml
- group: design
  href: https://artifacts.apis.io/unlock-protocol/conformance/unlock-protocol-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unlock-protocol-conformance.yml
- group: design
  href: https://artifacts.apis.io/unlock-protocol/errors/unlock-protocol-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/unlock-protocol-problem-types.yml
- group: design
  href: https://artifacts.apis.io/unlock-protocol/lifecycle/unlock-protocol-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/unlock-protocol-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/unlock-protocol/authentication/unlock-protocol-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unlock-protocol-authentication.yml
- group: auth
  href: https://artifacts.apis.io/unlock-protocol/security/unlock-protocol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unlock-protocol-domain-security.yml
- group: start
  href: https://artifacts.apis.io/unlock-protocol/sandbox/unlock-protocol-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/unlock-protocol-sandbox.yml
- group: design
  href: https://artifacts.apis.io/unlock-protocol/conventions/unlock-protocol-conventions.yml
  title: ''
  type: Conventions
  url: conventions/unlock-protocol-conventions.yml
- group: operate
  href: https://artifacts.apis.io/unlock-protocol/changelog/unlock-protocol-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/unlock-protocol-changelog.yml
- group: design
  href: https://artifacts.apis.io/unlock-protocol/components/unlock-protocol-components.yml
  title: ''
  type: Components
  url: components/unlock-protocol-components.yml
- group: design
  href: https://artifacts.apis.io/unlock-protocol/data-model/unlock-protocol-data-model.yml
  title: ''
  type: DataModel
  url: data-model/unlock-protocol-data-model.yml
- group: design
  href: https://artifacts.apis.io/unlock-protocol/asyncapi/unlock-protocol-websub-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/unlock-protocol-websub-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/unlock-protocol/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/unlock-protocol/terms/unlock-protocol-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/unlock-protocol-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/unlock-protocol/privacy/unlock-protocol-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/unlock-protocol-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/unlock-protocol/eligibility/unlock-protocol-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/unlock-protocol-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/unlock-protocol/data-license/unlock-protocol-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/unlock-protocol-data-license.yml
created: '2026-07-17'
description: Unlock Protocol is an open-source, community-governed protocol for onchain memberships and subscriptions. Creators deploy "locks" (membership smart contracts) that mint time-based, optionally recurring membership NFTs ("keys") across Ethereum, Base, Optimism, Polygon, Arbitrum, and other networks. The hosted Locksmith REST API adds off-chain conveniences — metadata storage, event ticketing with QR verification, checkout configuration, receipts, fiat payments via Stripe Connect, WebSub webhooks, and email delivery — while GraphQL subgraphs index the contracts per network. Originally built by Unlock Labs, stewardship passed to the Unlock Protocol Foundation and the Unlock DAO in 2025.
image: https://github.com/unlock-protocol.png
layout: provider
modified: '2026-07-21'
name: Unlock Protocol
nav: Providers
network: true
overview: 'Unlock Protocol publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including Applications API, Auth API, Captcha API, and 31 more. Tagged areas include Blockchain, Membership, Subscription, NFT, and Ticketing.


  The Unlock Protocol catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Unlock Protocol''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, sandbox, and 28 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Unlock Protocol API Rules
  rule_count: 57
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 12
  slug: unlock-protocol-rules
score:
  band: developing
  composite: 49.2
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
    base: 49.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.24
  coverage:
    artifact_dirs: 35
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 31.8
    contract_quality: 52.6
    developer_ergonomics: 71.5
    discoverability: 66.1
    operational_transparency: 31.0
  previous_composite: 49.2
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 33
    mcp: derived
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
screenshot: https://apis.io/screenshots/unlock-protocol/unlock-protocol-2026-08-17T082632.png
security:
- kind: authentication
  name: Unlock Protocol Authentication
  slug: unlock-protocol-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Unlock Protocol Domain Security
  slug: unlock-protocol-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Authenticate with Sign-In with Ethereum (Locksmith)
  slug: unlock-protocol-authenticate-with-siwe
  url: https://artifacts.apis.io/unlock-protocol/skills/unlock-protocol-authenticate-with-siwe.md
- name: Issue and verify event tickets
  slug: unlock-protocol-issue-and-verify-tickets
  url: https://artifacts.apis.io/unlock-protocol/skills/unlock-protocol-issue-and-verify-tickets.md
- name: Manage lock, key, and user metadata
  slug: unlock-protocol-manage-lock-metadata
  url: https://artifacts.apis.io/unlock-protocol/skills/unlock-protocol-manage-lock-metadata.md
slug: unlock-protocol
tags:
- Blockchain
- Membership
- Subscription
- NFT
- Ticketing
- Web3
- Payments
website: https://unlock-protocol.com/
---
