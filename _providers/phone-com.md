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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
agentic_access:
- acting_count: 169
  human_in_the_loop: 1
  name: Phone Com Agentic Access
  operation_count: 333
  slug: phone-com-agentic-access
  summary_line: 333 operations · 169 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: 10 DLC registration is required for SMS messaging
  name: Phone Com 10 DLC API
  phrasing_intents:
  - id: getV4AccountsByVoipId10dlcBrands
    intent: List 10DLC registered brands
    question: Which brands have I registered for 10DLC?
  - id: postV4AccountsByVoipId10dlcBrands
    intent: Register a brand for 10DLC
    question: How do I register a brand for 10DLC messaging?
  - id: getV4AccountsByVoipId10dlcCampaigns
    intent: List 10DLC campaigns
    question: Which 10DLC campaigns have I registered?
  - id: postV4AccountsByVoipId10dlcCampaigns
    intent: Register a 10DLC campaign
    question: How do I register a 10DLC campaign for SMS?
  - id: getV4AccountsByVoipId10dlcPhoneNumbers
    intent: List phone numbers registered for 10DLC SMS
    question: Which phone numbers are registered for 10DLC SMS?
  phrasing_ops: 5
  slug: phone-com-10-dlc-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: Allows you to manage access tokens issued for your account.
  name: Phone Com Access Tokens API
  phrasing_intents:
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdOauthAccessTokens
    intent: List OAuth access tokens for an extension
    question: Which OAuth access tokens have been issued to a specific extension?
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdOauthAccessTokensById
    intent: Get an OAuth access token for an extension
    question: How do I look up one OAuth access token on an extension?
  - id: deleteV4AccountsByVoipIdExtensionsByExtensionIdOauthAccessTokensById
    intent: Revoke an OAuth access token for an extension
    question: How do I revoke an OAuth token issued to an extension?
  - id: getV4AccountsByVoipIdOauthAccessTokens
    intent: List OAuth access tokens for an account
    question: Which OAuth access tokens exist for my whole account?
  - id: getV4AccountsByVoipIdOauthAccessTokensById
    intent: Get an OAuth access token
    question: How do I fetch one account-level OAuth access token?
  - id: deleteV4AccountsByVoipIdOauthAccessTokensById
    intent: Revoke an OAuth access token
    question: How do I revoke an OAuth token I issued at the account level?
  phrasing_ops: 6
  slug: phone-com-access-tokens-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: Contact which can be used for different needs, such as ordering devices
  name: Phone Com Account Contacts API
  phrasing_intents:
  - id: getV4AccountsByVoipIdContacts
    intent: List account contacts
    question: How do I list the contacts on my VoIP account?
  - id: postV4AccountsByVoipIdContacts
    intent: Add an account contact
    question: How do I add a new contact to my VoIP account?
  phrasing_ops: 2
  slug: phone-com-account-contacts-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: This page gives an overview of how to interact with your accounts.
  name: Phone Com Accounts API
  phrasing_intents:
  - id: getV4Accounts
    intent: List accounts
    question: Which accounts can I see as the authenticated user?
  - id: getV4AccountsByVoipId
    intent: Get an account
    question: What are the details of one account?
  - id: patchV4AccountsByVoipId
    intent: Update an account
    question: How do I change an account's contact or timezone?
  - id: postV4AccountsByVoipIdCancellation
    intent: Cancel an account
    question: How do I request cancellation of an account?
  phrasing_ops: 4
  slug: phone-com-accounts-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: Information about API usage statics.
  name: Phone Com API Endpoint Statistics API
  phrasing_intents:
  - id: getV4AccountsByVoipIdApiStatistics
    intent: Get API usage statistics for an account
    question: How many API calls has my account made?
  phrasing_ops: 1
  slug: phone-com-api-endpoint-statistics-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: We save API errors related to your account so you can analyze issues if for some reason you don't log error responses in your application
  name: Phone Com API Errors API
  phrasing_intents:
  - id: getV4AccountsByVoipIdApiErrors
    intent: List API errors for a VoIP account
    question: What API errors has my VoIP account generated?
  phrasing_ops: 1
  slug: phone-com-api-errors-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: Phone.com created the async-call-logs API endpoint to allow customers to download large amounts of call logs without encountering the normal Phone.com API Rate Limits. This service needs to be activat
  name: Phone Com Asynchronous Call Logs API
  phrasing_intents:
  - id: getV4AccountsByVoipIdAsyncCallLogs
    intent: List asynchronous call log files
    question: Where can I download the call log files generated for my account?
  phrasing_ops: 1
  slug: phone-com-asynchronous-call-logs-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: This service lists phone numbers that are available for purchase through Phone.com.
  name: Phone Com Available Phone Numbers API
  phrasing_intents:
  - id: getV4PhoneNumbersAvailable
    intent: List available phone numbers
    question: Which phone numbers are still available to buy?
  - id: getV4PublicPhoneNumbersAvailable
    intent: List available numbers via the public endpoint
    question: Is there a public endpoint for looking up available phone numbers?
  phrasing_ops: 2
  slug: phone-com-available-phone-numbers-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: The Blocked Calls API allows users block incoming calls from specific phone numbers. If only a part of a telephone number is provided, calls with callers ID matching the pattern will be blocked. For e
  name: Phone Com Blocked Calls API
  phrasing_intents:
  - id: postV4AccountsByVoipIdBlockedCalls
    intent: Block a phone number
    question: How do I block all calls from a particular number?
  - id: getV4AccountsByVoipIdBlockedCalls
    intent: List blocked call patterns
    question: Which phone numbers are blocked from coming into my account?
  - id: getV4AccountsByVoipIdBlockedCallsById
    intent: Get a blocked call pattern
    question: What does a specific blocked call pattern cover?
  - id: deleteV4AccountsByVoipIdBlockedCallsById
    intent: Unblock a phone number
    question: How do I stop blocking a number?
  - id: postV4AccountsByVoipIdExtensionsByExtensionIdBlockedCalls
    intent: Block a phone number pattern for an extension
    question: How do I block callers that match a phone number pattern for a VoIP extension?
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdBlockedCalls
    intent: List blocked calls for an extension
    question: Which numbers are blocked for one extension?
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdBlockedCallsById
    intent: Get a blocked call for an extension
    question: What does a blocked pattern cover for one extension?
  - id: deleteV4AccountsByVoipIdExtensionsByExtensionIdBlockedCallsById
    intent: Unblock a number for an extension
    question: How do I stop blocking a number for one extension?
  phrasing_ops: 8
  slug: phone-com-blocked-calls-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: The Call Logs API returns a list of call detail records for the account. The result includes the id, start time, creation time, caller ID, called number, direction of call, and duration in seconds. If
  name: Phone Com Call Logs API
  phrasing_intents:
  - id: getV4AccountsByVoipIdCallLogs
    intent: List call logs for an account
    question: How do I see all the calls made on my account?
  - id: getV4AccountsByVoipIdCallLogsById
    intent: Get one call log entry
    question: What details are in a single call log entry?
  - id: getV4AccountsByVoipIdCallLogsByIdRecordingDownload
    intent: Download a call log recording
    question: How do I download the audio recording of a call?
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdCallLogs
    intent: List call logs for an extension
    question: How do I see calls made by a specific extension?
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdCallLogsById
    intent: Get one call log for an extension
    question: What details are in a call log entry for a single extension?
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdCallLogsByIdRecordingDownload
    intent: Download an extension's call log recording
    question: How do I download the audio of a call made by an extension?
  phrasing_ops: 6
  slug: phone-com-call-logs-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: Aggregated calls statistics
  name: Phone Com Call Reports API
  phrasing_intents:
  - id: getV4AccountsByVoipIdCallReports
    intent: Get call usage for an account
    question: How much phone service has my account used?
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdCallReports
    intent: Get call usage for an extension
    question: How much has a specific extension used the phone service?
  phrasing_ops: 2
  slug: phone-com-call-reports-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: API users with Extension scope access token does not have access to the Phone Number API. This API helps user to retrieve available account phone numbers to be used as caller id via the /Calls API.
  name: Phone Com Caller IDs API
  phrasing_intents:
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdCallerIds
    intent: List caller ID options for an extension
    question: Which caller ID numbers can a specific extension use?
  phrasing_ops: 1
  slug: phone-com-caller-ids-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: This API places a call to the caller phone number (or caller extension ID). If that number (or extension) answers within the timeout period, then the callee DID (or extension) will be connected to the
  name: Phone Com Calls API
  phrasing_intents:
  - id: postV4AccountsByVoipIdCalls
    intent: Make a call from the account
    question: How do I dial a number from my account's phone system?
  - id: postV4AccountsByVoipIdExtensionsByExtensionIdCalls
    intent: Make a call from an extension
    question: Can an extension make a call through the account?
  phrasing_ops: 2
  slug: phone-com-calls-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: Phone.com API supports OAuth 2.0 Authorization Framework, which enables a third-party application (client) to obtain limited access to HTTP API requests. This page describes how to use the /oauth/clie
  name: Phone Com Clients API
  phrasing_intents:
  - id: getV4AccountsByVoipIdOauthClients
    intent: List OAuth clients for an account
    question: Which OAuth clients are registered on my account?
  - id: getV4AccountsByVoipIdOauthClientsById
    intent: Get an OAuth client
    question: What are the details of one OAuth client?
  - id: deleteV4AccountsByVoipIdOauthClientsById
    intent: Delete an OAuth client
    question: How do I revoke an OAuth client?
  phrasing_ops: 3
  slug: phone-com-clients-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: Represents overview of your messaging history in messenger-like format.
  name: Phone Com Conversations API
  phrasing_intents:
  - id: getV4AccountsByVoipIdConversations
    intent: List an account's conversations
    question: How do I see all the conversations on an account?
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdConversations
    intent: List an extension's conversations
    question: How do I see the conversations for one extension?
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdConversationsById
    intent: Get one conversation
    question: How do I read a single conversation?
  - id: patchV4AccountsByVoipIdExtensionsByExtensionIdConversationsById
    intent: Mark a conversation as read
    question: How do I mark a conversation as read?
  - id: deleteV4AccountsByVoipIdExtensionsByExtensionIdConversationsById
    intent: Delete a conversation
    question: How do I delete a conversation and its messages?
  phrasing_ops: 5
  slug: phone-com-conversations-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: Extension on your Phone.com account may have SIP devices associated with them. The Device API provides information about those SIP devices, such as the SIP credentials required.
  name: Phone Com Devices API
  phrasing_intents:
  - id: postV4AccountsByVoipIdDevices
    intent: Add a SIP device
    question: How do I add a generic SIP phone to my account?
  - id: getV4AccountsByVoipIdDevices
    intent: List VoIP devices
    question: Which SIP phones are registered to my account?
  - id: getV4AccountsByVoipIdDevicesById
    intent: Get a VoIP device
    question: What are the details of one SIP device?
  - id: putV4AccountsByVoipIdDevicesById
    intent: Replace a VoIP device
    question: How do I overwrite all details of a SIP device?
  - id: patchV4AccountsByVoipIdDevicesById
    intent: Patch a VoIP device
    question: Can I change just a device's name without resending everything?
  - id: deleteV4AccountsByVoipIdDevicesById
    intent: Delete a VoIP device
    question: How do I remove a SIP phone from my account?
  - id: getV4AccountsByVoipIdDevicesByIdE911
    intent: Get a device's e911 address
    question: What emergency address is set on a SIP device?
  - id: putV4AccountsByVoipIdDevicesByIdE911
    intent: Sync a device's e911 address
    question: How do I sync a SIP device's emergency address with a contact?
  phrasing_ops: 9
  slug: phone-com-devices-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: 'Callbacks represent URLs on your side which will be called by our system when event occurs. Read more: https://github.com/phonedotcom/events-integration-doc'
  name: Phone Com Events Callbacks API
  phrasing_intents:
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdIntegrationsEventsCallbacks
    intent: List an extension's event callbacks
    question: Which event callbacks are set on a particular extension?
  - id: postV4AccountsByVoipIdExtensionsByExtensionIdIntegrationsEventsCallbacks
    intent: Create an event callback on an extension
    question: How do I send call events from an extension to a webhook?
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdIntegrationsEventsCallbacksById
    intent: Get an extension event callback
    question: What config does one callback on an extension have?
  - id: patchV4AccountsByVoipIdExtensionsByExtensionIdIntegrationsEventsCallbacksById
    intent: Update an extension event callback
    question: Can I change the config of a callback on an extension?
  - id: deleteV4AccountsByVoipIdExtensionsByExtensionIdIntegrationsEventsCallbacksById
    intent: Delete an extension event callback
    question: How do I remove a callback from an extension?
  - id: getV4AccountsByVoipIdIntegrationsEventsCallbacks
    intent: List an account's event callbacks
    question: What event callbacks are attached to my account?
  - id: postV4AccountsByVoipIdIntegrationsEventsCallbacks
    intent: Create an account event callback
    question: How do I send account-wide events to a webhook?
  - id: getV4AccountsByVoipIdIntegrationsEventsCallbacksById
    intent: Get an event callback
    question: What URL and settings does a specific callback have?
  phrasing_ops: 10
  slug: phone-com-events-callbacks-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: Callback invocations statistics
  name: Phone Com Events Callbacks Health Status API
  phrasing_intents:
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdIntegrationsEventsCallbacksByIdHealth
    intent: Get health statistics for an events callback per extension
    question: How reliable are the events callbacks on my extension over time?
  - id: getV4AccountsByVoipIdIntegrationsEventsCallbacksByCallbackIdHealth
    intent: Get health statistics for a callback
    question: How do I check the health of an events callback?
  phrasing_ops: 2
  slug: phone-com-events-callbacks-health-status-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: 'Combined representation of listeners, callbacks, profiles and subscriptions. Read more: https://github.com/phonedotcom/events-integration-doc'
  name: Phone Com Events Integrations Overview API
  phrasing_intents:
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdIntegrationsEventsOverview
    intent: List event listeners and subscriptions for an extension
    question: Which event listeners and subscriptions are set up for a specific extension?
  - id: postV4AccountsByVoipIdExtensionsByExtensionIdIntegrationsEventsOverview
    intent: Create event listeners and subscriptions for an extension
    question: How do I set up a new event listener and subscriptions for an extension?
  - id: getV4AccountsByVoipIdIntegrationsEventsOverview
    intent: List event listeners and subscriptions for an account
    question: What event listeners and subscriptions exist across an account?
  - id: postV4AccountsByVoipIdIntegrationsEventsOverview
    intent: Create event listeners and subscriptions for an account
    question: How do I create event listeners and subscriptions for an entire account?
  phrasing_ops: 4
  slug: phone-com-events-integrations-overview-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: 'Listener is an entity that associates subscriptions with callbacks. Read more: https://github.com/phonedotcom/events-integration-doc'
  name: Phone Com Events Listeners API
  phrasing_intents:
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdIntegrationsEventsListeners
    intent: List event listeners on an extension
    question: Which event listeners are configured on a specific extension?
  - id: postV4AccountsByVoipIdExtensionsByExtensionIdIntegrationsEventsListeners
    intent: Create an event listener on an extension
    question: How do I get call events pushed to my server for a particular extension?
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdIntegrationsEventsListenersById
    intent: Get an event listener on an extension
    question: What callback URL and expiry does one extension listener have?
  - id: patchV4AccountsByVoipIdExtensionsByExtensionIdIntegrationsEventsListenersById
    intent: Update an extension event listener
    question: How do I rotate the callback of an event listener I already created on an extension?
  - id: deleteV4AccountsByVoipIdExtensionsByExtensionIdIntegrationsEventsListenersById
    intent: Delete an event listener on an extension
    question: How do I stop events being pushed to my server for one extension?
  - id: getV4AccountsByVoipIdIntegrationsEventsListeners
    intent: List event listeners on an account
    question: What event listeners exist across all extensions in an account?
  - id: postV4AccountsByVoipIdIntegrationsEventsListeners
    intent: Create an event listener on an account
    question: How do I get all events pushed to my server for an account?
  - id: getV4AccountsByVoipIdIntegrationsEventsListenersById
    intent: Get an event listener on an account
    question: What callback URL and expiry does one account event listener have?
  phrasing_ops: 10
  slug: phone-com-events-listeners-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: Filters functionality. If no filters defined, than all events will be processed. If filters defined, events should match all of them.
  name: Phone Com Events Listeners Filters API
  phrasing_intents:
  - id: getV4AccountsByVoipIdIntegrationsEventsListenersByListenerIdFilters
    intent: List filters on an event listener
    question: Which numbers or schedules does my event listener filter?
  - id: postV4AccountsByVoipIdIntegrationsEventsListenersByListenerIdFilters
    intent: Add a filter to an event listener
    question: How do I make an event listener only receive calls from certain numbers?
  - id: getV4AccountsByVoipIdIntegrationsEventsListenersByListenerIdFiltersById
    intent: Get one filter on an event listener
    question: What value and type does a specific listener filter have?
  - id: patchV4AccountsByVoipIdIntegrationsEventsListenersByListenerIdFiltersById
    intent: Update a filter on an event listener
    question: Can I change the value of an existing listener filter?
  - id: deleteV4AccountsByVoipIdIntegrationsEventsListenersByListenerIdFiltersById
    intent: Remove a filter from an event listener
    question: How do I stop an event listener from filtering certain numbers?
  phrasing_ops: 5
  slug: phone-com-events-listeners-filters-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: 'Defines what kind of events should generate a callback. Read more: https://github.com/phonedotcom/events-integration-doc'
  name: Phone Com Events Listeners Subscriptions API
  phrasing_intents:
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdIntegrationsEventsListenersByListenerIdSubscriptions
    intent: List event listener subscriptions on an extension
    question: Which event listener subscriptions are set up on a specific extension?
  - id: postV4AccountsByVoipIdExtensionsByExtensionIdIntegrationsEventsListenersByListenerIdSubscriptions
    intent: Create an event subscription for an extension
    question: Can I subscribe a specific extension to an event listener?
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdIntegrationsEventsListenersByListenerIdSubscriptionsById
    intent: Get an extension listener subscription
    question: What tags does a particular extension listener subscription watch?
  - id: patchV4AccountsByVoipIdExtensionsByExtensionIdIntegrationsEventsListenersByListenerIdSubscriptionsById
    intent: Update tags on an extension event subscription
    question: Can I change the tags on an extension's existing event listener subscription?
  - id: deleteV4AccountsByVoipIdExtensionsByExtensionIdIntegrationsEventsListenersByListenerIdSubscriptionsById
    intent: Unsubscribe an extension listener
    question: How do I stop an extension's event listener from watching events?
  - id: getV4AccountsByVoipIdIntegrationsEventsListenersByListenerIdSubscriptions
    intent: List event listener subscriptions
    question: Which event listener subscriptions exist for a listener across an account?
  - id: postV4AccountsByVoipIdIntegrationsEventsListenersByListenerIdSubscriptions
    intent: Create an account-wide event subscription
    question: Can I subscribe a whole account to an event listener?
  - id: getV4AccountsByVoipIdIntegrationsEventsListenersByListenerIdSubscriptionsById
    intent: Get an event listener subscription
    question: What tags does a particular account subscription use?
  phrasing_ops: 9
  slug: phone-com-events-listeners-subscriptions-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: A Profile allows to specify a notifications email for a callback. Notifications are emitted when there is a need to notify the callback owner of some issues like timeouts, or de-registration of the ca
  name: Phone Com Events Profiles API
  phrasing_intents:
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdIntegrationsEventsProfiles
    intent: List event profiles for an extension
    question: Which event profiles are set up on a specific extension?
  - id: postV4AccountsByVoipIdExtensionsByExtensionIdIntegrationsEventsProfiles
    intent: Create an event profile on an extension
    question: How do I create an event profile for a callback on an extension?
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdIntegrationsEventsProfilesById
    intent: Get an event profile on an extension
    question: What are the details of one event profile on an extension?
  - id: patchV4AccountsByVoipIdExtensionsByExtensionIdIntegrationsEventsProfilesById
    intent: Update an event profile on an extension
    question: Can I rename an event profile on an extension?
  - id: deleteV4AccountsByVoipIdExtensionsByExtensionIdIntegrationsEventsProfilesById
    intent: Delete an event profile on an extension
    question: How do I delete an event profile from an extension?
  - id: getV4AccountsByVoipIdIntegrationsEventsProfiles
    intent: List event profiles for an account
    question: Which event profiles exist across all extensions of an account?
  - id: postV4AccountsByVoipIdIntegrationsEventsProfiles
    intent: Create an event profile for an account
    question: How do I create an event profile at the account level?
  - id: getV4AccountsByVoipIdIntegrationsEventsProfilesById
    intent: Get an events profile
    question: What does a user's events profile contain?
  phrasing_ops: 10
  slug: phone-com-events-profiles-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: An Express Service Code is required when a customer calls Phone.com for support. With the following services, customer may retrieve the Express Service Code associated with his/her account
  name: Phone Com Express Service Codes API
  phrasing_intents:
  - id: getV4AccountsByVoipIdExpressServiceCodes
    intent: List an account's Express Service Codes
    question: What Express Service Codes are configured on my account?
  - id: getV4AccountsByVoipIdExpressServiceCodesById
    intent: Get an account Express Service Code
    question: How do I look up one service code on my account?
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdExpressServiceCodes
    intent: List an extension's Express Service Codes
    question: Which Express Service Codes belong to a specific extension?
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdExpressServiceCodesById
    intent: Get an extension Express Service Code
    question: How do I view one service code on an extension?
  phrasing_ops: 4
  slug: phone-com-express-service-codes-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: The entries in an extension's address book can be divided into any number of groups. This page gives an overview.
  name: Phone Com Extension Contact Groups API
  phrasing_intents:
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdContactGroups
    intent: List a phone extension's contact groups
    question: Which contact groups does an extension have?
  - id: postV4AccountsByVoipIdExtensionsByExtensionIdContactGroups
    intent: Create a contact group
    question: How do I add a new contact group to an extension?
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdContactGroupsById
    intent: Get a contact group
    question: What are the details of one contact group?
  - id: putV4AccountsByVoipIdExtensionsByExtensionIdContactGroupsById
    intent: Rename a contact group
    question: How do I rename an existing contact group?
  - id: deleteV4AccountsByVoipIdExtensionsByExtensionIdContactGroupsById
    intent: Delete a contact group
    question: How do I remove a contact group from the address book?
  phrasing_ops: 5
  slug: phone-com-extension-contact-groups-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: Each extension at Phone.com can have an address book with any number of contacts.
  name: Phone Com Extension Contacts API
  phrasing_intents:
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdContacts
    intent: List an extension's address book contacts
    question: How do I see all the contacts saved in one of my extensions' address books?
  - id: postV4AccountsByVoipIdExtensionsByExtensionIdContacts
    intent: Add a contact to an extension's address book
    question: How do I add a new person to my extension's phone book?
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdContactsById
    intent: Get one extension contact
    question: What are the details of a single contact in my extension's address book?
  - id: putV4AccountsByVoipIdExtensionsByExtensionIdContactsById
    intent: Replace an extension contact
    question: How do I overwrite an entire contact record in my extension's address book?
  - id: deleteV4AccountsByVoipIdExtensionsByExtensionIdContactsById
    intent: Delete an extension contact
    question: How do I remove a contact from my extension's address book?
  - id: patchV4AccountsByVoipIdExtensionsByExtensionIdContactsById
    intent: Update an extension contact
    question: How do I change just one phone number on an existing contact?
  phrasing_ops: 6
  slug: phone-com-extension-contacts-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: Your Phone.com account will have one or more extensions.
  name: Phone Com Extensions API
  phrasing_intents:
  - id: getV4AccountsByVoipIdExtensions
    intent: List extensions in an account
    question: Which extensions are set up in my account?
  - id: postV4AccountsByVoipIdExtensions
    intent: Create an extension
    question: How do I add a new extension to my account?
  - id: getV4AccountsByVoipIdExtensionsByExtensionId
    intent: Get an extension's details
    question: What are the settings of one extension in my account?
  - id: putV4AccountsByVoipIdExtensionsByExtensionId
    intent: Replace an extension's settings
    question: How do I overwrite all settings of an extension at once?
  - id: patchV4AccountsByVoipIdExtensionsByExtensionId
    intent: Update an extension's settings
    question: How do I change just the voicemail settings of an extension?
  - id: deleteV4AccountsByVoipIdExtensionsByExtensionId
    intent: Delete an extension
    question: How do I remove an extension from my account?
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdExtensions
    intent: List extensions for an extension user
    question: Which extensions can a user see on the account?
  phrasing_ops: 7
  slug: phone-com-extensions-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: Phone.com customers can fax outbound documents via the Control Panel or API; They can also receive incoming fax into one of the Extension mailbox. The Fax API service allows users send a fax, list all
  name: Phone Com Fax API
  phrasing_intents:
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdFax
    intent: List fax received by an extension
    question: How do I see all faxes received by a specific extension?
  - id: postV4AccountsByVoipIdExtensionsByExtensionIdFax
    intent: Send a fax from an extension
    question: How do I send a fax from a specific extension?
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdFaxById
    intent: Get a fax received by an extension
    question: How do I view one fax received by an extension?
  - id: patchV4AccountsByVoipIdExtensionsByExtensionIdFaxById
    intent: Mark an extension fax as read
    question: How do I mark a fax received by an extension as read?
  - id: deleteV4AccountsByVoipIdExtensionsByExtensionIdFaxById
    intent: Delete a fax received by an extension
    question: How do I delete a fax that came in to an extension?
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdFaxByIdDownload
    intent: Download a fax received by an extension
    question: How do I download a fax that came in to an extension?
  - id: getV4AccountsByVoipIdFax
    intent: List all faxes in an account
    question: How do I see every fax sent or received in an account?
  - id: postV4AccountsByVoipIdFax
    intent: Send a fax from an account
    question: How do I send a fax from my account without picking an extension?
  phrasing_ops: 12
  slug: phone-com-fax-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: AI-based help system
  name: Phone Com Help Requests API
  phrasing_intents:
  - id: postV4AccountsByVoipIdHelpRequests
    intent: Ask a help question about Phone.com services
    question: How do I get an AI answer to a question about Phone.com?
  phrasing_ops: 1
  slug: phone-com-help-requests-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: Invoices also knows as billing statements. "billing-api" scope is required for the token
  name: Phone Com Invoices API
  phrasing_intents:
  - id: getV4AccountsByVoipIdInvoices
    intent: List billing statements
    question: What billing statements have been issued to my account?
  - id: getV4AccountsByVoipIdInvoicesById
    intent: Get one billing statement
    question: How do I see the line items on a single invoice?
  phrasing_ops: 2
  slug: phone-com-invoices-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: '[DEPRECATED; use Events Listeners] At the heart of every telephony system is the Events Engine. At Phone.com, our customers (and their call traffic) emit millions of events per day. These events play '
  name: Phone Com Listeners API
  phrasing_intents:
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdListeners
    intent: List an extension's event listeners
    question: Which event listeners are set up on a specific extension?
  - id: postV4AccountsByVoipIdExtensionsByExtensionIdListeners
    intent: Add an event listener to an extension
    question: How do I subscribe an event to a specific extension?
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdListenersById
    intent: Get an extension listener
    question: What are the settings of one event listener on an extension?
  - id: putV4AccountsByVoipIdExtensionsByExtensionIdListenersById
    intent: Update an extension listener
    question: How do I change the settings of an event listener on an extension?
  - id: deleteV4AccountsByVoipIdExtensionsByExtensionIdListenersById
    intent: Delete an extension listener
    question: How do I remove an event listener from an extension?
  - id: getV4AccountsByVoipIdListeners
    intent: List an account's event listeners
    question: Which event listeners are set up at the account level?
  - id: postV4AccountsByVoipIdListeners
    intent: Add an event listener to an account
    question: How do I subscribe an event at the account level?
  - id: getV4AccountsByVoipIdListenersById
    intent: Get an account event listener
    question: What are the settings of one account-wide event listener?
  phrasing_ops: 10
  slug: phone-com-listeners-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: With Live Receptionist and Phone.com, your business can now have its very own live answering service, adding versatility, flexibility, and availability to your company no matter the size.
  name: Phone Com Live Answer API
  phrasing_intents:
  - id: getV4AccountsByVoipIdLiveAnswer
    intent: List live answer scripts
    question: Which live answer scripts are set up for my account?
  - id: postV4AccountsByVoipIdLiveAnswer
    intent: Create a live answer script
    question: How do I set up a live answer script for my account?
  - id: getV4AccountsByVoipIdLiveAnswerById
    intent: Get a live answer script
    question: What greeting and contacts does a specific live answer script use?
  - id: deleteV4AccountsByVoipIdLiveAnswerById
    intent: Delete a live answer script
    question: How do I remove a live answer script I no longer use?
  - id: patchV4AccountsByVoipIdLiveAnswerById
    intent: Update a live answer script
    question: Can I change the greeting on an existing live answer script?
  phrasing_ops: 5
  slug: phone-com-live-answer-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: Usage of live answer script by other Phone.com resources.
  name: Phone Com Live Answer Usage API
  phrasing_intents:
  - id: getV4AccountsByVoipIdLiveAnswerByIdUsage
    intent: List objects using a Live Answer script
    question: Which calls and messages use a particular Live Answer script?
  phrasing_ops: 1
  slug: phone-com-live-answer-usage-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: Information about available Live Answer vendors
  name: Phone Com Live Answer Vendor API
  phrasing_intents:
  - id: getV4AccountsByVoipIdLiveAnswerVendors
    intent: List live answer vendors
    question: Which live answer vendors are available for my account?
  phrasing_ops: 1
  slug: phone-com-live-answer-vendor-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: Live Answer Vendor Tokens are required for some integrations
  name: Phone Com Live Answer Vendor Token API
  phrasing_intents:
  - id: postV4AccountsByVoipIdLiveAnswerVendorsByVendorIdTokens
    intent: Create a token for a live answer vendor
    question: How do I get a token for a live answer integration?
  phrasing_ops: 1
  slug: phone-com-live-answer-vendor-token-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: 'Your Phone.com account has two kinds of media that can be used in various ways: Hold Music and Greetings. Hold Music can be used in routes, queues, and anywhere the caller might be placed on hold. You'
  name: Phone Com Media API
  phrasing_intents:
  - id: postV4AccountsByVoipIdExtensionsByExtensionIdMedia
    intent: Add a greeting or hold music to an extension
    question: How do I upload a hold music file to a single extension?
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdMedia
    intent: List an extension's media recordings
    question: What hold music and greetings are stored on a specific extension?
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdMediaById
    intent: Get an extension's media recording
    question: What are the details of one hold music file on an extension?
  - id: putV4AccountsByVoipIdExtensionsByExtensionIdMediaById
    intent: Replace an extension's media recording
    question: How do I replace an existing hold music file on an extension?
  - id: deleteV4AccountsByVoipIdExtensionsByExtensionIdMediaById
    intent: Delete an extension's media recording
    question: How do I remove a hold music file from one extension?
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdMediaByIdDownload
    intent: Download an extension's media recording
    question: How do I download a hold music file from one extension?
  - id: postV4AccountsByVoipIdMedia
    intent: Add a greeting or hold music to an account
    question: How do I upload a hold music file to the whole account?
  - id: getV4AccountsByVoipIdMedia
    intent: List an account's media recordings
    question: What hold music and greetings are stored at the account level?
  phrasing_ops: 12
  slug: phone-com-media-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: Usage of media file by other Phone.com resources.
  name: Phone Com Media Usage API
  phrasing_intents:
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdMediaByIdUsage
    intent: List where a media file is used on an extension
    question: Which extensions use a particular hold music or greeting?
  - id: getV4AccountsByVoipIdMediaByIdUsage
    intent: List where a media file is used across the account
    question: What objects in my account use a given greeting or hold music?
  phrasing_ops: 2
  slug: phone-com-media-usage-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: We've all been on the consuming side of a phone menu before. You call a company and hear, 'Press '1' for Sales. Press '2' for Support. Press '0' for the operator.' With Phone.com you can create your o
  name: Phone Com Menus API
  phrasing_intents:
  - id: postV4AccountsByVoipIdMenus
    intent: Create an IVR menu
    question: How do I set up a new IVR menu with options?
  - id: getV4AccountsByVoipIdMenus
    intent: List IVR menus
    question: What IVR menus are set up for my account?
  - id: getV4AccountsByVoipIdMenusById
    intent: Get an IVR menu
    question: What options and timeout handler does a specific menu have?
  - id: putV4AccountsByVoipIdMenusById
    intent: Replace an IVR menu
    question: How do I overwrite an existing menu's options?
  - id: deleteV4AccountsByVoipIdMenusById
    intent: Delete an IVR menu
    question: How do I remove an IVR menu?
  phrasing_ops: 5
  slug: phone-com-menus-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: Phone.com’s standard phone service lets you send and receive SMS/MMS messages using your Phone.com numbers. The Phone.com API extends this functionality, letting you send SMS/MMS messages from your ap
  name: Phone Com Messages API
  phrasing_intents:
  - id: postV4AccountsByVoipIdExtensionsByExtensionIdMessages
    intent: Send a message from an extension
    question: How do I send a text from a specific extension to a phone number?
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdMessages
    intent: List an extension's messages
    question: What text messages has a specific extension received or sent?
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdMessagesById
    intent: Get one message on an extension
    question: What does a specific message on an extension say?
  - id: patchV4AccountsByVoipIdExtensionsByExtensionIdMessagesById
    intent: Mark an extension message read or unread
    question: How do I mark a message on an extension as read?
  - id: deleteV4AccountsByVoipIdExtensionsByExtensionIdMessagesById
    intent: Delete a message on an extension
    question: How do I delete a message from an extension?
  - id: postV4AccountsByVoipIdMessages
    intent: Send a message from an account
    question: How do I send a text from my account's phone number?
  - id: getV4AccountsByVoipIdMessages
    intent: List messages across an account
    question: What messages have been sent or received across my whole account?
  - id: getV4AccountsByVoipIdMessagesById
    intent: Get one message in an account
    question: What does a specific message in my account say?
  phrasing_ops: 10
  slug: phone-com-messages-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: The OAuth 2.0 Authorization Framework enables a third-party application to obtain limited access to HTTP API requests which require an access token. This page describes how to use the /oauth/authoriza
  name: Phone Com OAuth API
  phrasing_intents:
  - id: postV4OauthAccessToken
    intent: Create an access token
    question: How do I get a new access token for my app?
  - id: getV4OauthAccessToken
    intent: Look up an access token's scope and expiry
    question: Which scopes and when does my current access token expire?
  - id: deleteV4OauthAccessToken
    intent: Revoke the current access token
    question: How do I revoke the access token I'm currently using?
  - id: getV4OauthAccessTokenDetails
    intent: Get full details of the current access token
    question: What full information is available about the access token I'm using?
  - id: postV4OauthAccessTokenNotes
    intent: Add a note to the current access token
    question: Can I tag my current access token with a note for identification?
  phrasing_ops: 5
  slug: phone-com-oauth-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: History of the orders of physical devices
  name: Phone Com Orders API
  phrasing_intents:
  - id: getV4AccountsByVoipIdOrders
    intent: List past orders
    question: What orders has my account placed in the past?
  - id: postV4AccountsByVoipIdOrders
    intent: Order new devices
    question: How do I order new phones for my account?
  - id: getV4AccountsByVoipIdOrdersById
    intent: Get an order
    question: What's the status of a specific order?
  - id: patchV4AccountsByVoipIdOrdersById
    intent: Cancel an order
    question: How do I cancel an order that hasn't been processed yet?
  phrasing_ops: 4
  slug: phone-com-orders-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: Phone.com accepts credit card payment, and the Account Payment Methods API allows users to add, list, get, update and delete a credit card payment method. "billing-api" scope is required for the token
  name: Phone Com Payment Methods API
  phrasing_intents:
  - id: getV4AccountsByVoipIdPaymentMethods
    intent: List an account's payment methods
    question: Which credit cards are on file for my account?
  - id: postV4AccountsByVoipIdPaymentMethods
    intent: Add a payment method to an account
    question: How do I add a credit card to my account?
  - id: getV4AccountsByVoipIdPaymentMethodsById
    intent: Get one payment method
    question: What card details are stored for a specific payment method?
  - id: patchV4AccountsByVoipIdPaymentMethodsById
    intent: Set a payment method's status
    question: How do I make a payment method the primary card?
  - id: deleteV4AccountsByVoipIdPaymentMethodsById
    intent: Delete a payment method
    question: How do I remove a card from my account?
  phrasing_ops: 5
  slug: phone-com-payment-methods-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: API for payments
  name: Phone Com Payments API
  phrasing_intents:
  - id: getV4AccountsByVoipIdPayments
    intent: List payments on an account
    question: What payments have been made on my account?
  - id: postV4AccountsByVoipIdPayments
    intent: Charge a payment method
    question: How do I charge a customer's card on my account?
  phrasing_ops: 2
  slug: phone-com-payments-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: Allows to manage phone numbers reservations.
  name: Phone Com Phone Number Reservation API
  phrasing_intents:
  - id: postV4AccountsByVoipIdPhoneNumbersReserved
    intent: Reserve a phone number for my account
    question: How do I reserve a phone number for my own VoIP account?
  - id: postV4PublicPhoneNumbersReserved
    intent: Reserve a phone number through the public endpoint
    question: Can I reserve a phone number without logging in to my account?
  phrasing_ops: 2
  slug: phone-com-phone-number-reservation-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: Your Phone.com account has one or more phone numbers registered to it.
  name: Phone Com Phone Numbers API
  phrasing_intents:
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdPhoneNumbers
    intent: List phone numbers on an extension
    question: Which phone numbers are assigned to a specific extension?
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdPhoneNumbersById
    intent: Get a phone number on an extension
    question: What are the settings of one number assigned to an extension?
  - id: getV4AccountsByVoipIdPhoneNumbers
    intent: List all phone numbers on an account
    question: What phone numbers are registered to my account?
  - id: postV4AccountsByVoipIdPhoneNumbers
    intent: Add a phone number to an account
    question: How do I add a new phone number to my account?
  - id: deleteV4AccountsByVoipIdPhoneNumbersById
    intent: Delete a phone number
    question: How do I remove a phone number from my account?
  - id: getV4AccountsByVoipIdPhoneNumbersById
    intent: Get a phone number
    question: What are the details of one phone number on my account?
  - id: patchV4AccountsByVoipIdPhoneNumbersById
    intent: Patch a phone number's settings
    question: Can I change just the caller ID on a number without resending everything?
  - id: putV4AccountsByVoipIdPhoneNumbersById
    intent: Replace a phone number's settings
    question: How do I overwrite all settings of an existing phone number?
  phrasing_ops: 8
  slug: phone-com-phone-numbers-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: '[DEPRECATED] This interface allows you to try to obtain basic information about any phone number (CNAME, line type, etc)'
  name: Phone Com Phone Numbers Meta Information API
  phrasing_intents:
  - id: getV4PhoneNumbersMeta
    intent: Get meta information for phone numbers
    question: What carrier and type does a phone number have?
  phrasing_ops: 1
  slug: phone-com-phone-numbers-meta-information-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  conformant_ops: 0
  description: Price List
  name: Phone Com Price List API
  phrasing_intents:
  - id: getV4AccountsByVoipIdDevicesAccessoriesPriceList
    intent: Get accessory prices for a subaccount
    question: What accessories can I buy for my subaccount's phones?
  - id: getV4DevicesAccessoriesPriceList
    intent: Get the public accessory price list
    question: What accessories are available to buy, without logging in?
  phrasing_ops: 2
  slug: phone-com-price-list-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  conformant_ops: 0
  description: Prices and taxes
  name: Phone Com Prices API
  phrasing_intents:
  - id: getV4AccountsByVoipIdDeviceExtensionsPriceList
    intent: Get device extension prices for an account
    question: What does each device extension cost on my account?
  - id: getV4AccountsByVoipIdDevicesPriceList
    intent: Get device prices for an account
    question: Which phones can I buy for my account?
  - id: getV4AccountsByVoipIdShippingPriceList
    intent: Get shipping prices for an account
    question: How much does shipping cost for my account?
  - id: postV4AccountsByVoipIdTaxCalculations
    intent: Calculate taxes for an account
    question: How much tax would apply to an order on my account?
  - id: getV4DevicesPriceList
    intent: Get the public device price list
    question: What phones are available to buy publicly?
  - id: postV4PublicTaxCalculations
    intent: Calculate public taxes
    question: Can I calculate tax for a public contact and items?
  phrasing_ops: 6
  slug: phone-com-prices-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: Profile
  name: Phone Com Profile API
  phrasing_intents:
  - id: postV4AccountsByVoipIdProfilePassword
    intent: Change a VoIP account password
    question: How do I change the password on a VoIP account?
  phrasing_ops: 1
  slug: phone-com-profile-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: Queues are used when you want to direct calls to a pool of phone numbers and/or extensions. A common utilization of queues is for Customer Service call centers. When a queue is configured on your phon
  name: Phone Com Queue Members API
  phrasing_intents:
  - id: postV4AccountsByVoipIdQueuesByQueueIdMembers
    intent: Add a member to a queue
    question: How do I add an extension to a queue?
  - id: getV4AccountsByVoipIdQueuesByQueueIdMembers
    intent: List members of a queue
    question: Who is currently in a queue?
  - id: getV4AccountsByVoipIdQueuesByQueueIdMembersById
    intent: Get a queue member
    question: What priority does a specific queue member have?
  - id: deleteV4AccountsByVoipIdQueuesByQueueIdMembersById
    intent: Remove a member from a queue
    question: How do I take a caller off a queue?
  phrasing_ops: 4
  slug: phone-com-queue-members-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: Queues are used when you want to direct calls to a pool of phone numbers and/or extensions. A common utilization of queues is for Customer Service call centers. When a queue is configured on your phon
  name: Phone Com Queues API
  phrasing_intents:
  - id: postV4AccountsByVoipIdQueues
    intent: Create a call queue
    question: How do I set up a new queue for incoming calls?
  - id: getV4AccountsByVoipIdQueues
    intent: List call queues for an account
    question: Which queues are set up on my account?
  - id: getV4AccountsByVoipIdQueuesById
    intent: Get a call queue
    question: What are the settings of one specific queue?
  - id: putV4AccountsByVoipIdQueuesById
    intent: Replace a call queue
    question: How do I overwrite all settings of an existing queue?
  - id: patchV4AccountsByVoipIdQueuesById
    intent: Update a call queue
    question: How do I change just the hold music on an existing queue?
  - id: deleteV4AccountsByVoipIdQueuesById
    intent: Delete a call queue
    question: How do I remove a queue I no longer use?
  phrasing_ops: 6
  slug: phone-com-queues-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: The Account OAuth Clients API supports redirect-uri. Since an OAuth Client is created by a Phone.com admin who does not know what redirect uris should be assigned, API users may use the OAuth Client R
  name: Phone Com Redirect URIs API
  phrasing_intents:
  - id: getV4AccountsByVoipIdOauthClientsByOauthClientIdRedirectUris
    intent: List OAuth client redirect URIs
    question: Which redirect URIs are registered for my OAuth client?
  - id: postV4AccountsByVoipIdOauthClientsByOauthClientIdRedirectUris
    intent: Add a redirect URI to an OAuth client
    question: How do I register a redirect URL for an OAuth client?
  - id: getV4AccountsByVoipIdOauthClientsByOauthClientIdRedirectUrisById
    intent: Get an OAuth client redirect URI
    question: What URL is stored for one redirect URI of my OAuth client?
  - id: deleteV4AccountsByVoipIdOauthClientsByOauthClientIdRedirectUrisById
    intent: Remove an OAuth client redirect URI
    question: How do I remove a redirect URL from an OAuth client?
  phrasing_ops: 4
  slug: phone-com-redirect-uris-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: Routes, a.k.a. 'Call Handling Rules' or 'Presets', are used to tell Phone.com how to handle incoming phone calls. They can be used to connect your Phone.com phone number to an extension, a menu, a cal
  name: Phone Com Routes API
  phrasing_intents:
  - id: postV4AccountsByVoipIdExtensionsByExtensionIdRoutes
    intent: Add a route to an extension
    question: How do I route calls to a specific extension?
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdRoutes
    intent: List an extension's call routes
    question: Which call routing rules are set up for one extension?
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdRoutesById
    intent: Get one extension route
    question: What rules does a particular extension route use?
  - id: putV4AccountsByVoipIdExtensionsByExtensionIdRoutesById
    intent: Replace an extension route
    question: How do I overwrite all the rules on an extension route?
  - id: patchV4AccountsByVoipIdExtensionsByExtensionIdRoutesById
    intent: Patch an extension-level route
    question: Can I change the rules on a route defined on a specific extension?
  - id: deleteV4AccountsByVoipIdExtensionsByExtensionIdRoutesById
    intent: Delete an extension route
    question: How do I remove a route from one extension?
  - id: postV4AccountsByVoipIdRoutes
    intent: Add a route to an account
    question: How do I create a route that applies across the whole account?
  - id: getV4AccountsByVoipIdRoutes
    intent: List an account's call routes
    question: Which routes are defined at the account level?
  phrasing_ops: 12
  slug: phone-com-routes-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: API for managing postponed (scheduled) API requests. "scheduled-requests" scope is required for the token.
  name: Phone Com Scheduled Requests API
  phrasing_intents:
  - id: postV4AccountsByVoipIdExtensionsByExtensionIdScheduledRequests
    intent: Schedule a request for an extension
    question: How do I have an API call made to my extension at a future time?
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdScheduledRequests
    intent: List scheduled requests for an extension
    question: Which scheduled requests are queued for a specific extension?
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdScheduledRequestsById
    intent: Get a scheduled request for an extension
    question: What are the details of one scheduled request on an extension?
  - id: deleteV4AccountsByVoipIdExtensionsByExtensionIdScheduledRequestsById
    intent: Delete a scheduled request for an extension
    question: How do I cancel a scheduled request on an extension?
  - id: postV4AccountsByVoipIdScheduledRequests
    intent: Schedule a request for an account
    question: How do I schedule an API call for my whole account?
  - id: getV4AccountsByVoipIdScheduledRequests
    intent: List scheduled requests for an account
    question: Which scheduled requests are queued across my whole account?
  - id: getV4AccountsByVoipIdScheduledRequestsById
    intent: Get a scheduled request
    question: What are the details of one scheduled request in my account?
  - id: deleteV4AccountsByVoipIdScheduledRequestsById
    intent: Delete a scheduled request
    question: How do I cancel a scheduled request in my account?
  phrasing_ops: 8
  slug: phone-com-scheduled-requests-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: 'Schedules are used at various places in your Phone.com account. A schedule can specify a recurring weekly pattern such as ''Monday through Friday'' or a single time period such as ''Thanksgiving Weekend '
  name: Phone Com Schedules API
  phrasing_intents:
  - id: getV4AccountsByVoipIdSchedules
    intent: List call schedules
    question: What call schedules are set up for my account?
  - id: postV4AccountsByVoipIdSchedules
    intent: Create a call schedule
    question: How do I set up a recurring call schedule?
  - id: getV4AccountsByVoipIdSchedulesById
    intent: Get a call schedule
    question: What time slots does one schedule cover?
  - id: putV4AccountsByVoipIdSchedulesById
    intent: Replace a call schedule
    question: How do I overwrite a schedule's items completely?
  - id: patchV4AccountsByVoipIdSchedulesById
    intent: Update a call schedule
    question: Can I change just the name of a schedule?
  - id: deleteV4AccountsByVoipIdSchedulesById
    intent: Delete a call schedule
    question: How do I remove a schedule?
  phrasing_ops: 6
  slug: phone-com-schedules-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: '[DEPRECATED; use Messages] Phone.com’s standard phone service lets you send and receive SMS messages using your Phone.com numbers. The Phone.com API extends this functionality, letting you send SMS me'
  name: Phone Com SMS API
  phrasing_intents:
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdSms
    intent: List SMS for an extension
    question: Can I see all SMS messages sent or received by one extension?
  - id: postV4AccountsByVoipIdExtensionsByExtensionIdSms
    intent: Send an SMS from an extension
    question: How do I send a text message from a specific extension?
  - id: deleteV4AccountsByVoipIdExtensionsByExtensionIdSms
    intent: Delete SMS for an extension
    question: Can I delete several SMS messages from one extension at once?
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdSmsById
    intent: Get one SMS for an extension
    question: What are the details of a single SMS sent or received by an extension?
  - id: patchV4AccountsByVoipIdExtensionsByExtensionIdSmsById
    intent: Mark an extension SMS as read
    question: How do I mark a single SMS from an extension as read?
  - id: deleteV4AccountsByVoipIdExtensionsByExtensionIdSmsById
    intent: Delete an SMS sent by an extension
    question: Can I delete an SMS that was sent through an extension?
  - id: getV4AccountsByVoipIdSms
    intent: List SMS for an account
    question: Can I see all SMS messages across every extension in my account?
  - id: postV4AccountsByVoipIdSms
    intent: Send an SMS from an account
    question: How do I send a text message from my account without picking an extension?
  phrasing_ops: 12
  slug: phone-com-sms-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: Account snapshots
  name: Phone Com Snapshots API
  phrasing_intents:
  - id: getV4AccountsByVoipIdSnapshots
    intent: List account snapshots
    question: How do I get a snapshot of my account's data?
  - id: getV4AccountsByVoipIdSnapshotsById
    intent: Get an account snapshot
    question: How do I fetch one account snapshot by ID?
  phrasing_ops: 2
  slug: phone-com-snapshots-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: This page gives an overview of how to interact with your subaccounts. Subaccounts are the same as master accounts in terms of the functionality Phone.com supports. The main difference is that subaccou
  name: Phone Com Subaccounts API
  phrasing_intents:
  - id: getV4AccountsByVoipIdSubaccounts
    intent: List subaccounts under a master account
    question: How do I see the subaccounts of a master account?
  - id: postV4AccountsByVoipIdSubaccounts
    intent: Create a subaccount
    question: How do I add a new subaccount to my account?
  - id: postV4AccountsByVoipIdSubaccountsVerification
    intent: Request a subaccount verification code
    question: How do I get the confirmation code for a new subaccount?
  phrasing_ops: 3
  slug: phone-com-subaccounts-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: You can submit support request via API, it will be delivered to our API team
  name: Phone Com Support Requests API
  phrasing_intents:
  - id: postV4AccountsByVoipIdExtensionsByExtensionIdSupportRequests
    intent: Submit a support request for an extension
    question: How do I report a problem with one specific extension?
  - id: postV4AccountsByVoipIdSupportRequests
    intent: Submit a support request for an account
    question: How do I open a support ticket for my whole account?
  phrasing_ops: 2
  slug: phone-com-support-requests-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  conformant_ops: 1
  description: The System endpoints API from Phone Com — 2 operation(s) for system endpoints.
  name: Phone Com System endpoints API
  phrasing_intents:
  - id: getSwaggerYaml
    intent: Download the API specification as YAML
    question: Where can I download the full API specification in YAML format?
  - id: getV4Ping
    intent: Check API health
    question: Is the API up and responding right now?
  phrasing_ops: 2
  slug: phone-com-system-endpoints-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: Transactions (charges, taxes, payments, etc.). "billing-api" scope is required for the token.
  name: Phone Com Transactions API
  phrasing_intents:
  - id: getV4AccountsByVoipIdInvoicesByInvoiceIdTransactions
    intent: List transactions on a billing statement
    question: What charges made up a customer's invoice?
  - id: getV4AccountsByVoipIdInvoicesByInvoiceIdTransactionsById
    intent: Get one transaction on a billing statement
    question: How do I see the details of a single charge on an invoice?
  phrasing_ops: 2
  slug: phone-com-transactions-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: 'SIP Trunks are used to connect your Phone.com account to your PBX. NOTE: SIP Trunking Customers Only -- Your Phone.com account must have SIP Trunking enabled in order to use any of our trunking featur'
  name: Phone Com Trunks API
  phrasing_intents:
  - id: postV4AccountsByVoipIdTrunks
    intent: Add a SIP trunk
    question: How do I add a trunk that points to my SIP server?
  - id: getV4AccountsByVoipIdTrunks
    intent: List an account's trunks
    question: Which trunks are configured on my account?
  - id: getV4AccountsByVoipIdTrunksById
    intent: Get a SIP trunk
    question: What URI and call limits does one trunk have?
  - id: putV4AccountsByVoipIdTrunksById
    intent: Replace a SIP trunk's settings
    question: How do I overwrite all the settings of an existing trunk?
  - id: patchV4AccountsByVoipIdTrunksById
    intent: Update a SIP trunk's settings
    question: Can I change just a trunk's name or URI without resending everything?
  - id: deleteV4AccountsByVoipIdTrunksById
    intent: Delete a SIP trunk
    question: How do I remove a trunk I no longer use?
  phrasing_ops: 6
  slug: phone-com-trunks-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: Users functionality
  name: Phone Com User API
  phrasing_intents:
  - id: getV4AccountsByVoipIdUsers
    intent: List users on an account
    question: Who are the users on my account?
  - id: postV4AccountsByVoipIdUsers
    intent: Add a user to an account
    question: How do I add a new user to my account?
  - id: getV4AccountsByVoipIdUsersStatistics
    intent: Get user statistics for an account
    question: How many users are on my account and how many are active?
  - id: getV4AccountsByVoipIdUsersById
    intent: Get a user on an account
    question: What are the details of one user on my account?
  - id: deleteV4AccountsByVoipIdUsersById
    intent: Delete a user from an account
    question: How do I remove a user from my account?
  - id: patchV4AccountsByVoipIdUsersById
    intent: Update a user's profile
    question: Can I change a user's email or timezone?
  - id: postV4AccountsByVoipIdUsersByIdAvatar
    intent: Set a user's avatar
    question: How do I upload a profile photo for a user?
  - id: postV4AccountsByVoipIdUsersByIdInvitations
    intent: Send a user an invitation email
    question: How do I invite a user to join my account?
  phrasing_ops: 9
  slug: phone-com-user-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: Endpoints for managing scheduled video conferences
  name: Phone Com Video Conferences API
  phrasing_intents:
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdVideoConferences
    intent: List an extension's video conferences
    question: Which video conferences are scheduled for my extension?
  - id: postV4AccountsByVoipIdExtensionsByExtensionIdVideoConferences
    intent: Schedule a video conference
    question: How do I schedule a video conference for my extension?
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdVideoConferencesById
    intent: Get a video conference
    question: What are the details of a scheduled video conference?
  - id: putV4AccountsByVoipIdExtensionsByExtensionIdVideoConferencesById
    intent: Replace a video conference
    question: How do I reschedule an existing video conference?
  - id: deleteV4AccountsByVoipIdExtensionsByExtensionIdVideoConferencesById
    intent: Cancel a video conference
    question: How do I cancel a scheduled video conference?
  phrasing_ops: 5
  slug: phone-com-video-conferences-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: The Phone.com Video API allows an integrator to automate provisioning a complete cloud-based video conferencing system for a Phone.com account.
  name: Phone Com Video Config API
  phrasing_intents:
  - id: getV4AccountsByVoipIdVideo
    intent: List video config settings
    question: What video configuration is set up for my account?
  - id: postV4AccountsByVoipIdVideo
    intent: Create video config
    question: How do I set up video calling for my account?
  - id: patchV4AccountsByVoipIdVideo
    intent: Update video config
    question: Can I change the business name on an existing video config?
  phrasing_ops: 3
  slug: phone-com-video-config-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: Token for integration with Video Conference service
  name: Phone Com Video Token API
  phrasing_intents:
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdVideoToken
    intent: Get a video conference token for an extension
    question: How do I get a video token for an extension so my app can join a video conference?
  phrasing_ops: 1
  slug: phone-com-video-token-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: Video-users are associated with Phone.com extensions. A video user is a collection of a domain name for the bridge id, a business name, and a plan which affects the bridge capabilities in terms of max
  name: Phone Com Video Users API
  phrasing_intents:
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdVideoUser
    intent: List video user details for an extension
    question: How do I see the video user details for a specific extension?
  - id: postV4AccountsByVoipIdExtensionsByExtensionIdVideoUser
    intent: Create a video user for an extension
    question: How do I set up a video account for one of my extension users?
  - id: getV4AccountsByVoipIdVideoUsers
    intent: List all video users in an account
    question: Which video users exist across my account?
  - id: postV4AccountsByVoipIdVideoUsers
    intent: Create a video user in an account
    question: How do I create a video user at the account level?
  - id: getV4AccountsByVoipIdVideoUsersById
    intent: Get a video user
    question: Is a particular video account set up yet and what are its details?
  - id: deleteV4AccountsByVoipIdVideoUsersById
    intent: Delete a video user
    question: How do I remove a video user from an account?
  phrasing_ops: 6
  slug: phone-com-video-users-api
- baseURL: https://api.phone.com/v4
  baseurl_source: declared
  description: 'Phone.com’s standard phone service allows callers to leave a voicemail if the incoming call was not answered. The /voicemail services show a history of voicemail and allow users to download voicemail '
  name: Phone Com Voicemail API
  phrasing_intents:
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdVoicemail
    intent: List an extension's voicemail messages
    question: How do I list voicemail messages for one extension?
  - id: deleteV4AccountsByVoipIdExtensionsByExtensionIdVoicemail
    intent: Delete several voicemail messages for an extension
    question: How do I bulk delete voicemail messages for one extension?
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdVoicemailById
    intent: Get one voicemail message for an extension
    question: How do I see the details of a single voicemail for an extension?
  - id: patchV4AccountsByVoipIdExtensionsByExtensionIdVoicemailById
    intent: Mark an extension voicemail as read or unread
    question: How do I mark a voicemail for an extension as read?
  - id: deleteV4AccountsByVoipIdExtensionsByExtensionIdVoicemailById
    intent: Delete one voicemail message for an extension
    question: How do I delete a single voicemail for an extension?
  - id: getV4AccountsByVoipIdExtensionsByExtensionIdVoicemailByIdDownload
    intent: Download an extension voicemail recording
    question: How do I download the audio of a voicemail for an extension?
  - id: getV4AccountsByVoipIdVoicemail
    intent: List an account's voicemail messages
    question: How do I list all voicemail messages across an account?
  - id: deleteV4AccountsByVoipIdVoicemail
    intent: Delete a voicemail in bulk
    question: How do I mass-delete voicemail for a user in one request?
  phrasing_ops: 12
  slug: phone-com-voicemail-api
artifact_total: 132
asyncapis:
- description: ''
  name: Phone Com Events Webhooks
  slug: phone-com-events-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/phone-com/plans/phone-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/phone-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/phone-com/capabilities/phone-com-capability-edges.yml
  title: Phone Com Business Capability Map
  type: CapabilityMap
  url: capabilities/phone-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/phone-com/agentic-access/phone-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/phone-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/phone-com/rules/phone-com-rules.yml
  title: ''
  type: Spectral
  url: rules/phone-com-rules.yml
- group: design
  href: https://artifacts.apis.io/phone-com/json-ld/phone-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/phone-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/phone-com/vocabulary/phone-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/phone-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/phone-com/errors/phone-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/phone-com-problem-types.yml
- group: other
  href: https://artifacts.apis.io/phone-com/hosts/phone-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/phone-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/phone-com/integrations/phone-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/phone-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/phone-com/vendors/phone-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/phone-com-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.phone.com/leadership/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.phone.com/feed/
- group: company
  title: ''
  type: Website
  url: https://phone.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.phone.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.phone.com/
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.phone.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.phone.com/aboutdevenv/aboutdevenvhome.html
- group: operate
  title: ''
  type: Support
  url: https://support.phone.com/
- group: company
  title: ''
  type: Blog
  url: https://www.phone.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/phonedotcom
- group: commercial
  title: ''
  type: Pricing
  url: https://www.phone.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.phone.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://my.phone.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.phone.com/general-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.phone.com/privacy-statement/
- group: build
  href: https://artifacts.apis.io/phone-com/packages/phone-com-packages.yml
  title: ''
  type: Packages
  url: packages/phone-com-packages.yml
- group: build
  href: https://artifacts.apis.io/phone-com/packages/phone-com-packages.yml
  title: ''
  type: SDKs
  url: packages/phone-com-packages.yml
- group: agent
  href: https://artifacts.apis.io/phone-com/llms/phone-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/phone-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/phone-com/authentication/phone-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/phone-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/phone-com/scopes/phone-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/phone-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/phone-com/conventions/phone-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/phone-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/phone-com/lifecycle/phone-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/phone-com-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/phone-com/lifecycle/phone-com-lifecycle.yml
  title: ''
  type: StatusPage
  url: lifecycle/phone-com-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/phone-com/security/phone-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phone-com-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/phone-com/security/phone-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/phone-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/phone-com/security/phone-com-trust-center.yml
  title: ''
  type: Compliance
  url: security/phone-com-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/phone-com/well-known/phone-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/phone-com-well-known.yml
- group: design
  href: https://artifacts.apis.io/phone-com/conformance/phone-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/phone-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/phone-com/mcp/phone-com-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/phone-com-mcp.yml
- group: design
  href: https://artifacts.apis.io/phone-com/asyncapi/phone-com-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/phone-com-events-webhooks.yml
- group: design
  href: https://artifacts.apis.io/phone-com/data-model/phone-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/phone-com-data-model.yml
- group: agent
  href: https://artifacts.apis.io/phone-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/phone-com/terms/phone-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/phone-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/phone-com/privacy/phone-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/phone-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/phone-com/eligibility/phone-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/phone-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/phone-com/ai-preferences/phone-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/phone-com-ai-preferences.yml
created: '2026-07-17'
description: Phone.com is a cloud business phone and unified communications provider for small and mid-sized businesses, offering VoIP calling, SMS/MMS, video conferencing, fax, and virtual phone numbers. Its developer platform is the JSON REST v4 API (codenamed "Phoenix") at api.phone.com, which gives programmatic control over accounts, extensions, devices, phone numbers, call routing (routes, menus, queues, schedules), media, messaging, and an event callback/listener webhook system. Authentication is OAuth 2.0. First-party SDKs are published for Go, Python, PHP, Android, and JavaScript. Surfaced as a portfolio company of Lightspeed Venture Partners and enriched into the API Evangelist network.
finops:
- has_sources: true
  method: derived
  name: Phone Com Finops
  primary_unit: user
  service_category: ''
  slug: phone-com-finops
  template: false
image: https://github.com/phonedotcom.png
json_schemas:
- name: AccountCancellation
  property_count: 2
  slug: phone-com-account-cancellation
- name: Account
  property_count: 10
  slug: phone-com-account
- name: Call
  property_count: 8
  slug: phone-com-call
- name: ContactGroups
  property_count: 1
  slug: phone-com-contact-groups
- name: Contact
  property_count: 7
  slug: phone-com-contact
- name: CreatedAccessToken
  property_count: 9
  slug: phone-com-created-access-token
- name: DeviceE911
  property_count: 1
  slug: phone-com-device-e911
- name: Device
  property_count: 4
  slug: phone-com-device
- name: EventsCallback
  property_count: 6
  slug: phone-com-events-callback
- name: EventsListenerFilter
  property_count: 3
  slug: phone-com-events-listener-filter
- name: EventsListener
  property_count: 3
  slug: phone-com-events-listener
- name: EventsListenerSubscription
  property_count: 1
  slug: phone-com-events-listener-subscription
- name: EventsOverview
  property_count: 6
  slug: phone-com-events-overview
- name: EventsProfile
  property_count: 2
  slug: phone-com-events-profile
- name: ExtensionContact
  property_count: 11
  slug: phone-com-extension-contact
- name: Extension
  property_count: 17
  slug: phone-com-extension
- name: Fax
  property_count: 7
  slug: phone-com-fax
- name: HelpRequest
  property_count: 3
  slug: phone-com-help-request
- name: List-Response
  property_count: 6
  slug: phone-com-list-response
- name: Listener
  property_count: 3
  slug: phone-com-listener
- name: LiveAnswer
  property_count: 14
  slug: phone-com-live-answer
- name: LiveAnswerVendorToken
  property_count: 0
  slug: phone-com-live-answer-vendor-token
- name: Menu
  property_count: 7
  slug: phone-com-menu
- name: Message
  property_count: 5
  slug: phone-com-message
- name: MessageTenDlcBrand
  property_count: 3
  slug: phone-com-message-ten-dlc-brand
- name: MessageTenDlcCampaign
  property_count: 6
  slug: phone-com-message-ten-dlc-campaign
- name: Order
  property_count: 5
  slug: phone-com-order
- name: PasswordChangeObject
  property_count: 2
  slug: phone-com-password-change-object
- name: PaymentMethod
  property_count: 5
  slug: phone-com-payment-method
- name: Payment
  property_count: 2
  slug: phone-com-payment
- name: PhoneNumberReservation
  property_count: 3
  slug: phone-com-phone-number-reservation
- name: PhoneNumber
  property_count: 10
  slug: phone-com-phone-number
- name: QueueMember
  property_count: 3
  slug: phone-com-queue-member
- name: Queue
  property_count: 8
  slug: phone-com-queue
- name: Recording
  property_count: 11
  slug: phone-com-recording
- name: RedirectUri
  property_count: 1
  slug: phone-com-redirect-uri
- name: Route
  property_count: 3
  slug: phone-com-route
- name: Schedule
  property_count: 4
  slug: phone-com-schedule
- name: ScheduledRequest
  property_count: 8
  slug: phone-com-scheduled-request
- name: SMS
  property_count: 5
  slug: phone-com-sms
- name: SupportRequest
  property_count: 5
  slug: phone-com-support-request
- name: TaxCalculation
  property_count: 2
  slug: phone-com-tax-calculation
- name: Trunk
  property_count: 6
  slug: phone-com-trunk
- name: UserAvatar
  property_count: 1
  slug: phone-com-user-avatar
- name: UserInvitation
  property_count: 0
  slug: phone-com-user-invitation
- name: UserPasswordResetRequest
  property_count: 0
  slug: phone-com-user-password-reset-request
- name: User
  property_count: 6
  slug: phone-com-user
- name: VideoConference
  property_count: 10
  slug: phone-com-video-conference
- name: VideoConfig
  property_count: 3
  slug: phone-com-video-config
- name: VideoUser
  property_count: 5
  slug: phone-com-video-user
- name: VoipBlacklist
  property_count: 5
  slug: phone-com-voip-blacklist
jsonld:
- class_count: 49
  name: Phone Com Context
  property_count: 184
  slug: phone-com-context
layout: provider
modified: '2026-10-06'
name: Phone Com
nav: Providers
network: true
overview: 'Phone Com publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 68 APIs, including 10 DLC API, Access Tokens API, Account Contacts API, and 65 more. Tagged areas include Company, VoIP, Telephony, Business Phone, and SMS.


  The Phone Com catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Phone Com''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 39 more developer resources.'
plans:
- name: Phone Com Plans Pricing
  plan_count: 2
  slug: phone-com-plans-pricing
- name: Phone Com Price Estimates
  plan_count: 0
  slug: phone-com-price-estimates
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Phone Com API Rules
  rule_count: 16
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 3
  slug: phone-com-rules
scopes:
- name: Phone Com Scopes
  scope_count: 4
  slug: phone-com-scopes
  summary_line: 4 scopes · oauth2
score:
  band: strong
  composite: 61.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 20.4
      score: 27.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.84
  coverage:
    artifact_dirs: 40
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 35.6
    contract_quality: 73.6
    developer_ergonomics: 54.1
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 61.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 68
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/phone-com/phone-com-2026-08-17T081209.png
security:
- kind: authentication
  name: Phone Com Authentication
  slug: phone-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Phone Com Domain Security
  slug: phone-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Phone Com Trust Center
  slug: phone-com-trust-center
  summary_line: SOC 2 Type 2, HIPAA, PCI DSS
skill_count: 2
skills:
- name: Register a Phone.com event webhook (callback + listener)
  slug: phone-com-register-event-webhook
  url: https://artifacts.apis.io/phone-com/skills/phone-com-register-event-webhook.md
- name: Send an SMS from a Phone.com extension
  slug: phone-com-send-sms
  url: https://artifacts.apis.io/phone-com/skills/phone-com-send-sms.md
slug: phone-com
tags:
- Company
- VoIP
- Telephony
- Business Phone
- SMS
- Video Conferencing
- Communications
website: https://phone.com
---
