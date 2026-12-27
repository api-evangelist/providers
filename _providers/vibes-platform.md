---
access_model:
  confidence: high
  label: Paid · Sales-assisted onboarding
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - https://www.vibes.com/pricing
  - plans
  - authentication
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 53
  human_in_the_loop: 1
  name: Vibes Platform Agentic Access
  operation_count: 106
  slug: vibes-platform-agentic-access
  summary_line: 106 operations · 53 acting · 1 human-in-the-loop
api_count: 5
apis:
- baseURL: https://public-api.vibescm.com
  baseurl_source: declared
  description: Manage acquisition campaigns for adding new subscribers.
  name: Vibes Platform Acquisition Campaigns API
  phrasing_intents:
  - id: listAcquisitionCampaigns
    intent: List acquisition campaigns
    question: Which acquisition campaigns exist for my company?
  - id: getAcquisitionCampaign
    intent: Get an acquisition campaign
    question: What are the details of one acquisition campaign?
  - id: listPendingParticipants
    intent: List pending participants in an acquisition campaign
    question: Who is still pending in an acquisition campaign?
  - id: addParticipant
    intent: Add a participant to an acquisition campaign
    question: How do I add a phone number to an acquisition campaign?
  phrasing_ops: 4
  slug: vibes-platform-acquisition-campaigns-api
- baseURL: https://public-api.vibescm.com
  baseurl_source: declared
  description: Manage SMS and push notification broadcasts (message sends).
  name: Vibes Platform Broadcasts API
  phrasing_intents:
  - id: listBroadcasts
    intent: List a company's message broadcasts
    question: Which SMS and push broadcasts has my company sent?
  - id: createBroadcast
    intent: Send a broadcast to a subscription list
    question: How do I send a personalized SMS to a subscription list?
  - id: getBroadcast
    intent: Get a broadcast's status
    question: Has my broadcast gone out yet?
  - id: updateBroadcast
    intent: Update an existing broadcast
    question: Can I change the message text of a broadcast I already created?
  phrasing_ops: 4
  slug: vibes-platform-broadcasts-api
- baseURL: https://public-api.vibescm.com
  baseurl_source: declared
  description: Register and manage callback endpoints for opt-in and delivery notifications.
  name: Vibes Platform Callbacks API
  phrasing_intents:
  - id: listCallbacks
    intent: List registered callback endpoints
    question: Which callback URLs are registered for my company?
  - id: registerCallback
    intent: Register a callback endpoint
    question: How do I get delivery status notifications sent to my server?
  phrasing_ops: 2
  slug: vibes-platform-callbacks-api
- baseURL: https://messageapi.vibesapps.com
  baseurl_source: declared
  description: Retrieve carrier information for mobile numbers.
  name: Vibes Platform Carrier Lookup API
  phrasing_intents:
  - id: lookupCarrier
    intent: Look up the carrier of a mobile number
    question: Which carrier is a given phone number on?
  phrasing_ops: 1
  slug: vibes-platform-carrier-lookup-api
- baseURL: https://public-api.vibescm.com
  baseurl_source: declared
  description: Submit events that trigger SMS messages and push notifications.
  name: Vibes Platform Events API
  phrasing_intents:
  - id: createEvent
    intent: Trigger SMS or push messages from an event
    question: How do I send a text or push notification when a customer opens an app?
  phrasing_ops: 1
  slug: vibes-platform-events-api
- baseURL: https://messageapi.vibesapps.com
  baseurl_source: declared
  description: Manage inbound message callbacks.
  name: Vibes Platform Inbound Messages API
  phrasing_intents:
  - id: registerSmsCallback
    intent: Register a callback for inbound SMS
    question: How do I get inbound SMS messages pushed to my server?
  phrasing_ops: 1
  slug: vibes-platform-inbound-messages-api
- baseURL: https://messageapi.vibesapps.com
  baseurl_source: declared
  description: Send SMS and MMS messages.
  name: Vibes Platform Messages API
  phrasing_intents:
  - id: sendSmsMessage
    intent: Send an SMS message
    question: How do I send a text message to a mobile number over HTTP?
  - id: sendMmsMessage
    intent: Send an MMS message with media
    question: How do I send a picture or link to a mobile number by HTTP?
  phrasing_ops: 2
  slug: vibes-platform-messages-api
- baseURL: https://public-api.vibescm.com
  baseurl_source: declared
  description: Manage persons (subscribers) in the mobile contact book.
  name: Vibes Platform Persons API
  phrasing_intents:
  - id: getPerson
    intent: Look up a mobile subscriber by key
    question: How do I find a subscriber in the mobile contact book using their person key?
  phrasing_ops: 1
  slug: vibes-platform-persons-api
- baseURL: https://public-api.vibescm.com
  baseurl_source: declared
  description: Manage subscription lists and subscriber memberships.
  name: Vibes Platform Subscription Lists API
  phrasing_intents:
  - id: listSubscriptionLists
    intent: List a company's subscription lists
    question: Which subscription lists exist for my company?
  - id: getSubscriptionList
    intent: Get a subscription list
    question: What are the details of one subscription list?
  - id: unsubscribePerson
    intent: Unsubscribe a person by internal key
    question: How do I remove a subscriber from a list using their internal person key?
  - id: unsubscribePersonByExternalId
    intent: Remove a person from a subscription list
    question: How do I remove a subscriber from one of my mobile lists?
  phrasing_ops: 4
  slug: vibes-platform-subscription-lists-api
- baseURL: https://public-api.vibescm.com
  baseurl_source: declared
  description: Manage mobile wallet passes (Apple Wallet, Google Pay).
  name: Vibes Platform Wallet Passes API
  phrasing_intents:
  - id: listWalletItems
    intent: List wallet passes for a company
    question: Which Apple Wallet and Google Pay passes does my company have?
  - id: createWalletItem
    intent: Add a pass to a subscriber's phone wallet
    question: How do I give a subscriber a digital wallet pass?
  phrasing_ops: 2
  slug: vibes-platform-wallet-passes-api
- baseURL: https://public-api.vibescm.com
  baseurl_source: declared
  description: The Acquisition Campaign API API from Vibes Platform — 3 operation(s) for acquisition campaign api.
  name: Vibes Platform Acquisition Campaign API
  phrasing_intents:
  - id: getCompaniesByCompanyKeyCampaignsAcquisition
    intent: List acquisition campaigns
    question: Which acquisition campaigns exist for a company?
  - id: getCompaniesByCompanyKeyCampaignsAcquisitionByAcquisitionId
    intent: Get an acquisition campaign
    question: How do I look up one acquisition campaign?
  - id: getCompaniesByCompanyKeyCampaignsAcquisitionByAcquisitionIdParticipants
    intent: Search pending participants in an acquisition
    question: Who is still pending in an acquisition campaign?
  - id: postCompaniesByCompanyKeyCampaignsAcquisitionByAcquisitionIdParticipants
    intent: Add a participant to an acquisition
    question: How do I add a new participant to an acquisition campaign?
  phrasing_ops: 4
  slug: vibes-platform-acquisition-campaign-api-api
- baseURL: https://public-api.vibescm.com
  baseurl_source: declared
  description: Define the design and content of the Google Wallet (Android) pass for a wallet campaign. Each campaign has a single Google Wallet template whose fields map to Google Wallet pass concepts. See the Goog
  name: Vibes Platform Android Wallet Templates API
  phrasing_intents:
  - id: getCompaniesByCompanyKeyCampaignsWalletByTokenWalletTemplate
    intent: Get a Google Wallet pass template
    question: What does the Google Wallet pass template look like for a campaign?
  - id: postCompaniesByCompanyKeyCampaignsWalletByTokenWalletTemplate
    intent: Create a Google Wallet pass template
    question: How do I set up the Google Wallet pass template for a campaign?
  - id: putCompaniesByCompanyKeyCampaignsWalletByTokenWalletTemplate
    intent: Update a Google Wallet pass template
    question: How do I change the Google Wallet pass template for a campaign?
  phrasing_ops: 3
  slug: vibes-platform-android-wallet-templates-api-api
- baseURL: https://vibes-rbm-prd.auth.us-west-2.amazoncognito.com
  baseurl_source: contract
  description: The Authentication API from Vibes Platform — 1 operation(s) for authentication.
  name: Vibes Platform Authentication API
  phrasing_intents:
  - id: postOauth2Token
    intent: Get an OAuth 2.0 access token
    question: How do I get an access token to call the Vibes RBM API?
  phrasing_ops: 1
  slug: vibes-platform-authentication-api
- baseURL: https://public-api.vibescm.com
  baseurl_source: declared
  description: The Broadcast API API from Vibes Platform — 3 operation(s) for broadcast api.
  name: Vibes Platform Broadcast API
  phrasing_intents:
  - id: postCompaniesByCompanyKeyMobiledbBroadcasts
    intent: Create a mobile broadcast
    question: How do I send a mobile text broadcast to my contacts?
  - id: getCompaniesByCompanyKeyMobiledbBroadcasts
    intent: List mobile broadcasts
    question: Which mobile broadcasts have I sent?
  - id: getCompaniesByCompanyKeyMobiledbBroadcastsByBroadcastId
    intent: Get a mobile broadcast
    question: What is the status of one mobile broadcast?
  - id: putCompaniesByCompanyKeyMobiledbBroadcastsByBroadcastId
    intent: Update a mobile broadcast
    question: Can I reschedule an existing mobile broadcast?
  - id: deleteCompaniesByCompanyKeyMobiledbBroadcastsByBroadcastId
    intent: Cancel a mobile broadcast
    question: How do I stop a mobile broadcast before it goes out?
  phrasing_ops: 5
  slug: vibes-platform-broadcast-api-api
- baseURL: https://public-api.vibescm.com
  baseurl_source: declared
  description: The Callback API API from Vibes Platform — 3 operation(s) for callback api.
  name: Vibes Platform Callback API
  phrasing_intents:
  - id: postCompaniesByCompanyKeyConfigCallbacks
    intent: Register a new callback type
    question: How do I register a new callback type for my company?
  - id: getCompaniesByCompanyKeyConfigCallbacks
    intent: List a company's registered callbacks
    question: Which callback URLs are registered for my company?
  - id: getCompaniesByCompanyKeyConfigCallbacksByCallbackId
    intent: Get one callback
    question: What URL and settings does a specific callback have?
  - id: putCompaniesByCompanyKeyConfigCallbacksByCallbackId
    intent: Update a callback
    question: How do I change the URL of an existing callback?
  - id: deleteCompaniesByCompanyKeyConfigCallbacksByCallbackId
    intent: Cancel a callback
    question: How do I stop a callback from being sent?
  - id: postCompaniesByCompanyKeyConfigCallbackEventsTest
    intent: Send a test callback event
    question: Can I fire a test callback event to check my endpoint?
  phrasing_ops: 6
  slug: vibes-platform-callback-api-api
- baseURL: https://public-api.vibescm.com
  baseurl_source: declared
  description: The Event API API from Vibes Platform — 1 operation(s) for event api.
  name: Vibes Platform Event API
  phrasing_intents:
  - id: postCompaniesByCompanyKeyEvents
    intent: Create an event for a company
    question: How do I record a new event for a company?
  phrasing_ops: 1
  slug: vibes-platform-event-api-api
- baseURL: https://public-api.vibescm.com
  baseurl_source: declared
  description: The Event-Triggered Campaign API API from Vibes Platform — 2 operation(s) for event-triggered campaign api.
  name: Vibes Platform Event-Triggered Campaign API
  phrasing_intents:
  - id: postCompaniesByCompanyKeyMobiledbEventTriggeredMessages
    intent: Create an event-triggered campaign
    question: How do I set up a new event-triggered campaign for my company in Vibes?
  - id: getCompaniesByCompanyKeyMobiledbEventTriggeredMessages
    intent: List event-triggered campaigns
    question: Which event-triggered campaigns are set up for a company?
  - id: getCompaniesByCompanyKeyMobiledbEventTriggeredMessagesByEventTriggeredMessageId
    intent: Get an event-triggered campaign
    question: What is configured on a specific event-triggered campaign?
  - id: putCompaniesByCompanyKeyMobiledbEventTriggeredMessagesByEventTriggeredMessageId
    intent: Update an event-triggered campaign
    question: How do I change the message of an existing event-triggered campaign?
  - id: deleteCompaniesByCompanyKeyMobiledbEventTriggeredMessagesByEventTriggeredMessageId
    intent: Cancel an event-triggered campaign
    question: How do I stop an event-triggered campaign from sending?
  phrasing_ops: 5
  slug: vibes-platform-event-triggered-campaign-api-api
- baseURL: https://public-api.vibescm.com
  baseurl_source: declared
  description: The Incentive Code API API from Vibes Platform — 4 operation(s) for incentive code api.
  name: Vibes Platform Incentive Code API
  phrasing_intents:
  - id: postCompaniesByCompanyKeyIncentivesPoolsByIssuancePoolIdIssuances
    intent: Issue an incentive code from a pool
    question: How do I issue a new incentive code from an issuance pool?
  - id: getCompaniesByCompanyKeyIncentivesCodesByIncentiveCode
    intent: Get an incentive code
    question: What is the status of a particular incentive code?
  - id: getCompaniesByCompanyKeyIncentivesCodesByIncentiveCodeIssuances
    intent: List issuances of an incentive code
    question: Which issuees have received a given incentive code?
  - id: postCompaniesByCompanyKeyIncentivesCodesByIncentiveCodeRedemptions
    intent: Redeem an incentive code
    question: How do I redeem an incentive code for a user?
  - id: getCompaniesByCompanyKeyIncentivesCodesByIncentiveCodeRedemptions
    intent: List redemptions of an incentive code
    question: Has a particular incentive code been redeemed yet?
  phrasing_ops: 5
  slug: vibes-platform-incentive-code-api-api
- baseURL: https://public-api.vibescm.com
  baseurl_source: declared
  description: The Incentive Pool API API from Vibes Platform — 2 operation(s) for incentive pool api.
  name: Vibes Platform Incentive Pool API
  phrasing_intents:
  - id: getCompaniesByCompanyKeyIncentivesPools
    intent: List incentive pools
    question: Which incentive pools exist for my company?
  - id: postCompaniesByCompanyKeyIncentivesPools
    intent: Create an incentive pool
    question: How do I create a new incentive pool for a company?
  - id: putCompaniesByCompanyKeyIncentivesPoolsByIncentivePoolId
    intent: Update an incentive pool
    question: Can I rename an existing incentive pool or change its issuance?
  - id: getCompaniesByCompanyKeyIncentivesPoolsByIncentivePoolId
    intent: Get an incentive pool
    question: What are the settings of one incentive pool?
  phrasing_ops: 4
  slug: vibes-platform-incentive-pool-api-api
- baseURL: https://public-api.vibescm.com
  baseurl_source: declared
  description: Define the design and content of the Apple Wallet (iOS) pass for a wallet campaign. Each campaign has a single Apple Wallet (passbook) template whose fields map to PassKit pass concepts. See the Apple
  name: Vibes Platform iOS Wallet Templates API
  phrasing_intents:
  - id: getCompaniesByCompanyKeyCampaignsWalletByTokenPassbookTemplate
    intent: Get a wallet pass template
    question: What does the Apple Wallet pass template look like for a campaign?
  - id: postCompaniesByCompanyKeyCampaignsWalletByTokenPassbookTemplate
    intent: Create a wallet pass template
    question: How do I set up Apple Wallet passes for a campaign?
  - id: putCompaniesByCompanyKeyCampaignsWalletByTokenPassbookTemplate
    intent: Update a wallet pass template
    question: How do I change the design of an existing Apple Wallet pass?
  phrasing_ops: 3
  slug: vibes-platform-ios-wallet-templates-api-api
- baseURL: https://public-api.vibescm.com
  baseurl_source: declared
  description: The Person API API from Vibes Platform — 4 operation(s) for person api.
  name: Vibes Platform Person API
  phrasing_intents:
  - id: getCompaniesByCompanyKeyMobiledbPersonsByPersonKey
    intent: Get a person by person key
    question: How do I look up a Vibes person record when I have its person key?
  - id: putCompaniesByCompanyKeyMobiledbPersonsByPersonKey
    intent: Update a person by person key
    question: How do I update a person's mobile phone using their person key?
  - id: getCompaniesByCompanyKeyMobiledbPersonsExternalByExternalPersonId
    intent: Get a person by external person ID
    question: How do I find a Vibes person when I only have the brand's own person ID?
  - id: putCompaniesByCompanyKeyMobiledbPersonsExternalByExternalPersonId
    intent: Update a person by external person ID
    question: How do I update a person using the brand's own person ID?
  - id: getCompaniesByCompanyKeyMobiledbPersons
    intent: Find a person by mobile number
    question: How do I find a Vibes person by their mobile number?
  - id: postCompaniesByCompanyKeyMobiledbPersons
    intent: Add a person
    question: How do I add a new person to Vibes with a mobile number?
  phrasing_ops: 6
  slug: vibes-platform-person-api-api
- baseURL: https://public-api.vibescm.com
  baseurl_source: declared
  description: The Push Device Manager API API from Vibes Platform — 4 operation(s) for push device manager api.
  name: Vibes Platform Push Device Manager API
  phrasing_intents:
  - id: getCompaniesByCompanyKeyMobiledbPersonsByPersonKeyPushDevices
    intent: List push devices for a person
    question: Which push devices are registered to a person in my company?
  - id: getCompaniesByCompanyKeyMobiledbPersonsExternalByExternalPersonIdPushDevices
    intent: List push devices for an external person
    question: What push devices are registered for a specific external person?
  - id: getMobileAppsByAppIdDevicesByVibesDeviceId
    intent: Get push device info by device ID
    question: Can I look up a single push device by its Vibes device ID?
  - id: postMobileAppsByAppIdDevicesByVibesDeviceIdAssign
    intent: Associate a push device with a person
    question: How do I link a push device to a person record?
  phrasing_ops: 4
  slug: vibes-platform-push-device-manager-api-api
- baseURL: https://rbm.us.vibes.com/connectCustomers
  baseurl_source: contract
  description: The RCS Business Messaging API from Vibes Platform — 6 operation(s) for rcs business messaging.
  name: Vibes Platform RCS Business Messaging API
  phrasing_intents:
  - id: GetMobileDeviceCapabilities
    intent: Check a phone's RCS capabilities
    question: Can I check whether a user's phone supports RCS before sending a message?
  - id: SendAgentMessage
    intent: Send an RCS message to a phone
    question: How do I send a text or rich card message to a customer's phone over RCS?
  - id: SendAgentEvent
    intent: Send an RCS read receipt or typing event
    question: How do I send a read receipt back to a customer after they read my message?
  - id: RevokeAgentMessage
    intent: Revoke an RCS message before it is delivered
    question: Can I recall a message I sent to a customer's phone before it is delivered?
  - id: InviteAgentTester
    intent: Invite a tester phone to receive RCS messages
    question: How do I invite a tester phone number to receive RCS messages before my agent is launched?
  - id: getTester
    intent: Check a tester's invite status
    question: Has a tester phone number been invited to receive RCS messages?
  - id: deleteTester
    intent: Remove a tester phone from the tester list
    question: How do I stop a tester phone from receiving RCS messages?
  - id: listTesters
    intent: List all tester invite statuses
    question: Which phone numbers are currently invited as testers for my agent?
  phrasing_ops: 8
  slug: vibes-platform-rcs-business-messaging-api
- baseURL: https://public-api.vibescm.com
  baseurl_source: declared
  description: The Source Code API API from Vibes Platform — 1 operation(s) for source code api.
  name: Vibes Platform Source Code API
  phrasing_intents:
  - id: getCompaniesByCompanyKeySourcecodes
    intent: List a company's active source codes
    question: Which source codes are active for my company?
  phrasing_ops: 1
  slug: vibes-platform-source-code-api-api
- baseURL: https://public-api.vibescm.com
  baseurl_source: declared
  description: The Subscription API API from Vibes Platform — 4 operation(s) for subscription api.
  name: Vibes Platform Subscription API
  phrasing_intents:
  - id: getCompaniesByCompanyKeyMobiledbPersonsByPersonKeySubscriptions
    intent: List a person's subscriptions
    question: Which subscription lists is a person subscribed to?
  - id: getCompaniesByCompanyKeyMobiledbPersonsExternalByExternalPersonIdSubscriptions
    intent: List subscriptions for a mobile person
    question: What subscriptions does a mobile database person have at their company?
  - id: getCompaniesByCompanyKeyMobiledbPersonsByPersonKeySubscriptionsBySubscriptionListId
    intent: Get a person's subscription status
    question: Is a person subscribed to a particular list?
  - id: deleteCompaniesByCompanyKeyMobiledbPersonsByPersonKeySubscriptionsBySubscriptionListId
    intent: Unsubscribe a person
    question: How do I unsubscribe a person from a list?
  - id: getCompaniesByCompanyKeyMobiledbPersonsExternalByExternalPersonIdSubscriptionsBySubscriptionListId
    intent: Get a person's subscription status by external ID
    question: Can I check a person's subscription status using their external ID?
  - id: deleteCompaniesByCompanyKeyMobiledbPersonsExternalByExternalPersonIdSubscriptionsBySubscriptionListId
    intent: Unsubscribe a person by external ID
    question: How do I unsubscribe a person using their external ID?
  phrasing_ops: 6
  slug: vibes-platform-subscription-api-api
- baseURL: https://public-api.vibescm.com
  baseurl_source: declared
  description: The Subscription List API API from Vibes Platform — 4 operation(s) for subscription list api.
  name: Vibes Platform Subscription List API
  phrasing_intents:
  - id: getCompaniesByCompanyKeyMobiledbSubscriptionListsBySubscriptionListIdSubscribers
    intent: Search subscribers on a subscription list
    question: How do I find the subscribers on a mobile subscription list?
  - id: getCompaniesByCompanyKeyMobiledbSubscriptionLists
    intent: List subscription lists
    question: What mobile subscription lists exist for my company?
  - id: getCompaniesByCompanyKeyMobiledbSubscriptionListsBySubscriptionListId
    intent: Get a subscription list
    question: What are the details of a mobile subscription list?
  - id: getCompaniesByCompanyKeyMobiledbSubscriptionListsBySubscriptionListIdAcquisitionCampaigns
    intent: List acquisition campaigns for a list
    question: Which campaigns brought people to a subscription list?
  phrasing_ops: 4
  slug: vibes-platform-subscription-list-api-api
- baseURL: https://public-api.vibescm.com
  baseurl_source: declared
  description: 'Manage mobile wallet campaigns and the individual wallet items (passes) issued from them. A wallet campaign is the container for a single offer, loyalty card, or event ticket program; it owns the iOS '
  name: Vibes Platform Wallet Campaign API
  phrasing_intents:
  - id: getCompaniesByCompanyKeyCampaignsWallet
    intent: List all wallet campaigns for a company
    question: What mobile wallet campaigns does my company have?
  - id: postCompaniesByCompanyKeyCampaignsWallet
    intent: Create a wallet campaign
    question: How do I set up a new mobile wallet campaign for an offer, loyalty card or event ticket?
  - id: getCompaniesByCompanyKeyCampaignsWalletByWalletId
    intent: Get a single wallet campaign
    question: What are the details of a specific wallet campaign?
  - id: putCompaniesByCompanyKeyCampaignsWalletByWalletId
    intent: Update an existing wallet campaign
    question: How do I change the settings of a wallet campaign I already created?
  - id: getCompaniesByCompanyKeyCampaignsWalletByWalletIdItems
    intent: List the wallet items issued from a campaign
    question: Which passes have been issued from a wallet campaign?
  - id: getCompaniesByCompanyKeyCampaignsWalletByWalletIdItemsByWalletItemId
    intent: Get a single wallet item
    question: What are the details of one specific wallet item?
  - id: putCompaniesByCompanyKeyCampaignsWalletByWalletIdItemsByWalletItemId
    intent: Update a wallet item
    question: How do I personalize a pass that was already issued to a recipient?
  phrasing_ops: 7
  slug: vibes-platform-wallet-campaign-api-api
- baseURL: https://public-api.vibescm.com
  baseurl_source: declared
  description: Configure the branded "Add to Wallet" landing page shown to end users for a wallet campaign, including its image, heading, colors, and language.
  name: Vibes Platform Wallet Location Selector API
  phrasing_intents:
  - id: getCompaniesByCompanyKeyCampaignsWalletByTokenLocationSelector
    intent: Get a wallet campaign's Add to Wallet page
    question: What image and colors does a wallet campaign's Add to Wallet landing page use?
  - id: postCompaniesByCompanyKeyCampaignsWalletByTokenLocationSelector
    intent: Create a wallet campaign's Add to Wallet page
    question: How do I set up the branded Add to Wallet landing page for a new campaign?
  - id: putCompaniesByCompanyKeyCampaignsWalletByTokenLocationSelector
    intent: Update a wallet campaign's Add to Wallet page
    question: How do I change the image on a wallet campaign's Add to Wallet page?
  - id: deleteCompaniesByCompanyKeyCampaignsWalletByTokenLocationSelector
    intent: Remove a wallet campaign's Add to Wallet page
    question: How do I remove the branded Add to Wallet landing page from a campaign?
  phrasing_ops: 4
  slug: vibes-platform-wallet-location-selector-api-api
- baseURL: https://public-api.vibescm.com
  baseurl_source: declared
  description: Send push-style messages to the holders of a wallet campaign's passes and review messages that have already been sent. Messages can be targeted to specific recipients with filters (for example, by tok
  name: Vibes Platform Wallet Messaging API
  phrasing_intents:
  - id: postCompaniesByCompanyKeyCampaignsWalletByWalletIdMessages
    intent: Send a message to a wallet campaign
    question: How do I push a message to a loyalty wallet?
  - id: getCompaniesByCompanyKeyCampaignsWalletByWalletIdMessages
    intent: List messages sent to a wallet campaign
    question: Which messages have been sent to a wallet campaign?
  - id: getCompaniesByCompanyKeyCampaignsWalletByWalletIdMessagesByWalletMessageId
    intent: Get a wallet message
    question: What does one message sent to a wallet campaign say?
  phrasing_ops: 3
  slug: vibes-platform-wallet-messaging-api-api
- baseURL: https://public-api.vibescm.com
  baseurl_source: declared
  description: Manage the store locations attached to a wallet campaign. Locations drive geofenced lock-screen notifications that remind pass holders about a nearby store.
  name: Vibes Platform Wallet Store Locations API
  phrasing_intents:
  - id: getCompaniesByCompanyKeyCampaignsWalletByTokenLocations
    intent: List store locations on a wallet campaign
    question: Which stores are attached to my wallet campaign?
  - id: postCompaniesByCompanyKeyCampaignsWalletByTokenLocationsBulk
    intent: Add store locations to a wallet campaign
    question: How do I bulk add store locations to a wallet campaign?
  - id: deleteCompaniesByCompanyKeyCampaignsWalletByTokenLocationsById
    intent: Remove one store location from a wallet campaign
    question: How do I remove a single store location from a wallet campaign?
  - id: deleteCompaniesByCompanyKeyCampaignsWalletByTokenLocationsDeleteAll
    intent: Remove all store locations from a wallet campaign
    question: How do I clear every store location from a wallet campaign?
  phrasing_ops: 4
  slug: vibes-platform-wallet-store-locations-api-api
artifact_total: 68
asyncapis:
- description: ''
  name: Vibes Platform Webhooks
  slug: vibes-platform-webhooks
collections:
- collection_type: open
  name: Vibes Connect HTTP Message API
  slug: open-vibes-connect
- collection_type: open
  name: Vibes Connect HTTP Message Acquisition Campaigns API
  slug: open-vibes-platform-acquisition-campaigns-api
- collection_type: open
  name: Vibes Connect HTTP Message Acquisition Campaigns Broadcasts API
  slug: open-vibes-platform-broadcasts-api
- collection_type: open
  name: Vibes Connect HTTP Message Acquisition Campaigns Callbacks API
  slug: open-vibes-platform-callbacks-api
- collection_type: open
  name: Vibes Connect HTTP Message Acquisition Campaigns Carrier Lookup API
  slug: open-vibes-platform-carrier-lookup-api
- collection_type: open
  name: Vibes Connect HTTP Message Acquisition Campaigns Events API
  slug: open-vibes-platform-events-api
- collection_type: open
  name: Vibes Connect HTTP Message Acquisition Campaigns Inbound Messages API
  slug: open-vibes-platform-inbound-messages-api
- collection_type: open
  name: Vibes Connect HTTP Message Acquisition Campaigns Messages API
  slug: open-vibes-platform-messages-api
- collection_type: open
  name: Vibes Connect HTTP Message Acquisition Campaigns Persons API
  slug: open-vibes-platform-persons-api
- collection_type: open
  name: Vibes Connect HTTP Message Acquisition Campaigns Subscription Lists API
  slug: open-vibes-platform-subscription-lists-api
- collection_type: open
  name: Vibes Connect HTTP Message Acquisition Campaigns Wallet Passes API
  slug: open-vibes-platform-wallet-passes-api
- collection_type: open
  name: Vibes Platform API
  slug: open-vibes-platform
common:
- group: commercial
  href: https://artifacts.apis.io/vibes-platform/finops/vibes-platform-finops.yml
  title: ''
  type: FinOps
  url: finops/vibes-platform-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.vibes.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/vibes-platform/capabilities/vibes-platform-capability-edges.yml
  title: Vibes Platform Business Capability Map
  type: CapabilityMap
  url: capabilities/vibes-platform-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/vibes-platform/overlays/vibes-platform-platform-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vibes-platform-platform-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/vibes-platform/overlays/vibes-platform-rcs-business-messaging-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vibes-platform-rcs-business-messaging-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/vibes-platform/scopes/vibes-platform-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/vibes-platform-scopes.yml
- group: agent
  href: https://artifacts.apis.io/vibes-platform/agentic-access/vibes-platform-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vibes-platform-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/vibes-platform/packages/vibes-platform-packages.yml
  title: ''
  type: Packages
  url: packages/vibes-platform-packages.yml
- group: build
  href: https://artifacts.apis.io/vibes-platform/packages/vibes-platform-packages.yml
  title: ''
  type: SDKs
  url: packages/vibes-platform-packages.yml
- group: agent
  href: https://artifacts.apis.io/vibes-platform/llms/vibes-platform-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vibes-platform-llms.txt
- group: design
  href: https://artifacts.apis.io/vibes-platform/conventions/vibes-platform-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vibes-platform-conventions.yml
- group: design
  href: https://artifacts.apis.io/vibes-platform/conventions/vibes-platform-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vibes-platform-conventions.yml
- group: operate
  href: https://artifacts.apis.io/vibes-platform/rate-limits/vibes-platform-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vibes-platform-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vibes-platform/plans/vibes-platform-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vibes-platform-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vibes-platform/errors/vibes-platform-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vibes-platform-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vibes-platform/lifecycle/vibes-platform-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vibes-platform-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/vibes-platform/changelog/vibes-platform-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vibes-platform-changelog.yml
- group: design
  href: https://artifacts.apis.io/vibes-platform/conformance/vibes-platform-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vibes-platform-conformance.yml
- group: auth
  href: https://artifacts.apis.io/vibes-platform/conformance/vibes-platform-conformance.yml
  title: ''
  type: Compliance
  url: conformance/vibes-platform-conformance.yml
- group: design
  href: https://artifacts.apis.io/vibes-platform/data-model/vibes-platform-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vibes-platform-data-model.yml
- group: design
  href: https://artifacts.apis.io/vibes-platform/components/vibes-platform-components.yml
  title: ''
  type: Components
  url: components/vibes-platform-components.yml
- group: design
  href: https://artifacts.apis.io/vibes-platform/asyncapi/vibes-platform-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vibes-platform-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/vibes-platform/mcp/vibes-platform-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/vibes-platform-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vibes-platform/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/vibes-platform/security/vibes-platform-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vibes-platform-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vibes-platform/security/vibes-platform-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vibes-platform-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vibes-platform/authentication/vibes-platform-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vibes-platform-authentication.yml
- group: start
  title: Vibes Platform Developer Portal
  type: Portal
  url: https://developer-platform.vibes.com/
- group: docs
  title: Our APIs - Vibes Platform
  type: Documentation
  url: https://developer-platform.vibes.com/reference/our-apis
- group: start
  title: Vibes Connect Developer Portal
  type: Portal
  url: https://developer-aggregation.vibes.com
- group: start
  title: Vibes RCS for Business Developer Portal
  type: Portal
  url: https://developer-rbm.vibes.com/
- group: company
  title: Vibes - Mobile Engagement Platform
  type: Website
  url: https://www.vibes.com/
- group: build
  title: Vibes Platform Integrations
  type: Integrations
  url: https://www.vibes.com/platform/integrations
- group: docs
  title: Vibes Platform API Reference
  type: APIReference
  url: https://developer-platform.vibes.com/reference/our-apis
- group: start
  title: Terminology
  type: GettingStarted
  url: https://developer-platform.vibes.com/docs/terminology
- group: operate
  title: Vibes Connect Support
  type: Support
  url: https://developer-aggregation.vibes.com/docs/support
- group: company
  title: Vibes Blog
  type: Blog
  url: https://www.vibes.com/resources/blog
- group: commercial
  title: Vibes Pricing
  type: Pricing
  url: https://www.vibes.com/pricing
- group: operate
  title: Vibes Status
  type: StatusPage
  url: https://status.vibes.com
- group: commercial
  title: Vibes Privacy Policy
  type: PrivacyPolicy
  url: https://www.vibes.com/company/privacy-policy
- group: build
  title: Vibes on GitHub
  type: GitHubOrganization
  url: https://github.com/vibes
- group: other
  href: https://artifacts.apis.io/vibes-platform/privacy/vibes-platform-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vibes-platform-privacy-policy.yml
created: '2024-11-14'
description: Vibes is a mobile engagement platform that provides APIs for SMS messaging, push notifications, RCS for Business, and mobile marketing campaigns. The platform APIs support broadcast messaging, event-triggered messages, acquisition workflows, subscription list management, wallet pass management, and callback notifications for opt-ins and delivery status. Vibes operates as a Tier 1 provider with direct carrier connections in the US and Canada.
examples:
- key_count: 2
  name: Vibes Connect Sendsmsmessage Example
  slug: vibes-connect-sendSmsMessage-example
- key_count: 2
  name: Vibes Platform Addparticipant Example
  slug: vibes-platform-addParticipant-example
- key_count: 2
  name: Vibes Platform Createbroadcast Example
  slug: vibes-platform-createBroadcast-example
- key_count: 2
  name: Vibes Platform Createevent Example
  slug: vibes-platform-createEvent-example
- key_count: 2
  name: Vibes Platform Listbroadcasts Example
  slug: vibes-platform-listBroadcasts-example
finops:
- has_sources: true
  method: derived
  name: Vibes Platform Finops
  primary_unit: subscription
  service_category: ''
  slug: vibes-platform-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vibes-platform.png
json_schemas:
- name: Broadcast
  property_count: 10
  slug: vibes-platform-broadcast
- name: Person
  property_count: 5
  slug: vibes-platform-person
- name: Subscription List
  property_count: 5
  slug: vibes-platform-subscription-list
json_structures:
- name: Vibes Platform Broadcast Structure
  property_count: 0
  slug: vibes-platform-broadcast-structure
jsonld:
- class_count: 38
  name: Vibes Platform Context
  property_count: 4
  slug: vibes-platform-context
layout: provider
modified: '2026-10-06'
name: Vibes Platform
nav: Providers
network: true
overview: 'Vibes Platform publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Acquisition Campaigns API, Broadcasts API, Callbacks API, and 27 more. Tagged areas include Mobile Marketing, Mobile Messaging, Push Notifications, SMS, and MMS.


  The Vibes Platform catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Vibes Platform''s developer surface includes changelog, authentication, developer portal, documentation, API reference, getting-started guide, support, and 35 more developer resources.'
plans:
- name: Vibes Platform Plans Pricing
  plan_count: 4
  slug: vibes-platform-plans-pricing
- name: Vibes Platform Price Estimates
  plan_count: 0
  slug: vibes-platform-price-estimates
random_paper: 11
rate_limits:
- limit_count: 4
  name: Vibes Platform Rate Limits
  slug: vibes-platform-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Vibes Platform — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: vibes-platform-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Vibes Platform API Rules
  rule_count: 13
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 11
  slug: vibes-platform-rules
scopes:
- name: Vibes Platform Scopes
  scope_count: 1
  slug: vibes-platform-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: strong
  composite: 62.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.95
      facet: regulatory
      mean: 20.4
      score: 26.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.91
  coverage:
    artifact_dirs: 41
    catalog_earned: 79.5
    catalog_earned_first_party: 24.0
    catalog_gap: 35.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 31.8
    contract_quality: 63.7
    developer_ergonomics: 64.5
    discoverability: 78.6
    operational_transparency: 69.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 30
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vibes-platform/vibes-platform-2026-06-20T201014.png
security:
- kind: authentication
  name: Vibes Platform Authentication
  slug: vibes-platform-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Vibes Platform Domain Security
  slug: vibes-platform-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Vibes Platform Trust Center
  slug: vibes-platform-trust-center
  summary_line: SOC 2, GDPR
skill_count: 4
skills:
- name: vibes-platform-manage-subscriber
  slug: vibes-platform-manage-subscriber
  url: https://artifacts.apis.io/vibes-platform/skills/vibes-platform-manage-subscriber.md
- name: vibes-platform-register-callbacks
  slug: vibes-platform-register-callbacks
  url: https://artifacts.apis.io/vibes-platform/skills/vibes-platform-register-callbacks.md
- name: vibes-platform-send-broadcast
  slug: vibes-platform-send-broadcast
  url: https://artifacts.apis.io/vibes-platform/skills/vibes-platform-send-broadcast.md
- name: vibes-platform-wallet-campaign
  slug: vibes-platform-wallet-campaign
  url: https://artifacts.apis.io/vibes-platform/skills/vibes-platform-wallet-campaign.md
slug: vibes-platform
tags:
- Mobile Marketing
- Mobile Messaging
- Push Notifications
- SMS
- MMS
- Broadcast Messaging
- Acquisition Campaigns
- Subscription Management
- Wallet Passes
- RCS
website: https://www.vibes.com/
---
