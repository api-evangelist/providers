---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 68.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 540
  human_in_the_loop: 16
  name: CM.com Agentic Access
  operation_count: 1078
  slug: cm-com-agentic-access
  summary_line: 1078 operations · 540 acting · 16 human-in-the-loop
api_count: 52
apis:
- baseURL: https://globalreseller.nl/webservices
  baseurl_source: contract
  description: The AddContact API from CM.com — 1 operation(s) for addcontact.
  name: CM.com Add Contact API
  phrasing_intents:
  - id: addcontact
    intent: Add a customer contact to a reservation
    question: How do I add a guest's name and email to a reservation?
  phrasing_ops: 1
  slug: cm-com-addcontact-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Analytics API from CM.com — 18 operation(s) for analytics.
  name: CM.com Analytics API
  phrasing_intents:
  - id: create_feedback_score_external
    intent: Log feedback on a conversation
    question: How do I record a customer's rating on a chat conversation?
  - id: get_metrics
    intent: Get conversation metrics for an account
    question: What are the conversation metrics for my Halo account?
  - id: AnalyticsController_getScanProgress_v1.0
    intent: Get scan progress for an organisation (v1)
    question: How far along are the scans for my venue in the v1 API?
  - id: AnalyticsController_getWidgets_v1.0
    intent: Get v1 analytics widgets for an organisation
    question: What does the v1 analytics dashboard show for my venue?
  - id: AnalyticsController_getScansByProduct_v1.0
    intent: Get v1 scans grouped by product
    question: How many scans did each product get in the v1 API?
  - id: AnalyticsController_getProductsByScanLogs_v1.0
    intent: Get v1 products from scan logs
    question: Which products were scanned in the v1 API?
  - id: AnalyticsController_getScansByEntrancePlan_v1.0
    intent: Get v1 scans grouped by entrance plan
    question: How many scans went through each entrance plan in the v1 API?
  - id: AnalyticsController_getClickerScans_v1.0
    intent: Get v1 clicker arrivals and departures
    question: How many ticketless arrivals and departures did each entrance plan see in the v1 API?
  phrasing_ops: 18
  slug: cm-com-analytics-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Saved filter presets for analytics views
  name: CM.com Analytics - Filter Presets API
  phrasing_intents:
  - id: FilterPresetsController_findAll_v1.0
    intent: List analytics filter presets (v1.0)
    question: Which saved filter presets exist for my analytics?
  - id: FilterPresetsController_create_v1.0
    intent: Save an analytics filter preset (v1.0)
    question: How do I save a reusable analytics filter for my team?
  - id: FilterPresetsController_update_v1.0
    intent: Update an analytics filter preset (v1.0)
    question: Can I change the filters in an existing analytics preset?
  - id: FilterPresetsController_remove_v1.0
    intent: Delete an analytics filter preset (v1.0)
    question: Can I delete a saved analytics filter preset?
  - id: FilterPresetsController_findAll_v2.0
    intent: List analytics filter presets (v2.0)
    question: Which analytics filter presets are available in the v2.0 API?
  - id: FilterPresetsController_create_v2.0
    intent: Save an analytics filter preset (v2.0)
    question: How do I save a reusable analytics filter preset with the v2.0 API?
  - id: FilterPresetsController_update_v2.0
    intent: Update an analytics filter preset (v2.0)
    question: Can I change the filters in an existing analytics preset with the v2.0 API?
  - id: FilterPresetsController_remove_v2.0
    intent: Delete an analytics filter preset (v2.0)
    question: Can I delete a saved analytics filter preset with the v2.0 API?
  phrasing_ops: 8
  slug: cm-com-analytics-filter-presets-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Analytics - Report Subscriptions API from CM.com — 4 operation(s) for analytics - report subscriptions.
  name: CM.com Analytics - Report Subscriptions API
  phrasing_intents:
  - id: AnalyticsReportSubscriptionsController_findAll_v1.0
    intent: List recurring analytics report subscriptions (v1.0)
    question: Which recurring analytics reports are set up for my organisation?
  - id: AnalyticsReportSubscriptionsController_create_v1.0
    intent: Create a recurring analytics report subscription (v1.0)
    question: How do I get analytics reports sent to my team on a schedule?
  - id: AnalyticsReportSubscriptionsController_update_v1.0
    intent: Update a recurring analytics report subscription (v1.0)
    question: How do I change the interval or recipients of an existing analytics report subscription?
  - id: AnalyticsReportSubscriptionsController_remove_v1.0
    intent: Delete a recurring analytics report subscription (v1.0)
    question: How do I stop recurring analytics reports to a team?
  - id: AnalyticsReportSubscriptionsController_findAll_v2.0
    intent: List recurring analytics report subscriptions
    question: Which recurring analytics reports are my organisation subscribed to?
  - id: AnalyticsReportSubscriptionsController_create_v2.0
    intent: Schedule recurring analytics reports
    question: How do I get certain analytics reports delivered to my emails on a schedule?
  - id: AnalyticsReportSubscriptionsController_update_v2.0
    intent: Change a recurring analytics report subscription
    question: Can I pause a scheduled report subscription without deleting it?
  - id: AnalyticsReportSubscriptionsController_remove_v2.0
    intent: Delete a recurring analytics report subscription
    question: How do I stop scheduled analytics reports for good?
  phrasing_ops: 8
  slug: cm-com-analytics-report-subscriptions-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The ApiSettings API from CM.com — 23 operation(s) for apisettings.
  name: CM.com API Settings API
  phrasing_intents:
  - id: ApiSettings_GetHttpProductTokensAsync
    intent: Get HTTP product tokens for a logical account
    question: Where do I find the HTTP product tokens for my logical account?
  - id: ApiSettings_GetApiKeysAsync
    intent: Get API keys for a logical account
    question: Which API keys are set up for my logical account?
  - id: ApiSettings_AccountHasMessagingCapabilityAsync
    intent: Check if an account has messaging capability
    question: Does my account have messaging capability enabled?
  - id: ApiSettings_GetTestMessageNumberWhitelistAsync
    intent: Get the test message number whitelist
    question: Which phone numbers are whitelisted for test messages?
  - id: ApiSettings_SendTestMessageAsync
    intent: Send a test message to a number
    question: How do I send a test message to a phone number?
  - id: ApiSettings_GetBusinessMessagingEntityEventsAsync
    intent: Get business messaging entity events
    question: What events have happened on my business messaging entity?
  - id: ApiSettings_GetIPRestrictionConfigurationAsync
    intent: Get IP restriction configuration
    question: Which IP addresses are allowed to send business messages?
  - id: ApiSettings_UpdateIPRestrictionConfigurationAsync
    intent: Update IP restriction configuration
    question: How do I change the allowed IP addresses for business messaging?
  phrasing_ops: 38
  slug: cm-com-apisettings-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The AppleBusinessChat API from CM.com — 3 operation(s) for applebusinesschat.
  name: CM.com Apple Business Chat API
  phrasing_intents:
  - id: AppleBusinessChat_GetAbcAccountAsync
    intent: Get an Apple Business Chat account
    question: What Apple Business Chat account details are stored for a channel request?
  - id: AppleBusinessChat_AddAbcAccountAsync
    intent: Add an Apple Business Chat account
    question: How do I add an Apple Business Chat account to a channel request?
  - id: AppleBusinessChat_GetAbcAccountFormInputAsync
    intent: Get ABC account form input for a channel request
    question: What information is a customer to supply on the Apple Business Chat account form?
  - id: AppleBusinessChat_AddAbcAccountFormInputAsync
    intent: Submit form input for an ABC account
    question: How do I submit the form input for an Apple Business Chat account?
  phrasing_ops: 4
  slug: cm-com-applebusinesschat-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Manage archive
  name: CM.com Archive API
  phrasing_intents:
  - id: list_archive
    intent: List archived dossiers
    question: Which dossiers are archived in Sign?
  - id: delete_archive
    intent: Delete an archived dossier
    question: How do I delete a dossier from the archive?
  - id: get_archive_file
    intent: Download a file from an archived dossier
    question: Can I download a file from an archived dossier?
  phrasing_ops: 3
  slug: cm-com-archive-api
- baseURL: https://api.ticketing.cm.com/partnerapi/v1.0
  baseurl_source: contract
  description: The Auth API from CM.com — 1 operation(s) for auth.
  name: CM.com Auth API
  phrasing_intents:
  - id: sign-in
    intent: Sign in to the partner portal
    question: How do I log in to the partner portal with my email and password?
  phrasing_ops: 1
  slug: cm-com-auth-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: User authentication and session management
  name: CM.com Authentication API
  phrasing_intents:
  - id: AuthController_login_v1.0
    intent: Log in to an entrance account (v1.0)
    question: How do I log in to an entrance account with a username and password using the v1.0 API?
  - id: AuthController_verifyUsername_v1.0
    intent: Check an entrance username exists (v1.0)
    question: Is a username already taken on the v1.0 entrance login?
  - id: AuthController_switchOrganisationOrEntrancePlan_v1.0
    intent: Switch organisations or plans (v1.0)
    question: How do I switch to a different organisation or entrance plan with v1.0?
  - id: AuthController_refreshTokens_v1.0
    intent: Refresh authentication tokens (v1.0)
    question: How do I get new access and refresh tokens on the v1.0 API?
  - id: AuthController_logout_v1.0
    intent: Log out of the current account (v1.0)
    question: How do I sign out of my current entrance account on v1.0?
  - id: AuthController_login_v2.0
    intent: Log in to an entrance account
    question: How do I log in to my entrance management account?
  - id: AuthController_verifyUsername_v2.0
    intent: Check an entrance username exists (v2.0)
    question: Is a username already taken on the v2.0 entrance login?
  - id: AuthController_switchOrganisationOrEntrancePlan_v2.0
    intent: Switch to another organisation or plan
    question: How do I switch my active organisation after logging in?
  phrasing_ops: 10
  slug: cm-com-authentication-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: OAuth2.0 Authorization Framework
  name: CM.com Authorization API
  phrasing_intents:
  - id: obtainAccessTokenViaClientCredentialsGrant
    intent: Get an OAuth 2.0 access token
    question: How do I get an access token for the payments gateway?
  phrasing_ops: 1
  slug: cm-com-authorization-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Bancontact is a popular payment method in Belgium, allowing customers to pay online using their Bancontact card.
  name: CM.com Bancontact API
  phrasing_intents:
  - id: createBancontactTransaction
    intent: Create a Bancontact order
    question: How do I create a Bancontact order that a customer can pay later?
  - id: startBancontactCardPayment
    intent: Start a Bancontact card payment
    question: How do I start a Bancontact payment with card details encrypted with CSE?
  - id: getBancontactTransaction
    intent: Get a Bancontact transaction
    question: What is the status of a Bancontact transaction?
  - id: createBancontactPaymentRefund
    intent: Refund a Bancontact payment
    question: How do I refund part of a Bancontact payment?
  - id: getBancontactRefunds
    intent: List refunds for one Bancontact payment
    question: Which refunds have been issued against a specific Bancontact payment?
  - id: getBancontactChargebacks
    intent: List chargebacks for one Bancontact payment
    question: Has a Bancontact payment been chargebacked?
  - id: createBancontactRefund
    intent: Refund a whole Bancontact transaction (deprecated)
    question: Can I still refund an entire Bancontact transaction at once?
  - id: getBancontactRefundsDeprecated
    intent: List all refunds on a Bancontact transaction (deprecated)
    question: Can I still list every refund on a Bancontact transaction with the older endpoint?
  phrasing_ops: 9
  slug: cm-com-bancontact-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Bank Transfer payment method allows customers to pay by transferring funds directly from their bank account.
  name: CM.com Bank Transfer API
  phrasing_intents:
  - id: createBankTransferTransaction
    intent: Create a bank transfer payment
    question: How do I send a bank transfer payment to a consumer?
  - id: getBankTransferTransaction
    intent: Check a bank transfer payment
    question: Has a bank transfer payment been completed?
  - id: createBankTransferRefund
    intent: Refund a bank transfer payment
    question: How do I refund a bank transfer payment?
  - id: getBankTransferRefunds
    intent: List refunds on a bank transfer
    question: Which refunds have been issued on a bank transfer?
  phrasing_ops: 4
  slug: cm-com-banktransfer-api
- baseURL: https://api.ticketing.cm.com/partnerapi/v1.0
  baseurl_source: contract
  description: The Barcodes API from CM.com — 1 operation(s) for barcodes.
  name: CM.com Barcodes API
  phrasing_intents:
  - id: get-account-barcodes
    intent: List barcodes issued to my account
    question: Which barcodes have been issued to my account?
  phrasing_ops: 1
  slug: cm-com-barcodes-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Belfius Pay Button is a Belgian online payment method that allows customers to pay securely using their Belfius bank account.
  name: CM.com Belfius Pay Button API
  phrasing_intents:
  - id: createBelfiusPayButtonTransaction
    intent: Create a Belfius Pay Button payment
    question: How do I start a Belfius Pay Button payment?
  - id: getBelfiusPayButtonTransaction
    intent: Check a Belfius Pay Button payment
    question: Has a Belfius Pay Button payment been paid?
  - id: createBelfiusPayButtonRefund
    intent: Refund a Belfius Pay Button payment
    question: How do I refund a customer's Belfius Pay Button payment?
  - id: getBelfiusPayButtonRefunds
    intent: List refunds on a Belfius Pay Button payment
    question: Which refunds have been issued on a Pay Button transaction?
  phrasing_ops: 4
  slug: cm-com-belfiuspaybutton-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Change the branding style that is being used in email communication
  name: CM.com Branding API
  phrasing_intents:
  - id: replace_branding
    intent: Set a client's signing branding
    question: How do I change the colors and logo on signing documents for a client?
  - id: get_branding
    intent: Get a client's signing branding
    question: What colors and logo are used for signing documents for a client?
  phrasing_ops: 2
  slug: cm-com-branding-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Updates sent to the `callbackUrl` provided when creating a transaction
  name: CM.com Callbacks API
  slug: cm-com-callbacks-api
- baseURL: http://api.cm.com
  baseurl_source: contract
  description: The Campaign API from CM.com — 3 operation(s) for campaign.
  name: CM.com Campaign API
  phrasing_intents:
  - id: Campaign_GetCampaignsAsync
    intent: List bulk email campaigns
    question: Which bulk email campaigns exist in my account?
  - id: Campaign_AddCampaignAsync
    intent: Create a bulk email campaign
    question: How do I create a new bulk email campaign?
  - id: Campaign_GetCampaignAsync
    intent: Get a bulk email campaign
    question: What are the details of one campaign?
  - id: Campaign_UpdateCampaignAsync
    intent: Update a bulk email campaign
    question: How do I change the subject or recipient list of an existing campaign?
  - id: Campaign_DeleteCampaignAsync
    intent: Delete a bulk email campaign
    question: How do I delete a bulk email campaign?
  - id: Campaign_CloneCampaignAsync
    intent: Clone a bulk email campaign
    question: Can I copy a Bulk Email campaign to the same account?
  phrasing_ops: 6
  slug: cm-com-campaign-api
- baseURL: http://api.cm.com
  baseurl_source: contract
  description: The CampaignTags API from CM.com — 3 operation(s) for campaigntags.
  name: CM.com Campaign Tags API
  phrasing_intents:
  - id: CampaignTags_GetCampaignTagsAsync
    intent: List campaign tags on an account
    question: Which campaign tags are set up on my account?
  - id: CampaignTags_AddCampaignTagAsync
    intent: Create a campaign tag
    question: How do I create a new campaign tag for my account?
  - id: CampaignTags_GetCampaignTagAsync
    intent: Get a campaign tag
    question: What is the name of a specific campaign tag?
  - id: CampaignTags_UpdateCampaignTagAsync
    intent: Rename or edit a campaign tag
    question: Can I rename an existing campaign tag?
  - id: CampaignTags_DeleteCampaignTagAsync
    intent: Delete a campaign tag
    question: How do I delete a campaign tag I no longer use?
  - id: CampaignTags_AddCampaignTagToCampaignAsync
    intent: Tag a campaign with a campaign tag
    question: How do I tag a campaign so I can filter it later?
  - id: CampaignTags_DeleteCampaignTagFromCampaignAsync
    intent: Untag a campaign
    question: How do I remove a campaign tag from a campaign?
  phrasing_ops: 7
  slug: cm-com-campaigntags-api
- baseURL: https://globalreseller.nl/webservices
  baseurl_source: contract
  description: The CancelCompleteReservation API from CM.com — 1 operation(s) for cancelcompletereservation.
  name: CM.com Cancel Complete Reservation API
  phrasing_intents:
  - id: cancelcompletereservation
    intent: Cancel a complete reservation
    question: How do I cancel a full reservation that was completed?
  phrasing_ops: 1
  slug: cm-com-cancelcompletereservation-api
- baseURL: https://globalreseller.nl/webservices
  baseurl_source: contract
  description: The CancelReservation API from CM.com — 1 operation(s) for cancelreservation.
  name: CM.com Cancel Reservation API
  phrasing_intents:
  - id: cancelreservation
    intent: Cancel a reservation
    question: How do I cancel a museum or attraction reservation?
  phrasing_ops: 1
  slug: cm-com-cancelreservation-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Creditcard payments allow customers to pay online using their credit or debit cards.
  name: CM.com Cards API
  phrasing_intents:
  - id: createCardTransaction
    intent: Pay by credit card (v1)
    question: How do I take a card payment through the v1 credit card API?
  - id: getCardTransaction
    intent: Check a v1 credit card payment
    question: Has a v1 credit card payment gone through?
  - id: refundCardPayment
    intent: Refund a v1 credit card payment
    question: How do I refund a customer's v1 credit card payment?
  - id: getCardRefunds
    intent: List refunds on a v1 card payment
    question: Which refunds have been issued against a v1 credit card transaction?
  - id: getCardChargebacks
    intent: List chargebacks on a v1 card payment
    question: Has a v1 credit card transaction been chargebacked?
  - id: createCreditCardTransactionV2
    intent: Pay by credit card (v2)
    question: How do I take a card payment with the v2 API?
  - id: initializeCreditCardTransactionV2
    intent: Prepare a v2 card payment for 3D Secure
    question: How do I start 3D Secure authentication for a card payment?
  - id: getCreditCardTransactionV2
    intent: Check a v2 credit card payment
    question: Has a v2 credit card payment gone through?
  phrasing_ops: 10
  slug: cm-com-cards-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The ChannelConfiguration API from CM.com — 9 operation(s) for channelconfiguration.
  name: CM.com Channel Configuration API
  phrasing_intents:
  - id: ChannelConfiguration_GetChannelConfigurationsAsync
    intent: List all configurations for a channel
    question: What configurations are set up for a channel?
  - id: ChannelConfiguration_GetChannelConfigurationAsync
    intent: Get one configuration on a channel
    question: How do I read a single configuration on a channel?
  - id: ChannelConfiguration_DisableChannelConfigurationAsync
    intent: Enable or disable a channel configuration
    question: How do I turn a channel configuration on or off?
  - id: ChannelConfiguration_AddEmailConfigurationElementAsync
    intent: Add an email address to a channel
    question: How do I add an email address to a channel?
  - id: ChannelConfiguration_UpdateEmailConfigurationElementAsync
    intent: Update an email address on a channel
    question: How do I change the from-address configured on a channel?
  - id: ChannelConfiguration_DeleteEmailConfigurationElementAsync
    intent: Remove an email address from a channel
    question: How do I remove an email address from a channel?
  - id: ChannelConfiguration_AddWebHookConfigurationElementAsync
    intent: Add a webhook endpoint to a channel
    question: How do I add a webhook endpoint to a channel?
  - id: ChannelConfiguration_UpdateWebHookConfigurationElementAsync
    intent: Update a webhook endpoint on a channel
    question: How do I change the endpoint a channel sends webhooks to?
  phrasing_ops: 13
  slug: cm-com-channelconfiguration-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Channels API from CM.com — 23 operation(s) for channels.
  name: CM.com Channels API
  phrasing_intents:
  - id: ListChannels
    intent: List an event's sales channels
    question: Which sales channels are open for my event?
  - id: Channels_ProcessLoginForBusinessAttemptAsync
    intent: Start a Meta Login for Business attempt
    question: How do I begin connecting a Meta channel to my account?
  - id: Channels_ProcessLoginForBusinessAttemptDialogResultAsync
    intent: Complete a Meta Login for Business attempt
    question: How do I finish a Meta Login for Business connection after the dialog?
  - id: Channels_VerifyReadCapabilitiesAsync
    intent: Check read access to connected channels
    question: Do I have read access to the channels connected to my account?
  - id: Channels_GetMonthlyOttMetricsAsync
    intent: Get monthly OTT metrics
    question: What were my monthly OTT metrics for a given month?
  - id: Channels_GetChannelOverviewAsync
    intent: Get an overview of connected channels
    question: What does a channel request overview look like for my account?
  - id: Channels_GetConversationalProfilesAsync
    intent: List conversational profiles
    question: Which conversational profiles exist for my account?
  - id: Channels_GetChannelsAsync
    intent: List connected channels
    question: Which channels are connected to my account?
  phrasing_ops: 25
  slug: cm-com-channels-api
- baseURL: https://globalreseller.nl/webservices
  baseurl_source: contract
  description: The CheckContact API from CM.com — 1 operation(s) for checkcontact.
  name: CM.com Check Contact API
  phrasing_intents:
  - id: checkcontact
    intent: Check whether a contact was added successfully
    question: Did the addContact call for this reservation succeed?
  phrasing_ops: 1
  slug: cm-com-checkcontact-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Checkout endpoints for using the CM hosted checkout.
  name: CM.com Checkout API
  phrasing_intents:
  - id: createCheckout
    intent: Start a new checkout
    question: How do I start a new checkout for a customer?
  - id: getCheckout
    intent: Get a checkout transaction
    question: Has the customer's checkout paid yet?
  - id: createCheckoutRefund
    intent: Refund a checkout transaction
    question: Can I refund a customer's card payment?
  - id: getCheckoutRefund
    intent: List refunds for a checkout
    question: Which refunds have been issued against a checkout?
  - id: getCheckoutChargebacks
    intent: List chargebacks for a checkout
    question: Has a chargeback been filed against a checkout?
  phrasing_ops: 5
  slug: cm-com-checkout-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Manage clients. A client consists of a key and secret and provides access to the API. Please note that access must be explicitly granted in order to use the client management calls.
  name: CM.com Client API
  phrasing_intents:
  - id: create_client
    intent: Create an API client
    question: How do I create a new API client for my account?
  - id: list_clients
    intent: List API clients
    question: Which API clients have been created in Sign?
  - id: get_client
    intent: Get an API client
    question: What are the details of one API client?
  - id: replace_client
    intent: Update an API client
    question: How do I rename or disable an existing API client?
  phrasing_ops: 4
  slug: cm-com-client-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Company Profile API from CM.com — 6 operation(s) for company profile.
  name: CM.com Company Profile API
  phrasing_intents:
  - id: getVoiceCompanyprofilesapiV1ByAccountGuidCompanyprofiles
    intent: List company profiles for an account
    question: Which company profiles exist under my Voice account?
  - id: postVoiceCompanyprofilesapiV1ByAccountGuidCompanyprofiles
    intent: Create a company profile
    question: How do I create a company profile so I can request phone numbers?
  - id: getVoiceCompanyprofilesapiV1ByAccountGuidCompanyprofilesByCompanyProfileGuid
    intent: Get a company profile
    question: What company details are stored on a company profile?
  - id: putVoiceCompanyprofilesapiV1ByAccountGuidCompanyprofilesByCompanyProfileGuid
    intent: Update a company profile
    question: Can I change the company name or address on an existing profile?
  - id: deleteVoiceCompanyprofilesapiV1ByAccountGuidCompanyprofilesByCompanyProfileGuid
    intent: Delete a company profile
    question: How do I delete a company profile I no longer need?
  - id: getVoiceCompanyprofilesapiV1CompanyprofilesStatuses
    intent: List company profile statuses
    question: What statuses can a company profile have?
  - id: postVoiceCompanyprofilesapiV1RequiredfieldsValidateByCountryCode
    intent: Validate required fields for a country
    question: What extra fields does a company profile need for a given country?
  - id: postVoiceCompanyprofilesapiV1AddressValidateByCountryCode
    intent: Validate a street number and postal code
    question: Is this street number and postal code combination valid for a country?
  phrasing_ops: 9
  slug: cm-com-company-profile-api
- baseURL: https://globalreseller.nl/webservices
  baseurl_source: contract
  description: The CompleteReservation API from CM.com — 1 operation(s) for completereservation.
  name: CM.com Complete Reservation API
  phrasing_intents:
  - id: completereservation
    intent: Complete a ticket reservation
    question: How do I confirm a customer's ticket purchase and complete a reservation?
  phrasing_ops: 1
  slug: cm-com-completereservation-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Configure how transactions behave, such as which image quality checks are enforced for document scans.
  name: CM.com Configuration API
  phrasing_intents:
  - id: get_config
    intent: Get the ID scan configuration
    question: What document scan settings are currently configured?
  - id: update_config
    intent: Update the ID scan configuration
    question: How do I change the document scan settings?
  phrasing_ops: 2
  slug: cm-com-configuration-api
- baseURL: https://core-node-h3cjyx4jzq-ez.a.run.app
  baseurl_source: contract
  description: Connect the customer to the adapter they configured in the Connect product
  name: CM.com Connect API
  phrasing_intents:
  - id: custom
    intent: Call any endpoint on a Connect adapter
    question: How do I call a custom endpoint on a Connect adapter?
  phrasing_ops: 1
  slug: cm-com-connect-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Constraint management and configuration
  name: CM.com Constraints API
  phrasing_intents:
  - id: ConstraintsController_create_v1.0
    intent: Create an entrance constraint (v1.0)
    question: How do I add a new constraint to an organisation in v1.0?
  - id: ConstraintsController_findAllByOrganisation_v1.0
    intent: List an organisation's entrance constraints (v1.0)
    question: What constraints are configured for an organisation in the v1.0 API?
  - id: ConstraintsController_findOne_v1.0
    intent: Get one entrance constraint (v1.0)
    question: Can I fetch a single constraint by its ID in v1.0?
  - id: ConstraintsController_patch_v1.0
    intent: Update an entrance constraint (v1.0)
    question: Can I rename an existing constraint in v1.0?
  - id: ConstraintsController_remove_v1.0
    intent: Delete an entrance constraint (v1.0)
    question: How do I remove a constraint from an organisation in v1.0?
  - id: ConstraintsController_create_v2.0
    intent: Create a constraint on an organisation
    question: How do I set a constraint on an organisation?
  - id: ConstraintsController_findAllByOrganisation_v2.0
    intent: List an organisation's entrance constraints (v2.0)
    question: What constraints are set up for an organisation in the v2.0 API?
  - id: ConstraintsController_findOne_v2.0
    intent: Get one entrance constraint (v2.0)
    question: Can I fetch a single constraint by its ID in v2.0?
  phrasing_ops: 10
  slug: cm-com-constraints-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Conversations API from CM.com — 7 operation(s) for conversations.
  name: CM.com Conversations API
  phrasing_intents:
  - id: get_conversations
    intent: List conversations for a profile
    question: How do I list conversations for one profile in Halo Analytics?
  - id: get_conversation
    intent: Get a conversation with analytics
    question: How do I retrieve a conversation with its calculated analytics?
  - id: get_conversation_recording
    intent: Download a conversation's recording
    question: How do I download the voice recording of a conversation?
  - id: getCoreV1AccountsByAccountIdProfilesByProfileIdConversationsByConversationId
    intent: Get a conversation in the core API
    question: How do I fetch a conversation through the core conversations API?
  - id: handover_conversation
    intent: Hand a conversation to another agent
    question: How do I hand a conversation over to a different agent?
  - id: getCdrapiV1ByVoiceAccountGuidConversations
    intent: List CDR conversations
    question: How do I list call detail record conversations for a voice account?
  - id: getVoiceInsightsapiV1ByAccountGuidConversations
    intent: List voice insights conversations
    question: How do I list conversations from the voice insights API?
  phrasing_ops: 7
  slug: cm-com-conversations-api
- baseURL: https://globalreseller.nl/webservices
  baseurl_source: contract
  description: The CreateCompleteReservation API from CM.com — 1 operation(s) for createcompletereservation.
  name: CM.com Create Complete Reservation API
  phrasing_intents:
  - id: createcompletereservation
    intent: Create and complete a ticket reservation in one call
    question: How do I book and complete a ticket reservation for a customer in one request?
  phrasing_ops: 1
  slug: cm-com-createcompletereservation-api
- baseURL: https://globalreseller.nl/webservices
  baseurl_source: contract
  description: The CreateReservation API from CM.com — 1 operation(s) for createreservation.
  name: CM.com Create Reservation API
  phrasing_intents:
  - id: createreservation
    intent: Start a ticket reservation
    question: How do I reserve tickets for a museum visit?
  phrasing_ops: 1
  slug: cm-com-createreservation-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Customer products API from CM.com — 5 operation(s) for customer products.
  name: CM.com Customer products API
  phrasing_intents:
  - id: ListOrganisationCustomerProducts
    intent: List all customer products across events
    question: Which tickets and products have been issued across all my events?
  - id: ListEventCustomerProducts
    intent: List customer products for one event
    question: What tickets were issued for a single event?
  - id: ListOrderCustomerProducts
    intent: List products in one order
    question: Which tickets came with a particular order?
  - id: ViewCustomerProduct
    intent: Get one customer product
    question: What are the details of a single ticket?
  - id: CancelCustomerProduct
    intent: Cancel a customer product
    question: How do I void a ticket so it can no longer be scanned?
  phrasing_ops: 5
  slug: cm-com-customer-products-api
- baseURL: https://api.ticketing.cm.com/partnerapi/v1.0
  baseurl_source: contract
  description: The Customerdata API from CM.com — 1 operation(s) for customerdata.
  name: CM.com Customerdata API
  phrasing_intents:
  - id: get-customer-data
    intent: Get a customer's data
    question: What details are stored for a customer?
  phrasing_ops: 1
  slug: cm-com-customerdata-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Directory API from CM.com — 1 operation(s) for directory.
  name: CM.com Directory API
  phrasing_intents:
  - id: list_banks
    intent: List banks in the iDIN directory
    question: Which banks can my site accept iDIN logins from?
  phrasing_ops: 1
  slug: cm-com-directory-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Discounts API from CM.com — 2 operation(s) for discounts.
  name: CM.com Discounts API
  phrasing_intents:
  - id: CreateDiscount
    intent: Create a discount campaign for an event
    question: How do I give customers a discount code for the whole order at an event?
  - id: UpdateDiscount
    intent: Change a discount campaign's dates or usage limit
    question: Can I extend the end date of an existing discount campaign?
  phrasing_ops: 2
  slug: cm-com-discounts-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Distribution Groups API from CM.com — 2 operation(s) for distribution groups.
  name: CM.com Distribution Groups API
  phrasing_intents:
  - id: getVoiceDistributiongroupsapiV1ByAccountGuidDistributiongroups
    intent: List distribution groups
    question: Which distribution groups exist in my account?
  - id: postVoiceDistributiongroupsapiV1ByAccountGuidDistributiongroups
    intent: Create a distribution group
    question: How do I create a distribution group for my account?
  - id: getVoiceDistributiongroupsapiV1ByAccountGuidDistributiongroupsByDistributionGroupGuid
    intent: Get a distribution group
    question: What endpoints are linked to a distribution group?
  - id: putVoiceDistributiongroupsapiV1ByAccountGuidDistributiongroupsByDistributionGroupGuid
    intent: Update a distribution group
    question: How do I change the endpoints on an existing distribution group?
  - id: deleteVoiceDistributiongroupsapiV1ByAccountGuidDistributiongroupsByDistributionGroupGuid
    intent: Delete a distribution group
    question: How do I delete a distribution group?
  phrasing_ops: 5
  slug: cm-com-distribution-groups-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The DnsVerify API from CM.com — 2 operation(s) for dnsverify.
  name: CM.com Dns Verify API
  phrasing_intents:
  - id: op_3
    intent: Verify DNS records for a domain
    question: How do I confirm the DNS records for a domain are correct?
  - id: op_19
    intent: Verify a DNS capability
    question: How do I verify a specific DNS capability like DKIM or SPF?
  phrasing_ops: 2
  slug: cm-com-dnsverify-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Upload documents
  name: CM.com Document API
  phrasing_intents:
  - id: upload_document
    intent: Upload a PDF to a dossier
    question: How do I add a PDF to a dossier so it can be signed?
  phrasing_ops: 1
  slug: cm-com-document-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Documents API from CM.com — 2 operation(s) for documents.
  name: CM.com Documents API
  phrasing_intents:
  - id: postVoiceDocumentsapiV1ByAccountGuidDocuments
    intent: Upload documents to a Voice account
    question: How do I upload documents so I can use them in the Voice platform?
  - id: getVoiceDocumentsapiV1ByAccountGuidDocumentsByDocumentGuidMetadata
    intent: Get uploaded document metadata
    question: How do I look up the metadata of a document I uploaded?
  phrasing_ops: 2
  slug: cm-com-documents-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Domains API from CM.com — 5 operation(s) for domains.
  name: CM.com Domains API
  phrasing_intents:
  - id: op_8
    intent: Add a sending domain
    question: How do I add a domain so I can send email from it?
  - id: op_9
    intent: List domains on an account
    question: Which domains are configured on my account?
  - id: op_10
    intent: Get a domain's configuration
    question: What are the sending and receiving settings of one domain?
  - id: op_11
    intent: Remove a sending domain
    question: How do I stop sending email from a domain?
  - id: op_20
    intent: Enable or disable sending on a domain
    question: How do I turn sending on or off for a domain?
  - id: op_21
    intent: Enable or disable receiving on a domain
    question: How do I allow a domain to receive mail?
  phrasing_ops: 6
  slug: cm-com-domains-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Manage dossier
  name: CM.com Dossier API
  phrasing_intents:
  - id: create_dossier
    intent: Create a dossier to sign
    question: How do I start a new signing dossier with CM.com Sign?
  - id: get_dossier
    intent: Get a dossier's status and details
    question: Has a particular signing dossier been completed?
  - id: replace_dossier
    intent: Update a dossier's details
    question: Can I change the files or invitees on an existing dossier?
  - id: delete_dossier
    intent: Delete a dossier
    question: How do I delete a signed dossier?
  - id: download_dossier
    intent: Download a signed dossier's files
    question: Where do I get the signed PDFs and audit report of a completed dossier?
  - id: get_field_value
    intent: Get one field's value in a dossier
    question: What did a signer enter into a specific field of a dossier?
  - id: list_field_values
    intent: List all field values in a dossier
    question: What did all signers enter into a dossier's text and checkbox fields?
  phrasing_ops: 7
  slug: cm-com-dossier-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Dtmf API from CM.com — 1 operation(s) for dtmf.
  name: CM.com Dtmf API
  phrasing_intents:
  - id: postVoiceapiV2Dtmf
    intent: Call a number and collect DTMF input
    question: How do I call a customer and ask them to press digits on their phone?
  phrasing_ops: 1
  slug: cm-com-dtmf-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The EmailAddressValidations API from CM.com — 1 operation(s) for emailaddressvalidations.
  name: CM.com Email Address Validations API
  phrasing_intents:
  - id: EmailAddressValidations_ValidateEmailAddressAsync
    intent: Validate an email address
    question: How do I check whether an email address is valid?
  phrasing_ops: 1
  slug: cm-com-emailaddressvalidations-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The EmailAlerts API from CM.com — 4 operation(s) for emailalerts.
  name: CM.com Email Alerts API
  phrasing_intents:
  - id: op_4
    intent: List usage alerts
    question: Which usage alerts are set up for my account?
  - id: op_5
    intent: Create a usage alert
    question: How do I get an email when my account hits a usage threshold?
  - id: op_6
    intent: Update a usage alert
    question: Can I change the threshold or recipient of an existing usage alert?
  - id: op_7
    intent: Delete a usage alert
    question: How do I stop getting an email alert I no longer care about?
  phrasing_ops: 4
  slug: cm-com-emailalerts-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Endpoints API from CM.com — 2 operation(s) for endpoints.
  name: CM.com Endpoints API
  phrasing_intents:
  - id: getVoiceDistributiongroupsapiV1ByAccountGuidDistributiongroupsByDistributionGroupGuidEndpoints
    intent: List endpoints in a distribution group
    question: Which endpoints are linked to a distribution group?
  - id: postVoiceDistributiongroupsapiV1ByAccountGuidDistributiongroupsByDistributionGroupGuidEndpoints
    intent: Add endpoints to a distribution group
    question: How do I add endpoints to a distribution group?
  - id: getVoiceDistributiongroupsapiV1ByAccountGuidDistributiongroupsByDistributionGroupGuidEndpointsByEndpointGuid
    intent: Get one endpoint in a distribution group
    question: What IP and port does a specific endpoint in a distribution group have?
  - id: putVoiceDistributiongroupsapiV1ByAccountGuidDistributiongroupsByDistributionGroupGuidEndpointsByEndpointGuid
    intent: Update an endpoint in a distribution group
    question: How do I change an endpoint's IP address in a distribution group?
  - id: deleteVoiceDistributiongroupsapiV1ByAccountGuidDistributiongroupsByDistributionGroupGuidEndpointsByEndpointGuid
    intent: Delete an endpoint from a distribution group
    question: How do I remove an endpoint from a distribution group?
  phrasing_ops: 5
  slug: cm-com-endpoints-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Entrance plan configuration and assignment
  name: CM.com Entrance Plans API
  phrasing_intents:
  - id: EntrancePlansController_create_v1.0
    intent: Create an entrance plan (v1.0)
    question: How do I create an entrance plan for a venue in v1.0?
  - id: EntrancePlansController_findAll_v1.0
    intent: List entrance plans (v1.0)
    question: How do I list all entrance plans for an organisation in v1.0?
  - id: EntrancePlansController_duplicate_v1.0
    intent: Duplicate entrance plans (v1.0)
    question: How do I duplicate several entrance plans at once in v1.0?
  - id: EntrancePlansController_findAllByPlan_v1.0
    intent: List child plans of a parent (v1.0)
    question: How do I list the sub-plans under a parent entrance plan in v1.0?
  - id: EntrancePlansController_findOne_v1.0
    intent: Get an entrance plan (v1.0)
    question: How do I fetch one v1.0 entrance plan by ID?
  - id: EntrancePlansController_patch_v1.0
    intent: Update an entrance plan (v1.0)
    question: How do I deactivate a v1.0 entrance plan?
  - id: EntrancePlansController_remove_v1.0
    intent: Delete an entrance plan (v1.0)
    question: How do I delete an entrance plan in v1.0?
  - id: EntrancePlansController_findUsersByEntrancePlan_v1.0
    intent: List users on an entrance plan (v1.0)
    question: How do I list the users assigned to an entrance plan in v1.0?
  phrasing_ops: 18
  slug: cm-com-entrance-plans-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Event management and configuration
  name: CM.com Events API
  phrasing_intents:
  - id: EventsController_create_v1.0
    intent: Create an event in the older v1.0 entrance API
    question: How do I create an event through the v1.0 entrance API?
  - id: EventsController_findAllByOrganisation_v1.0
    intent: List events in the older v1.0 entrance API
    question: How do I list events for an organisation using the v1.0 entrance API?
  - id: EventsController_findEventProducts_v1.0
    intent: List products for an event in the older v1.0 entrance API
    question: How do I see the ticket products sold for an event in the v1.0 entrance API?
  - id: EventsController_findEventEntrancePlans_v1.0
    intent: List an event's entrance plans
    question: What entrance plans are set up for an event?
  - id: EventsController_findOne_v1.0
    intent: Get an event in the older v1.0 entrance API
    question: How do I look up one event by ID in the v1.0 entrance API?
  - id: EventsController_patch_v1.0
    intent: Update an event in the older v1.0 entrance API
    question: How do I change an event's start time in the v1.0 entrance API?
  - id: EventsController_remove_v1.0
    intent: Delete an event in the older v1.0 entrance API
    question: How do I delete an event through the v1.0 entrance API?
  - id: EventsController_addDefaultPlanToEvent_v1.0
    intent: Add the default entrance plan to an event
    question: How do I set the default entrance plan for an event?
  phrasing_ops: 53
  slug: cm-com-events-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Data export jobs and downloads
  name: CM.com Exports API
  phrasing_intents:
  - id: ExportsController_startTicketExport_v1.0
    intent: Start a v1.0 ticket export
    question: How do I export scanned tickets for a date range in the older v1.0 entrance API?
  - id: ExportsController_startScanLogExport_v1.0
    intent: Start a v1.0 scan log export
    question: How do I export scan logs for a date range in the older v1.0 entrance API?
  - id: ExportsController_downloadExport_v1.0
    intent: Download a v1.0 export file
    question: How do I download a v1.0 ticket export file once it's ready?
  - id: ExportsController_getExportProgress_v1.0
    intent: Check a v1.0 export job
    question: Is my v1.0 ticket export finished yet?
  - id: ExportsController_startTicketExport_v2.0
    intent: Start a v2.0 ticket export
    question: How do I export scanned tickets for a date range in the v2.0 entrance API?
  - id: ExportsController_startScanLogExport_v2.0
    intent: Export scanned tickets for an event
    question: How do I export all scan logs for a venue's event tickets over a date range?
  - id: ExportsController_downloadExport_v2.0
    intent: Download an export file
    question: How do I download a scan log export once it has finished?
  - id: ExportsController_getExportProgress_v2.0
    intent: Check a v2.0 export job
    question: Is my v2.0 ticket export finished yet?
  phrasing_ops: 11
  slug: cm-com-exports-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Facebook API from CM.com — 5 operation(s) for facebook.
  name: CM.com Facebook API
  phrasing_intents:
  - id: Facebook_GetFacebookConnectionsAsync
    intent: List Facebook connections for a channel request
    question: Which Facebook connections are set up for my WhatsApp channel request?
  - id: Facebook_ProcessFacebookConnectionSessionCodeAsync
    intent: Process a Facebook connection session code
    question: How do I finish connecting a Facebook account after the dialog session code?
  - id: Facebook_GetFacebookConnectionAsync
    intent: Get one Facebook connection
    question: What are the details of a specific Facebook connection?
  - id: Facebook_GetFacebookAccountAsync
    intent: Get the Facebook account linked to a channel request
    question: Which Facebook account is linked to my channel request?
  - id: Facebook_AddFacebookAccountAsync
    intent: Link a Facebook account to a channel request
    question: How do I connect a Facebook account to a WhatsApp channel request?
  - id: Facebook_GetFacebookAccountFormInputAsync
    intent: Get the form input for a Facebook account
    question: What form fields are needed to add a Facebook account?
  - id: Facebook_AddFacebookAccountFormInputAsync
    intent: Submit form input for a Facebook account
    question: How do I submit the details for a Facebook account I'm adding?
  phrasing_ops: 7
  slug: cm-com-facebook-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Flow Builder API from CM.com — 1 operation(s) for flow builder.
  name: CM.com Flow Builder API
  phrasing_intents:
  - id: postVoiceapiV2Flowbuilder
    intent: Call a FlowBuilder flow
    question: How do I start an outbound call that runs a FlowBuilder flow?
  phrasing_ops: 1
  slug: cm-com-flow-builder-api
- baseURL: http://api.cm.com
  baseurl_source: contract
  description: The FromAddress API from CM.com — 2 operation(s) for fromaddress.
  name: CM.com From Address API
  phrasing_intents:
  - id: FromAddress_GetFromAddressesAsync
    intent: List sender addresses on an account
    question: Which sender addresses are set up on my bulk email account?
  - id: FromAddress_AddFromAddressAsync
    intent: Add a sender address
    question: How do I add a new sender address to my bulk email account?
  - id: FromAddress_GetFromAddressAsync
    intent: Get one sender address
    question: What name and email does a specific sender address have?
  - id: FromAddress_UpdateFromAddressAsync
    intent: Rename a sender address
    question: Can I change the name of a sender address without touching its email?
  - id: FromAddress_DeleteFromAddressAsync
    intent: Delete a sender address
    question: How do I remove a sender address from my account?
  phrasing_ops: 5
  slug: cm-com-fromaddress-api
- baseURL: http://api.cm.com
  baseurl_source: contract
  description: The FromDomains API from CM.com — 3 operation(s) for fromdomains.
  name: CM.com From Domains API
  phrasing_intents:
  - id: FromDomains_GetFromDomainsAsync
    intent: List sender domains on an account
    question: Which sender domains are set up on my bulk email account?
  - id: FromDomains_AddFromDomainAsync
    intent: Add a sender domain
    question: How do I add a new sender domain to my bulk email account?
  - id: FromDomains_GetFromDomainAsync
    intent: Get a sender domain
    question: Is a particular sender domain verified on my account?
  - id: FromDomains_DeleteFromDomainAsync
    intent: Delete a sender domain
    question: Can I remove a sender domain I no longer send from?
  - id: FromDomains_VerifyFromDomainAsync
    intent: Verify a sender domain
    question: How do I verify a sender domain so I can send from it?
  phrasing_ops: 5
  slug: cm-com-fromdomains-api
- baseURL: https://globalreseller.nl/webservices
  baseurl_source: contract
  description: The GetAvailability API from CM.com — 1 operation(s) for getavailability.
  name: CM.com Get Availability API
  phrasing_intents:
  - id: getavailability
    intent: Check availability for a date range
    question: Is a museum exhibit available for a whole day or only at certain times?
  phrasing_ops: 1
  slug: cm-com-getavailability-api
- baseURL: https://globalreseller.nl/webservices
  baseurl_source: contract
  description: The GetAvailableUsers API from CM.com — 1 operation(s) for getavailableusers.
  name: CM.com Get Available Users API
  phrasing_intents:
  - id: getavailableusers
    intent: Get all available users
    question: Which users are available to book in the system?
  phrasing_ops: 1
  slug: cm-com-getavailableusers-api
- baseURL: https://globalticket.com/webservices/scanapi
  baseurl_source: contract
  description: The GetBarcodeStatus API from CM.com — 1 operation(s) for getbarcodestatus.
  name: CM.com Get Barcode Status API
  phrasing_intents:
  - id: set-status
    intent: Check a ticket barcode's validity
    question: Is a specific barcode valid for entry?
  phrasing_ops: 1
  slug: cm-com-getbarcodestatus-api
- baseURL: https://globalticket.com/webservices/scanapi
  baseurl_source: contract
  description: The GetGroupReservations API from CM.com — 1 operation(s) for getgroupreservations.
  name: CM.com Get Group Reservations API
  phrasing_intents:
  - id: getgroupreservations
    intent: Get group education reservations for a date
    question: How do I pull group and education reservations for a specific date?
  phrasing_ops: 1
  slug: cm-com-getgroupreservations-api
- baseURL: https://globalreseller.nl/webservices
  baseurl_source: contract
  description: The GetTicketTypes API from CM.com — 1 operation(s) for gettickettypes.
  name: CM.com Get Ticket Types API
  phrasing_intents:
  - id: gettickettypes-1
    intent: Get ticket types for a museum user
    question: What ticket types are available for a museum user?
  phrasing_ops: 1
  slug: cm-com-gettickettypes-api
- baseURL: https://globalticket.com/webservices/scanapi
  baseurl_source: contract
  description: The GetTurnover API from CM.com — 1 operation(s) for getturnover.
  name: CM.com Get Turnover API
  phrasing_intents:
  - id: getturnover
    intent: Get turnover, discount and tickets sold
    question: How much turnover and how many tickets were sold between two dates?
  phrasing_ops: 1
  slug: cm-com-getturnover-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Google Pay is a fast and secure payment method that allows customers to pay online using their Google account.
  name: CM.com Google Pay API
  phrasing_intents:
  - id: createGooglePaySession
    intent: Initialize a Google Pay session
    question: How do I start a Google Pay payment session for a checkout?
  - id: getGooglePaySession
    intent: Check a Google Pay session
    question: Is my Google Pay session still active?
  - id: createGooglePaySessionTransaction
    intent: Authorize a Google Pay payment
    question: How do I charge a shopper's card through Google Pay?
  - id: getGooglePaySessionTransactions
    intent: List transactions in a Google Pay session
    question: Which transactions have been made in a Google Pay session?
  - id: getGooglePaySessionTransaction
    intent: Get one Google Pay transaction
    question: What happened with a specific Google Pay payment?
  - id: createGooglePaySessionTransactionRefund
    intent: Refund a Google Pay transaction
    question: How do I refund a shopper's Google Pay payment?
  - id: getGooglePaySessionTransactionRefunds
    intent: List refunds for a Google Pay transaction
    question: Which refunds have been issued against a Google Pay payment?
  phrasing_ops: 7
  slug: cm-com-googlepay-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The GooglesBusinessMessages API from CM.com — 22 operation(s) for googlesbusinessmessages.
  name: CM.com Googles Business Messages API
  phrasing_intents:
  - id: GooglesBusinessMessages_GetGooglesBusinessMessagesAgentsAsync
    intent: List agents on a channel request
    question: Which Google Business Messages agents are set up on a channel request?
  - id: GooglesBusinessMessages_GetGooglesBusinessMessagesAgentAsync
    intent: Get one agent on a channel request
    question: What are the details of a single agent on a channel request?
  - id: GooglesBusinessMessages_GetGooglesBusinessMessagesBrandAgentsAsync
    intent: List Business Messages agents for a channel
    question: Which Google Business Messages agents are set up for my channel request?
  - id: GooglesBusinessMessages_AddGooglesBusinessMessagesAgentAsync
    intent: Add an agent to a brand on a channel request
    question: How do I add a new agent to a brand on a channel request?
  - id: GooglesBusinessMessages_GetGooglesBusinessMessagesBrandAgentAsync
    intent: Get one Business Messages agent
    question: Can I look up a single Google Business Messages agent by ID?
  - id: GooglesBusinessMessages_DeleteGooglesBusinessMessagesAgentAsync
    intent: Delete an agent from a brand on a channel request
    question: How do I remove an agent from a brand on a channel request?
  - id: GooglesBusinessMessages_GetGooglesBusinessMessagesAgentFormInputAsync
    intent: Get a brand agent's form input
    question: Where do I find the form input a brand agent uses?
  - id: GooglesBusinessMessages_AddGooglesBusinessMessagesAgentFormInputAsync
    intent: Set a brand agent's form input
    question: How do I set the form input for a brand agent?
  phrasing_ops: 34
  slug: cm-com-googlesbusinessmessages-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  conformant_ops: 2
  description: Service health check endpoints
  name: CM.com Health API
  phrasing_intents:
  - id: conversational-ai-health-check
    intent: Check Conversational AI API reachability
    question: Is the Conversational AI API up and reachable with my credentials?
  - id: engagement-health-check
    intent: Check Customer Engagement API reachability
    question: Is the Customer Engagement API reachable with my credentials?
  - id: HealthController_check_v1.0
    intent: Check Live Entrance v1.0 API health
    question: Is the Live Entrance v1.0 API up?
  - id: HealthController_check_v2.0
    intent: Check Live Entrance v2.0 API health
    question: Is the Live Entrance v2.0 API up?
  - id: getHealth
    intent: Check Mobile Appmiral Ticketing API health
    question: Is the Mobile Appmiral Ticketing API up?
  - id: messaging-health-check
    intent: Check Messaging API reachability
    question: Is the Messaging API reachable with my credentials?
  phrasing_ops: 6
  slug: cm-com-health-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: iDEAL is a widely used online payment method in the Netherlands, allowing customers to pay directly from their bank accounts.
  name: CM.com I DEAL API
  phrasing_intents:
  - id: createIdealTransaction
    intent: Create an iDEAL payment
    question: How do I start an iDEAL payment from my checkout?
  - id: getIdealTransaction
    intent: Check an iDEAL payment's status
    question: Has the iDEAL payment been paid yet?
  - id: refundIdealPayment
    intent: Refund an iDEAL payment
    question: Can I refund an iDEAL payment that hasn't been processed yet?
  - id: getIdealRefunds
    intent: List refunds for an iDEAL payment
    question: Which refunds have been issued for an iDEAL transaction?
  - id: getIdealPayFastUserToken
    intent: Get the Pay Fast user token for a payment
    question: Where do I get the Pay Fast user token a consumer gave consent for?
  - id: getIdealPayFastUserPreferences
    intent: Get a consumer's preferred bank for Pay Fast
    question: Which bank account does a consumer prefer for Pay Fast payments?
  phrasing_ops: 6
  slug: cm-com-ideal-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: iDEAL-QR codes can be used to initiate a predefined iDEAL transaction by scanning the QR-code by a Consumer mobile device.
  name: CM.com I DEAL QR API
  phrasing_intents:
  - id: createIdealQRTransaction
    intent: Create an iDEAL QR payment
    question: How do I generate a QR code for a customer to pay by iDEAL?
  - id: getIdealQRTransaction
    intent: Get an iDEAL QR transaction
    question: What is the status of an iDEAL QR transaction?
  - id: getIdealQRTransactionPayments
    intent: List payments on an iDEAL QR transaction
    question: Which payments have been made against an iDEAL QR transaction?
  - id: getIdealQRPayment
    intent: Get one payment on an iDEAL QR transaction
    question: How much was a specific payment on an iDEAL QR code?
  - id: getIdealQRTransactionPaymentsSummary
    intent: Summarize payments on an iDEAL QR transaction
    question: What is the total paid on an iDEAL QR transaction?
  - id: createIdealQRTransactionRefund
    intent: Refund a payment on an iDEAL QR code
    question: How do I refund a customer who paid by scanning my iDEAL QR code?
  - id: getIdealQRTransactionRefunds
    intent: List refunds on an iDEAL QR payment
    question: Which refunds have been issued for a payment on an iDEAL QR code?
  - id: bulkCreateIdealQROrdersController
    intent: Create many iDEAL QR codes at once
    question: Can I generate a batch of iDEAL QR codes in one request?
  phrasing_ops: 8
  slug: cm-com-ideal-qr-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Identification API from CM.com — 1 operation(s) for identification.
  name: CM.com Identification API
  phrasing_intents:
  - id: list_identifications
    intent: Get identification results for an invitee
    question: What identification methods and results does an invitee have?
  phrasing_ops: 1
  slug: cm-com-identification-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Request an Identity Match check
  name: CM.com Identity Match API
  phrasing_intents:
  - id: create_identity_match
    intent: Match a phone number to a person
    question: Can I confirm a phone number belongs to a person by matching name and address?
  phrasing_ops: 1
  slug: cm-com-identity-match-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Data import operations
  name: CM.com Imports API
  phrasing_intents:
  - id: ImportsController_findAll_v1.0
    intent: List ticket imports (v1.0)
    question: Which ticket imports have failed in my organisation?
  - id: ImportsController_downloadFailedRows_v1.0
    intent: Download failed rows of a ticket import (v1.0)
    question: How do I get the rows that failed when I imported tickets?
  - id: ImportsController_downloadExampleTicketImportCsv_v1.0
    intent: Download a ticket import example (v1.0)
    question: What format should my ticket import file follow?
  - id: ImportsController_remove_v1.0
    intent: Delete a ticket import (v1.0)
    question: How do I delete a single failed ticket import?
  - id: ImportsController_delete_v1.0
    intent: Bulk delete ticket imports (v1.0)
    question: Can I delete several ticket imports at once?
  - id: ImportsController_findAll_v2.0
    intent: List ticket imports into an organisation
    question: Which ticket imports have I run into an organisation?
  - id: ImportsController_downloadFailedRows_v2.0
    intent: Download rows that failed a ticket import
    question: How do I get the rows that failed a ticket import?
  - id: ImportsController_downloadExampleTicketImportCsv_v2.0
    intent: Download a ticket import example CSV
    question: Can I get an example CSV for importing tickets?
  phrasing_ops: 10
  slug: cm-com-imports-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: in3 is a Dutch BNPL method where customers pay in 3 installments, at no extra cost and without having to register with the Bureau Krediet Registratie (BKR). in3 guarantees settlement after receiving t
  name: CM.com In3 API
  phrasing_intents:
  - id: createIn3Transaction
    intent: Create an in3 payment transaction
    question: How do I start an in3 payment for an order?
  - id: getIn3Transaction
    intent: Get an in3 payment transaction
    question: What are the details of an in3 transaction I created?
  - id: createIn3Refund
    intent: Refund an in3 payment
    question: How do I refund part of an in3 payment?
  - id: getIn3Refunds
    intent: List refunds for an in3 transaction
    question: Which refunds have been issued for an in3 transaction?
  phrasing_ops: 4
  slug: cm-com-in3-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Instagram API from CM.com — 5 operation(s) for instagram.
  name: CM.com Instagram API
  phrasing_intents:
  - id: Instagram_GetInstagramConnectionsAsync
    intent: List Instagram connections for a channel request
    question: Which Instagram connections exist for my Instagram channel request?
  - id: Instagram_ProcessInstagramConnectionSessionCodeAsync
    intent: Complete Instagram connection with a session code
    question: How do I finish an Instagram connection using the session code from the dialog?
  - id: Instagram_GetInstagramConnectionAsync
    intent: Get one Instagram connection
    question: What are the details of a specific Instagram connection?
  - id: Instagram_GetInstagramAccountAsync
    intent: Get the Instagram account linked to a channel request
    question: Which Instagram account is linked to my Instagram channel request?
  - id: Instagram_AddInstagramAccountAsync
    intent: Add an Instagram account to a channel request
    question: How do I add an Instagram account to an Instagram channel request?
  - id: Instagram_GetInstagramAccountFormInputAsync
    intent: Get the Instagram account form input for a channel request
    question: What Instagram account details are still missing for my channel request?
  - id: Instagram_AddInstagramAccountFormInputAsync
    intent: Submit Instagram account form input for a channel request
    question: How do I submit Instagram account details after the user logs in?
  phrasing_ops: 7
  slug: cm-com-instagram-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: User invitation lifecycle
  name: CM.com Invitations API
  phrasing_intents:
  - id: InvitationsController_getInvitation_v1.0
    intent: Get an invitation (v1.0)
    question: What are the details of an invitation in the v1.0 API?
  - id: InvitationsController_acceptInvitation_v1.0
    intent: Accept an invitation (v1.0)
    question: How does a guest accept an invitation in the v1.0 API?
  - id: InvitationsController_revokeInvitation_v1.0
    intent: Revoke an invitation (v1.0)
    question: Can I cancel an invitation before it is accepted in the v1.0 API?
  - id: InvitationsController_resendInvitation_v1.0
    intent: Resend an invitation (v1.0)
    question: How do I send an invitation again with the v1.0 API?
  - id: InvitationsController_getInvitation_v2.0
    intent: Get an invitation (v2.0)
    question: What does the v2.0 API return for an invitation?
  - id: InvitationsController_acceptInvitation_v2.0
    intent: Accept an invitation (v2.0)
    question: How does a guest accept an invitation in the v2.0 API?
  - id: InvitationsController_revokeInvitation_v2.0
    intent: Revoke an invitation
    question: How do I cancel an invitation that was sent to the wrong person?
  - id: InvitationsController_resendInvitation_v2.0
    intent: Resend an invitation
    question: How do I send an invitation again after the invitee lost the link?
  phrasing_ops: 8
  slug: cm-com-invitations-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Manage invites
  name: CM.com Invite API
  phrasing_intents:
  - id: list_dossier_invites
    intent: List invites in a dossier
    question: Who has been invited to sign a dossier?
  - id: create_dossier_invite
    intent: Invite someone to a dossier
    question: How do I invite a signer to a dossier?
  - id: get_dossier_invite
    intent: Get one invite in a dossier
    question: What is the status of a specific invite?
  - id: delete_dossier_invite
    intent: Remove an invite from a dossier
    question: How do I withdraw an invitation from a dossier?
  phrasing_ops: 4
  slug: cm-com-invite-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Invitee API from CM.com — 1 operation(s) for invitee.
  name: CM.com Invitee API
  phrasing_intents:
  - id: replace_dossier_invitee
    intent: Update an invitee on a dossier
    question: How do I change the email or phone number of someone invited to sign a dossier?
  phrasing_ops: 1
  slug: cm-com-invitee-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Keywords API from CM.com — 2 operation(s) for keywords.
  name: CM.com Keywords API
  phrasing_intents:
  - id: Keywords_GetKeywordClaimsAsync
    intent: List claimed keywords
    question: Which keywords has my account claimed?
  - id: Keywords_AddKeywordClaimAsync
    intent: Claim a keyword
    question: How do I claim a short code for SMS or WhatsApp?
  - id: Keywords_GetKeywordClaimAsync
    intent: Get a keyword claim
    question: What are the details of one keyword claim?
  - id: Keywords_CancelKeywordClaimAsync
    intent: Cancel a keyword claim
    question: How do I give up a keyword I claimed?
  phrasing_ops: 4
  slug: cm-com-keywords-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Klarna is a payment method that allows customers to pay for their purchases later, either in installments or at a later date.
  name: CM.com Klarna API
  phrasing_intents:
  - id: createKlarnaTransaction
    intent: Create a Klarna payment transaction
    question: How do I start a Klarna payment for a customer's order?
  - id: getKlarnaTransaction
    intent: Get a Klarna transaction
    question: What is the status of a Klarna payment I created?
  - id: createKlarnaRefund
    intent: Refund a Klarna transaction
    question: How do I refund part of a customer's Klarna payment?
  - id: getKlarnaRefunds
    intent: List refunds on a Klarna transaction
    question: Which refunds have been issued against a Klarna transaction?
  phrasing_ops: 4
  slug: cm-com-klarna-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Line API from CM.com — 5 operation(s) for line.
  name: CM.com Line API
  phrasing_intents:
  - id: Line_GetLineAccountAsync
    intent: Get a LINE account
    question: What is the status of the LINE account I requested?
  - id: Line_AddLineAccountAsync
    intent: Add a LINE account
    question: How do I onboard a LINE account for a channel request?
  - id: Line_GetLineAccountFormInputAsync
    intent: Get a LINE account's form input
    question: What form input was submitted for a LINE account?
  - id: Line_AddLineAccountFormInputAsync
    intent: Submit form input for a LINE account
    question: How do I submit the form details for a LINE account?
  - id: Line_GetLineNotifyServicesAsync
    intent: List LINE notify services
    question: Which LINE notify services are set up for a channel request?
  - id: Line_AddLineNotifyServiceAsync
    intent: Add a LINE notify service
    question: How do I add a LINE notify service for a channel request?
  - id: Line_GetLineNotifyServiceAsync
    intent: Get a LINE notify service
    question: What store ID is a LINE notify service using?
  - id: Line_UpdateLineNotifyServiceAsync
    intent: Update a LINE notify service
    question: Can I change the store ID of an existing LINE notify service?
  phrasing_ops: 9
  slug: cm-com-line-api
- baseURL: http://api.cm.com
  baseurl_source: contract
  description: The Mail API from CM.com — 3 operation(s) for mail.
  name: CM.com Mail API
  phrasing_intents:
  - id: Mail_GetMailAsync
    intent: Get a bulk email
    question: How do I look up one bulk email by ID?
  - id: Mail_AddSingleMailAsync
    intent: Send one email without a mailing
    question: Can I send a single email to a recipient without creating a mailing?
  - id: Mail_AddCampaignMailAsync
    intent: Add a mail to a triggered campaign
    question: How do I add a mail to a triggered campaign?
  phrasing_ops: 3
  slug: cm-com-mail-api
- baseURL: http://api.cm.com
  baseurl_source: contract
  description: The Mailing API from CM.com — 2 operation(s) for mailing.
  name: CM.com Mailing API
  phrasing_intents:
  - id: Mailing_GetMailingsForCampaignAsync
    intent: List the mailings in a campaign
    question: What mailings are in a bulk email campaign?
  - id: Mailing_AddMailingForCampaignAsync
    intent: Create a mailing in a campaign
    question: How do I add a new mailing to a bulk email campaign?
  - id: Mailing_GetMailingForCampaignAsync
    intent: Get one mailing in a campaign
    question: How do I view a single mailing inside a campaign?
  - id: Mailing_UpdateMailingForCampaignAsync
    intent: Update a mailing in a campaign
    question: How do I change the subject of a mailing already in a campaign?
  - id: Mailing_DeleteMailingForCampaignAsync
    intent: Delete a mailing from a campaign
    question: How do I remove a mailing from a bulk email campaign?
  phrasing_ops: 5
  slug: cm-com-mailing-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Marketing Trackers API from CM.com — 2 operation(s) for marketing trackers.
  name: CM.com Marketing Trackers API
  phrasing_intents:
  - id: ListMarketingTrackers
    intent: List marketing trackers for an event
    question: How do I see how many clicks and tickets each of my event's shops brought in?
  - id: CreateMarketingTracker
    intent: Create a marketing tracker for a shop
    question: How do I get a tracking link for my Instagram or Facebook shop?
  - id: DeleteMarketingTracker
    intent: Delete a marketing tracker
    question: Can I delete a marketing tracker I created myself?
  phrasing_ops: 3
  slug: cm-com-marketing-trackers-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Merchant API from CM.com — 1 operation(s) for merchant.
  name: CM.com Merchant API
  phrasing_intents:
  - id: get_merchant
    intent: Get a merchant's information
    question: What details are stored for my merchant account?
  phrasing_ops: 1
  slug: cm-com-merchant-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Messages API from CM.com — 18 operation(s) for messages.
  name: CM.com Messages API
  phrasing_intents:
  - id: Messages_GetMessagesAsync
    intent: List message campaigns
    question: Which message campaigns have I sent?
  - id: Messages_AddMessageAsync
    intent: Create a message campaign
    question: How do I create a new message campaign?
  - id: Messages_DeleteMessagesAsync
    intent: Delete several message campaigns
    question: Can I delete multiple campaigns at once?
  - id: Messages_SendTestMessageOnTheFlyAsync
    intent: Send a test campaign
    question: How do I send a test message without saving it?
  - id: Messages_CalculateMessageCostAsync
    intent: Estimate the cost of a campaign
    question: How much will a message campaign cost?
  - id: Messages_CancelMessageAsync
    intent: Cancel a message campaign
    question: Can I cancel a campaign that is still sending?
  - id: Messages_GetMessageAsync
    intent: Get a message campaign
    question: What are the details of one message campaign?
  - id: Messages_UpdateMessageAsync
    intent: Update a message campaign
    question: How do I change the content of an existing campaign?
  phrasing_ops: 22
  slug: cm-com-messages-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The MobilePush API from CM.com — 9 operation(s) for mobilepush.
  name: CM.com Mobile Push API
  phrasing_intents:
  - id: MobilePush_GetMobilePushAndroidApplicationAsync
    intent: Get an Android mobile push app
    question: What certificate details are stored for my Android mobile push application?
  - id: MobilePush_UpdateMobilePushAndroidApplicationAsync
    intent: Update an Android mobile push app
    question: How do I upload a new Android certificate to a mobile push app?
  - id: MobilePush_DeleteMobilePushAndroidApplicationAsync
    intent: Delete an Android mobile push app
    question: Can I remove the Android app from a mobile push channel request?
  - id: MobilePush_GetMobilePushApplicationsAsync
    intent: List mobile push apps on a channel request
    question: Which mobile push apps exist for a channel request?
  - id: MobilePush_AddMobilePushApplicationAsync
    intent: Add a mobile push app to a channel request
    question: How do I register a new mobile push app for a channel request?
  - id: MobilePush_GetMobilePushApplicationAsync
    intent: Get an App Store mobile push application
    question: How do I read the App Store mobile push application I submitted through a channel request?
  - id: MobilePush_UpdateMobilePushApplicationAsync
    intent: Update a mobile push app
    question: Can I change the name or OTP sender of an existing mobile push app?
  - id: MobilePush_DeleteMobilePushApplicationAsync
    intent: Delete an App Store mobile push application
    question: Can I remove the App Store mobile push application I registered?
  phrasing_ops: 17
  slug: cm-com-mobilepush-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Notification API from CM.com — 1 operation(s) for notification.
  name: CM.com Notification API
  phrasing_intents:
  - id: postVoiceapiV2Notification
    intent: Send a voice notification
    question: How do I call a customer with a recorded message?
  phrasing_ops: 1
  slug: cm-com-notification-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Check a phone number
  name: CM.com Number API
  phrasing_intents:
  - id: create_check
    intent: Check a phone number for validity and operator
    question: Is this phone number valid and what operator does it belong to?
  phrasing_ops: 1
  slug: cm-com-number-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Number Requests API from CM.com — 7 operation(s) for number requests.
  name: CM.com Number Requests API
  phrasing_intents:
  - id: getVoicePhonenumberrequestapiV1ByAccountGuidNumberrequests
    intent: List phone number requests
    question: Which phone number requests have I placed on my account?
  - id: postVoicePhonenumberrequestapiV1ByAccountGuidNumberrequests
    intent: Request phone numbers
    question: How do I request new phone numbers for my account?
  - id: getVoicePhonenumberrequestapiV1ByAccountGuidNumberrequestsByOrderId
    intent: Get a phone number request
    question: What is the status of one phone number request?
  - id: getVoicePhonenumberrequestapiV1NumberrequestsStatuses
    intent: List phone number request statuses
    question: What statuses can a phone number request go through?
  - id: getVoicePhonenumberrequestapiV1NumberrequestsByCountryCodeRequirements
    intent: Get requirements for a country
    question: What documents do I need to submit for a number request in a given country?
  - id: getVoicePhonenumberrequestapiV1NumberrequestsRestrictions
    intent: Get number request restrictions
    question: What is the maximum number of numbers I can request at once?
  - id: getVoicePhonenumberrequestapiV1ByAccountGuidNumberrequestsAvailability
    intent: Check phone number availability
    question: Are the numbers I want still available before I request them?
  - id: getVoicePhonenumberrequestapiV1NumberrequestsLocaleOptions
    intent: Get locale options for number requests
    question: What area codes and cities can I request numbers in for a country?
  phrasing_ops: 8
  slug: cm-com-number-requests-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Verify a phone number
  name: CM.com Number Verify API
  phrasing_intents:
  - id: create_number_verify
    intent: Verify a phone number is valid and online
    question: Is a phone number valid and currently online?
  - id: get_number_verify
    intent: Check a phone number verification transaction
    question: What is the result of a phone number verification transaction?
  phrasing_ops: 2
  slug: cm-com-number-verify-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Organisation onboarding flows
  name: CM.com Onboarding API
  phrasing_intents:
  - id: OnboardingController_onboard_v1.0
    intent: Onboard a new organisation (v1.0)
    question: How do I onboard a brand-new organisation with the v1.0 API?
  - id: OnboardingController_onboardExistingOrganisation_v1.0
    intent: Complete onboarding for an existing organisation (v1.0)
    question: How do I finish onboarding for an organisation I already have a UUID for, using v1.0?
  - id: OnboardingController_onboard_v2.0
    intent: Onboard a new organisation (v2.0)
    question: Can I create a new organisation onboarding record with the v2.0 API?
  - id: OnboardingController_onboardExistingOrganisation_v2.0
    intent: Complete onboarding for an existing organisation (v2.0)
    question: How do I finish onboarding an existing organisation using the v2.0 API?
  phrasing_ops: 4
  slug: cm-com-onboarding-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Orders API from CM.com — 4 operation(s) for orders.
  name: CM.com Orders API
  phrasing_intents:
  - id: ListOrders
    intent: List orders for an event
    question: Which orders have been placed for an event?
  - id: CreateOrder
    intent: Create an order for an event
    question: How do I create an order for an event and complete it right away?
  - id: ViewOrder
    intent: View an order
    question: What are the details of one order, including the customer and tickets?
  - id: CancelOrder
    intent: Cancel a pending order
    question: How do I release tickets reserved on an order that hasn't been completed?
  - id: CompleteOrder
    intent: Complete a pending order
    question: How do I pay for and complete an order that was created pending?
  phrasing_ops: 5
  slug: cm-com-orders-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Organisation management
  name: CM.com Organisations API
  phrasing_intents:
  - id: OrganisationsController_create_v1.0
    intent: Create an organisation (v1.0)
    question: How do I create a new organisation with the v1.0 API?
  - id: OrganisationsController_findAllByUser_v1.0
    intent: List organisations for the current user (v1.0)
    question: Which organisations does the current user have access to, according to the v1.0 API?
  - id: OrganisationsController_findOne_v1.0
    intent: Get an organisation's details (v1.0)
    question: How do I look up one organisation's details with the v1.0 API?
  - id: OrganisationsController_patch_v1.0
    intent: Update an organisation (v1.0)
    question: How do I change an organisation's email or callback URL with the v1.0 API?
  - id: OrganisationsController_remove_v1.0
    intent: Delete an organisation (v1.0)
    question: How do I delete an organisation with the v1.0 API?
  - id: OrganisationsController_findFeatures_v1.0
    intent: List an organisation's features (v1.0)
    question: Which features are enabled for my organisation in the v1.0 API?
  - id: OrganisationsController_patchFeature_v1.0
    intent: Enable or disable an organisation feature (v1.0)
    question: How do I turn a feature on or off for an organisation in the v1.0 API?
  - id: OrganisationsController_findSettings_v1.0
    intent: List an organisation's settings (v1.0)
    question: What settings are configured for my organisation in the v1.0 API?
  phrasing_ops: 30
  slug: cm-com-organisations-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Organizations API from CM.com — 2 operation(s) for organizations.
  name: CM.com Organizations API
  phrasing_intents:
  - id: Organizations_GetOrganizationAsync
    intent: Get an organization
    question: What details are stored for a given organization?
  - id: Organizations_GetOrganizationAccountsAsync
    intent: List an organization's accounts
    question: Which accounts belong to an organization?
  - id: Organizations_CreateOrganizationAccountAsync
    intent: Create an account for an organization
    question: How do I add a new account to an organization?
  phrasing_ops: 3
  slug: cm-com-organizations-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The OTP API from CM.com — 5 operation(s) for otp.
  name: CM.com OTP API
  phrasing_intents:
  - id: create_otp
    intent: Generate an SMS or voice OTP
    question: How do I send a one-time code by SMS to a phone number?
  - id: verify_otp
    intent: Verify an OTP by ID
    question: How do I check an OTP against the code I generated by ID?
  - id: postOtp
    intent: Create a new OTP code
    question: How do I create a new one-time verification code?
  - id: postOtpByIdVerify
    intent: Verify an OTP by ID with a code
    question: How do I verify a code against an OTP when I have the OTP's ID?
  - id: postVoiceapiV2Otp
    intent: Call a number and read an OTP
    question: How do I have a phone call read a one-time code to a user?
  phrasing_ops: 5
  slug: cm-com-otp-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Payment API from CM.com — 1 operation(s) for payment.
  name: CM.com Payment API
  phrasing_intents:
  - id: list_payments
    intent: Get payment methods and statuses for an invitee
    question: Which payment methods has a specific invitee accepted for a dossier?
  phrasing_ops: 1
  slug: cm-com-payment-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Payment methods API from CM.com — 1 operation(s) for payment methods.
  name: CM.com Payment methods API
  phrasing_intents:
  - id: ListPaymentMethods
    intent: List payment methods enabled for an event
    question: Which payment methods can online customers use for a specific event?
  - id: getPaymentMethods
    intent: List all activated payment methods
    question: What payment methods are activated across my account?
  phrasing_ops: 2
  slug: cm-com-payment-methods-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Payments API from CM.com — 2 operation(s) for payments.
  name: CM.com Payments API
  phrasing_intents:
  - id: Payments_GetAllPaymentsCredentialsAsync
    intent: List payment credentials for a channel request
    question: What payment credentials are set up for a channel request?
  - id: Payments_AddPaymentsCredentialsAsync
    intent: Add payment credentials to a channel request
    question: How do I add payment credentials to a channel request?
  - id: Payments_GetPaymentsCredentialsByIdAsync
    intent: Get payment credentials for a channel request
    question: How do I look up one payment credential by ID?
  - id: Payments_UpdatePaymentsCredentialsAsync
    intent: Update payment credentials for a channel request
    question: How do I change the name or active state of payment credentials?
  - id: Payments_DeletePaymentsCredentialsAsync
    intent: Delete payment credentials from a channel request
    question: How do I remove the payment credentials I set up on a channel request?
  phrasing_ops: 5
  slug: cm-com-payments-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Phone Number API from CM.com — 4 operation(s) for phone number.
  name: CM.com Phone Number API
  phrasing_intents:
  - id: getVoicePhonenumberapiV1ByAccountGuidPhonenumbers
    intent: List inbound phone numbers on a voice account
    question: Which inbound phone numbers are linked to my voice account?
  - id: putVoicePhonenumberapiV1ByAccountGuidPhonenumbers
    intent: Update inbound phone number configuration
    question: How do I change the configuration of inbound phone numbers on a voice account?
  - id: getVoicePhonenumberapiV1ByAccountGuidPhonenumbersExport
    intent: Export a voice account's phone numbers to Excel
    question: Can I download my voice account's phone numbers as an Excel file?
  - id: putVoicePhonenumberapiV1ByAccountGuidPhonenumbersByPhoneNumberCompanyprofile
    intent: Change a phone number's connected address
    question: How do I change the company profile address on a phone number?
  - id: getVoicePhonenumberapiV1ByOrganizationIdPhonenumbers
    intent: List all phone numbers across managed voice accounts
    question: As a voice reseller, how do I see every phone number across my managed accounts?
  phrasing_ops: 5
  slug: cm-com-phone-number-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Phone Number Range API from CM.com — 1 operation(s) for phone number range.
  name: CM.com Phone Number Range API
  phrasing_intents:
  - id: putVoicePhonenumberapiV1PhonenumberrangesByAccountGuidPhonenumbersByPhoneNumberCustomeralias
    intent: Set a custom alias on a phone number
    question: How do I give a phone number a custom alias so I can tell it apart from others?
  phrasing_ops: 1
  slug: cm-com-phone-number-range-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Porting Requests API from CM.com — 7 operation(s) for porting requests.
  name: CM.com Porting Requests API
  phrasing_intents:
  - id: getVoicePhonenumberrequestapiV1ByAccountGuidPortingrequests
    intent: List phone number porting requests
    question: Which phone numbers have I requested to port?
  - id: postVoicePhonenumberrequestapiV1ByAccountGuidPortingrequests
    intent: Request to port phone numbers
    question: How do I port my numbers from my current provider to CM.com?
  - id: getVoicePhonenumberrequestapiV1ByAccountGuidPortingrequestsByOrderId
    intent: Get a porting request
    question: What is the status of one porting request?
  - id: getVoicePhonenumberrequestapiV1PortingrequestsStatuses
    intent: List porting request statuses
    question: What statuses can a phone number porting request go through?
  - id: postVoicePhonenumberrequestapiV1ByAccountGuidPortingrequestsByOrderIdPerform
    intent: Complete a porting request
    question: How do I finish a porting request once it's ready?
  - id: postVoicePhonenumberrequestapiV1ByAccountGuidPortingrequestsByOrderIdCancel
    intent: Cancel a porting request
    question: Can I stop a porting request that is ready to be ported?
  - id: postVoicePhonenumberrequestapiV1ByAccountGuidPortingrequestsByOrderIdDocuments
    intent: Upload a document for a porting request
    question: How do I upload a letter of authorization for a porting request?
  - id: deleteVoicePhonenumberrequestapiV1ByAccountGuidPortingrequestsByOrderIdDocumentsByDocumentType
    intent: Delete a document from a porting request
    question: Can I remove a letter of authorization from a porting request?
  phrasing_ops: 8
  slug: cm-com-porting-requests-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Products management and configuration
  name: CM.com Products API
  phrasing_intents:
  - id: ProductsController_create_v1.0
    intent: Create a product (v1.0)
    question: How do I add a new ticket product to an organisation in the v1.0 entrance system?
  - id: ProductsController_findAllByOrganisation_v1.0
    intent: List an organisation's products (v1.0)
    question: Which ticket products does my organisation have in the v1.0 entrance system?
  - id: ProductsController_findOne_v1.0
    intent: Get a product by UUID (v1.0)
    question: What are the details of one product in the v1.0 entrance system?
  - id: ProductsController_patch_v1.0
    intent: Update a product (v1.0)
    question: How do I rename a ticket product in the v1.0 entrance system?
  - id: ProductsController_remove_v1.0
    intent: Delete a product (v1.0)
    question: How do I remove a ticket product from an organisation in the v1.0 entrance system?
  - id: ProductsController_create_v2.0
    intent: Create an entrance product
    question: How do I add a ticket type to my venue entrance?
  - id: ProductsController_findAllByOrganisation_v2.0
    intent: List an organisation's products (v2.0)
    question: Which products does my organisation have in the v2.0 entrance system?
  - id: ProductsController_findOne_v2.0
    intent: Get a product by UUID (v2.0)
    question: What are the details of one product in the v2.0 entrance system?
  phrasing_ops: 12
  slug: cm-com-products-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Profiles API from CM.com — 9 operation(s) for profiles.
  name: CM.com Profiles API
  phrasing_intents:
  - id: getProfileV10TenantsByTenantIdProfiletypesByProfileTypeIdProfiles
    intent: List profiles of a profile type
    question: Which profiles exist for a given profile type in a tenant?
  - id: postProfileV10TenantsByTenantIdProfiletypesByProfileTypeIdProfilesQuery
    intent: Query profiles of a profile type
    question: Can I run a complex query against profiles of one profile type?
  - id: getProfileV10TenantsByTenantIdProfiletypesByProfileTypeIdProfilesCount
    intent: Count profiles of a profile type
    question: How many profiles exist for a profile type in a tenant?
  - id: postProfileV10TenantsByTenantIdProfiletypesByProfileTypeIdProfilesCount
    intent: Count profiles matching a query
    question: How many profiles of a given type match a filter I define?
  - id: getProfileV10TenantsByTenantIdProfiletypesByProfileTypeIdSegmentsBySegmentIdCount
    intent: Get the count for one segment of a profile type
    question: How many members belong to a segment of a profile type?
  - id: getProfileV10TenantsByTenantIdProfiletypesByProfileTypeIdSegmentsBySegmentIdProfiles
    intent: List a tenant's profiles in a segment
    question: Can I page through the members of one segment of a profile type?
  - id: getProfileV10TenantsByTenantIdProfiletypesByProfileTypeIdProfilesBytokenByProfileToken
    intent: Get a profile by profile token
    question: How do I look up a profile using its profile token?
  - id: getProfileV10TenantsByTenantIdProfiletypesByProfileTypeIdProfilesBytokenByProfileTokenDetails
    intent: Get a profile's details by token
    question: Can I see the full details of a profile when I only have its token?
  phrasing_ops: 10
  slug: cm-com-profiles-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The ProfileTypeProperties API from CM.com — 2 operation(s) for profiletypeproperties.
  name: CM.com Profile Type Properties API
  phrasing_intents:
  - id: getProfileV10TenantsByTenantIdProfiletypesByProfileTypeIdProperties
    intent: List a profile type's properties
    question: What properties are defined on a profile type?
  - id: postProfileV10TenantsByTenantIdProfiletypesByProfileTypeIdProperties
    intent: Add a property to a profile type
    question: How do I add a new property to a profile type?
  - id: getProfileV10TenantsByTenantIdProfiletypesByProfileTypeIdPropertiesByPropertyId
    intent: Get a profile type property
    question: What type and settings does one property on a profile type have?
  - id: putProfileV10TenantsByTenantIdProfiletypesByProfileTypeIdPropertiesByPropertyId
    intent: Replace a profile type property
    question: How do I change the type or settings of an existing property?
  - id: deleteProfileV10TenantsByTenantIdProfiletypesByProfileTypeIdPropertiesByPropertyId
    intent: Delete a property from a profile type
    question: How do I remove a property from a profile type?
  phrasing_ops: 5
  slug: cm-com-profiletypeproperties-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The ProfileTypes API from CM.com — 5 operation(s) for profiletypes.
  name: CM.com Profile Types API
  phrasing_intents:
  - id: getProfileV10TenantsByTenantIdProfiletypes
    intent: List profile types for a tenant
    question: Which profile types are defined for my tenant?
  - id: postProfileV10TenantsByTenantIdProfiletypes
    intent: Create a profile type for a tenant
    question: How do I add a new profile type to my tenant?
  - id: getProfileV10TenantsByTenantIdProfiletypesMain
    intent: Get a tenant's main profile type
    question: What is the main profile type for my tenant?
  - id: getProfileV10TenantsByTenantIdProfiletypesByProfileTypeIdChildren
    intent: List a profile type's children
    question: Which profile types inherit from a given profile type?
  - id: getProfileV10TenantsByTenantIdEventtypesByEventTypeIdSessiontype
    intent: Get the session type for an event type
    question: Which session type is used for a given event type?
  - id: getProfileV10TenantsByTenantIdProfiletypesByProfileTypeId
    intent: Get a profile type
    question: How do I read one profile type by id?
  - id: putProfileV10TenantsByTenantIdProfiletypesByProfileTypeId
    intent: Replace a profile type
    question: How do I fully replace a profile type's definition?
  - id: deleteProfileV10TenantsByTenantIdProfiletypesByProfileTypeId
    intent: Delete a profile type
    question: How do I delete a profile type?
  phrasing_ops: 8
  slug: cm-com-profiletypes-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Prompts API from CM.com — 3 operation(s) for prompts.
  name: CM.com Prompts API
  phrasing_intents:
  - id: getVoiceAudiomanagerapiV1ByAccountGuidDirectoriesByAppAccountUsername
    intent: List directories in an app account's audio space
    question: What directories exist in my app account's audio space?
  - id: getVoiceAudiomanagerapiV1ByAccountGuidByAppAccountUsernameByPath
    intent: Get audio prompts at a path
    question: How do I download a file from my app account's audio folder?
  - id: postVoiceAudiomanagerapiV1ByAccountGuidByAppAccountUsernameByPath
    intent: Upload a file or create a directory
    question: How do I upload a new prompt file to an app account?
  - id: putVoiceAudiomanagerapiV1ByAccountGuidByAppAccountUsername
    intent: Move or rename files or directories
    question: How do I move or rename files in an app account's audio space?
  - id: deleteVoiceAudiomanagerapiV1ByAccountGuidByAppAccountUsername
    intent: Delete prompts from a voice app account
    question: Can I remove the prompts directory from a voice app account?
  phrasing_ops: 5
  slug: cm-com-prompts-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Manage reassignment requests
  name: CM.com Reassign Request API
  phrasing_intents:
  - id: list_reassignrequests
    intent: List reassignment requests
    question: Which dossier reassignment requests are still open?
  - id: get_reassignrequest
    intent: Get a reassignment request
    question: What are the details of one reassign request?
  - id: replace_reassignrequest
    intent: Approve or decline a reassignment request
    question: How do I approve a dossier reassignment request?
  phrasing_ops: 3
  slug: cm-com-reassign-request-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Receive Emails API from CM.com — 3 operation(s) for receive emails.
  name: CM.com Receive Emails API
  phrasing_intents:
  - id: op_26
    intent: List received inbound emails
    question: Which inbound emails have come in to my account?
  - id: op_27
    intent: Get one received email
    question: Can I read the full content of one inbound email?
  - id: op_28
    intent: List attachments of a received email
    question: Which attachments came with an inbound email?
  phrasing_ops: 3
  slug: cm-com-receive-emails-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Receive Webhooks API from CM.com — 2 operation(s) for receive webhooks.
  name: CM.com Receive Webhooks API
  phrasing_intents:
  - id: op_22
    intent: List inbound webhooks for a domain
    question: Which inbound webhooks are set up for a domain?
  - id: op_23
    intent: Create an inbound webhook for a domain
    question: How do I receive inbound emails for a domain?
  - id: op_24
    intent: Update an inbound webhook
    question: How do I change the URL of an existing inbound webhook?
  - id: op_25
    intent: Delete an inbound webhook
    question: How do I stop inbound email delivery for a domain?
  phrasing_ops: 4
  slug: cm-com-receive-webhooks-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Regulations API from CM.com — 1 operation(s) for regulations.
  name: CM.com Regulations API
  phrasing_intents:
  - id: getVoicePhonenumberrequestapiV1RegulationsCountryRequirements
    intent: Get number request rules by country
    question: What do I need to request a phone number in a given country?
  phrasing_ops: 1
  slug: cm-com-regulations-api
- baseURL: https://globalticket.com/webservices/scanapi
  baseurl_source: contract
  description: The ReleaseCapacity API from CM.com — 1 operation(s) for releasecapacity.
  name: CM.com Release Capacity API
  phrasing_intents:
  - id: releasecapacity
    intent: Force release reserved capacity
    question: How do I release reserved capacity on a pending reservation?
  phrasing_ops: 1
  slug: cm-com-releasecapacity-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Requests API from CM.com — 2 operation(s) for requests.
  name: CM.com Requests API
  phrasing_intents:
  - id: getVoicePhonenumberrequestapiV1ByCountryCodeRequiredfields
    intent: Get required fields for a country
    question: What extra information does a phone number request need in a given country?
  - id: getVoicePhonenumberrequestapiV1BlockedCountries
    intent: List blocked countries
    question: Which countries can't receive phone number requests?
  phrasing_ops: 2
  slug: cm-com-requests-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Password reset request flow
  name: CM.com Reset Password API
  phrasing_intents:
  - id: ResetPasswordController_getPasswordResetRequest_v1.0
    intent: Get a v1.0 password reset request
    question: How do I check the status of a v1.0 password reset request?
  - id: ResetPasswordController_resetPassword_v1.0
    intent: Reset a user password (v1.0)
    question: How do I set a new password using a v1.0 reset request?
  - id: ResetPasswordController_requestPasswordReset_v1.0
    intent: Request a password reset (v1.0)
    question: How do I start a password reset for a user by email?
  - id: ResetPasswordController_getPasswordResetRequest_v2.0
    intent: Get a v2.0 password reset request
    question: How do I check a v2.0 password reset request?
  - id: ResetPasswordController_resetPassword_v2.0
    intent: Reset a user password (v2.0)
    question: How do I set a new password with a v2.0 reset request?
  - id: ResetPasswordController_requestPasswordReset_v2.0
    intent: Request a password reset (v2.0)
    question: How do I start a v2.0 password reset for a user?
  phrasing_ops: 6
  slug: cm-com-reset-password-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Restrictions API from CM.com — 3 operation(s) for restrictions.
  name: CM.com Restrictions API
  phrasing_intents:
  - id: getVoiceSipaccountsapiV1ByAccountGuidSipaccountsBySipAccountGuidRestrictions
    intent: Get a SIP account's restrictions
    question: What prefixes are blocked or allowed on a SIP account?
  - id: getVoiceSipaccountsapiV1ByAccountGuidSipaccountsRestrictionsByThreshold
    intent: Find SIP accounts above a cost threshold
    question: Which SIP accounts are sending traffic over a given cost threshold?
  - id: putVoiceSipaccountsapiV1ByAccountGuidSipaccountsBySipAccountGuidRestrictionsByRestrictionType
    intent: Set a SIP account's whitelist or blacklist
    question: How do I block all prefixes except a few on a SIP account?
  phrasing_ops: 3
  slug: cm-com-restrictions-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The RichContentServices API from CM.com — 6 operation(s) for richcontentservices.
  name: CM.com Rich Content Services API
  phrasing_intents:
  - id: RichContentServices_GetRcsAccountAsync
    intent: Get an RCS account from a channel request
    question: Is the RCS account set up yet for my channel request?
  - id: RichContentServices_AddRcsAccountAsync
    intent: Add an RCS account
    question: How do I add an RCS account to a channel request?
  - id: RichContentServices_GetRcsAccountFormInputAsync
    intent: Get an RCS account's form input
    question: What form input did I submit for an RCS account?
  - id: RichContentServices_AddRcsAccountFormInputAsync
    intent: Submit form input for an RCS account
    question: How do I submit the form input for an RCS account?
  - id: RichContentServices_GetRcsProfilesAsync
    intent: List RCS profiles for a request
    question: Which RCS profiles exist for a channel request?
  - id: RichContentServices_AddRcsProfileAsync
    intent: Add an RCS profile to a channel request
    question: How do I add a profile to an RCS channel request?
  - id: RichContentServices_GetRcsProfileAsync
    intent: Get an RCS profile
    question: What does a given RCS profile contain?
  - id: RichContentServices_GetRcsProfileFormInputAsync
    intent: Get the RCS profile form input
    question: How do I see what I must fill in for an RCS profile?
  phrasing_ops: 9
  slug: cm-com-richcontentservices-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Riverty is a payment method that allows customers to pay for their purchases in installments or at a later date.
  name: CM.com Riverty API
  phrasing_intents:
  - id: createRivertyTransaction
    intent: Start a Riverty payment
    question: How do I take a Riverty payment from a shopper?
  - id: getRivertyTransaction
    intent: Check a Riverty transaction
    question: Has the shopper paid their Riverty transaction?
  - id: createRivertyCapture
    intent: Capture a Riverty transaction
    question: How do I capture the amount of a Riverty authorization?
  - id: getRivertyCaptures
    intent: List Riverty captures
    question: Which captures have been taken on a Riverty transaction?
  - id: createRivertyCancellation
    intent: Cancel an uncaptured Riverty authorization
    question: Can I cancel an authorization that was already partially captured?
  - id: createRivertyRefund
    intent: Refund a Riverty capture
    question: How do I refund a capture on a Riverty transaction?
  - id: getRivertyRefunds
    intent: List Riverty refunds
    question: Which refunds have been issued on a Riverty transaction?
  phrasing_ops: 7
  slug: cm-com-riverty-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Runtime API from CM.com — 1 operation(s) for runtime.
  name: CM.com Runtime API
  phrasing_intents:
  - id: get_conversation_items
    intent: Get items from a conversation
    question: How do I see the items in a conversation?
  phrasing_ops: 1
  slug: cm-com-runtime-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Scan API for barcode scanning, validate, check-in, and check-out operations
  name: CM.com Scanning API
  phrasing_intents:
  - id: ScanController_findAllByUser_v1.0
    intent: List my entrance plans
    question: Which entrance plans are set up for me?
  - id: ScanController_findPlan_v1.0
    intent: Get an entrance plan
    question: What are the details of one entrance plan?
  - id: ScanController_findEventsByEntrancePlan_v1.0
    intent: List events for an entrance plan
    question: Which events are scheduled under an entrance plan?
  - id: ScanController_findRulesByEntrancePlan_v1.0
    intent: List rules for an entrance plan
    question: What rules apply to an entrance plan?
  - id: ScanController_findVenuesByEntrancePlan_v1.0
    intent: List venues for an entrance plan
    question: Which venues are part of an entrance plan?
  - id: ScanController_findConstraintsByEntrancePlan_v1.0
    intent: List constraints for an entrance plan
    question: What constraints apply to an entrance plan?
  - id: ScanController_findProductsByEntrancePlan_v1.0
    intent: List products for an entrance plan
    question: Which products are available under an entrance plan?
  - id: ScanController_findTicketsByEntrancePlan_v1.0
    intent: List tickets scanned for an entrance plan
    question: Which tickets were scanned under an entrance plan between two dates?
  phrasing_ops: 54
  slug: cm-com-scanning-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Conditions attached to entrance plans and scanning rules
  name: CM.com Scanning Conditions API
  phrasing_intents:
  - id: ConditionsController_create_v1.0
    intent: Create a scanning condition (v1.0)
    question: How do I add a scanning condition to an entrance plan with the v1.0 API?
  - id: ConditionsController_findAllByEntrancePlan_v1.0
    intent: List scanning conditions on an entrance plan (v1.0)
    question: What scanning conditions are set up on an entrance plan in the v1.0 API?
  - id: ConditionsController_findOne_v1.0
    intent: Get a scanning condition (v1.0)
    question: How do I read one scanning condition from an entrance plan in v1.0?
  - id: ConditionsController_patch_v1.0
    intent: Update a scanning condition (v1.0)
    question: How do I change an existing scanning condition on an entrance plan in v1.0?
  - id: ConditionsController_remove_v1.0
    intent: Delete a scanning condition (v1.0)
    question: How do I remove a scanning condition from an entrance plan with v1.0?
  - id: ConditionsController_create_v2.0
    intent: Create a scanning condition on an entrance plan
    question: How do I add a condition that checks a person's age against an entrance plan?
  - id: ConditionsController_findAllByEntrancePlan_v2.0
    intent: List scanning conditions on an entrance plan
    question: What scanning conditions are configured on an entrance plan?
  - id: ConditionsController_findOne_v2.0
    intent: Get a scanning condition on an entrance plan
    question: How can I read one scanning condition on an entrance plan?
  phrasing_ops: 10
  slug: cm-com-scanning-conditions-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Rules governing scan behaviour
  name: CM.com Scanning Rules API
  phrasing_intents:
  - id: RulesController_create_v1.0
    intent: Create a scanning rule (v1)
    question: How do I create a scanning rule for an entrance plan in v1?
  - id: RulesController_findAllByEntrancePlan_v1.0
    intent: List scanning rules for an entrance plan (v1)
    question: What scanning rules apply to an entrance plan in the v1 API?
  - id: RulesController_createMany_v1.0
    intent: Create many scanning rules at once (v1)
    question: Can I bulk-create scanning rules for an entrance plan in v1?
  - id: RulesController_patchMany_v1.0
    intent: Bulk-update scan-config of many rules (v1)
    question: Can I change the scan config of several rules at once in v1?
  - id: RulesController_removeMany_v1.0
    intent: Delete several scanning rules at once (v1)
    question: Can I bulk-delete scanning rules for an entrance plan in v1?
  - id: RulesController_findOne_v1.0
    intent: Get one scanning rule (v1)
    question: How do I fetch a single scanning rule by UUID in v1?
  - id: RulesController_patch_v1.0
    intent: Update a scanning rule (v1)
    question: How do I edit an existing scanning rule in v1?
  - id: RulesController_remove_v1.0
    intent: Delete a scanning rule (v1)
    question: How do I delete one scanning rule in v1?
  phrasing_ops: 16
  slug: cm-com-scanning-rules-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The ScenarioConfiguration API from CM.com — 13 operation(s) for scenarioconfiguration.
  name: CM.com Scenario Configuration API
  phrasing_intents:
  - id: ScenarioConfiguration_GetScenarioConfigScenariosAdministrationAsync
    intent: List inbound scenario configurations
    question: Which inbound scenarios are configured for a shortcode and medium?
  - id: ScenarioConfiguration_AddScenarioConfigScenarioAdministrationAsync
    intent: Add an inbound scenario configuration
    question: How do I add a new inbound scenario for a shortcode?
  - id: ScenarioConfiguration_GetScenarioConfigScenarioAdministrationAsync
    intent: Get an inbound scenario configuration
    question: What medium and keyword does a given inbound scenario use?
  - id: ScenarioConfiguration_UpdateScenarioConfigScenarioAdministrationAsync
    intent: Update an inbound scenario configuration
    question: Can I deactivate an inbound scenario without deleting it?
  - id: ScenarioConfiguration_DeleteScenarioConfigScenarioAdministrationAsync
    intent: Delete an inbound scenario configuration
    question: How do I remove an inbound scenario I no longer need?
  - id: ScenarioConfiguration_GetScenarioConfigScenarioHandlersAdministrationAsync
    intent: List an inbound scenario's handlers
    question: Which MO handlers are attached to an inbound scenario?
  - id: ScenarioConfiguration_GetScenarioConfigScenarioEventsAdministrationAsync
    intent: List an inbound scenario's events
    question: What events have been recorded for an inbound scenario?
  - id: ScenarioConfiguration_GetScenarioConfigCountriesAdministrationAsync
    intent: List countries for inbound scenarios
    question: Which countries support inbound scenarios?
  phrasing_ops: 19
  slug: cm-com-scenarioconfiguration-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Seal a document with a certificate
  name: CM.com Seal API
  phrasing_intents:
  - id: seal_document
    intent: Seal a PDF document with a certificate
    question: How do I get a PDF document sealed with a certificate of authenticity?
  phrasing_ops: 1
  slug: cm-com-seal-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: For managing API keys
  name: CM.com Security API
  phrasing_intents:
  - id: getApiKeys
    intent: List my API keys
    question: Which API keys have I created for PayPlaza?
  - id: createApiKey
    intent: Create an API key
    question: How do I generate a new API key for my account?
  - id: deleteApiKey
    intent: Delete an API key
    question: How do I revoke an API key I no longer use?
  phrasing_ops: 3
  slug: cm-com-security-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Segments API from CM.com — 4 operation(s) for segments.
  name: CM.com Segments API
  phrasing_intents:
  - id: getProfileV10TenantsByTenantIdProfiletypesByProfileTypeIdSegments
    intent: List a profile type's segments
    question: Which segments are defined on a profile type for a tenant?
  - id: getProfileV10TenantsByTenantIdProfiletypesByProfileTypeIdSegmentsBySegmentId
    intent: Get a segment
    question: What is the definition of one segment on a profile type?
  - id: getProfileV10TenantsByTenantIdProfiletypesByProfileTypeIdSegmentsCount
    intent: Count a profile type's segments
    question: How many segments are defined on a profile type?
  - id: putProfileV10TenantsByTenantIdProfiletypesByProfileTypeIdSegmentsBySegmentIdRename
    intent: Rename a segment
    question: Can I rename an existing segment on a profile type?
  phrasing_ops: 4
  slug: cm-com-segments-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Send Email API from CM.com — 2 operation(s) for send email.
  name: CM.com Send Email API
  phrasing_intents:
  - id: op_1
    intent: Send a marketing email
    question: How do I send a newsletter or promotional email?
  - id: op_2
    intent: Send a transactional email
    question: How do I send a password reset or order confirmation email?
  phrasing_ops: 2
  slug: cm-com-send-email-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Senders API from CM.com — 2 operation(s) for senders.
  name: CM.com Senders API
  phrasing_intents:
  - id: Senders_GetSendersAsync
    intent: List sender addresses
    question: Which sender addresses are set up on my account?
  - id: Senders_AddSenderAsync
    intent: Add a sender address
    question: How do I add a new From address to my account?
  - id: Senders_UpdateSenderAsync
    intent: Update a sender address
    question: Can I change the name of an existing sender address?
  - id: Senders_DeleteSenderAsync
    intent: Remove a sender address
    question: How do I remove a sender address from my account?
  phrasing_ops: 4
  slug: cm-com-senders-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: SEPA Direct Debit allows merchants to collect payments directly from customer bank accounts within the SEPA zone.
  name: CM.com Sepa Direct Debit API
  phrasing_intents:
  - id: createSepaDirectDebitTransaction
    intent: Collect a SEPA direct debit payment
    question: How do I collect a recurring SEPA direct debit from a shopper?
  - id: getSepaDirectDebitTransaction
    intent: Check a SEPA direct debit transaction
    question: Has a SEPA direct debit payment been collected yet?
  - id: createSepaDirectDebitRefund
    intent: Refund a SEPA direct debit payment
    question: How do I refund a SEPA direct debit payment?
  - id: getSepaDirectDebitRefunds
    intent: List refunds on a SEPA direct debit
    question: Which refunds have been issued against a SEPA direct debit?
  - id: getSepaDirectDebitChargebacks
    intent: List chargebacks on a SEPA direct debit
    question: Has a SEPA direct debit payment been chargebacked?
  phrasing_ops: 5
  slug: cm-com-sepadirectdebit-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Machine-to-machine service token management
  name: CM.com Service tokens API
  phrasing_intents:
  - id: ServiceTokenController_getTokens_v2.0
    intent: List an organisation's service tokens
    question: Which service tokens exist for my organisation?
  - id: ServiceTokenController_createToken_v2.0
    intent: Create a service token
    question: How do I generate a new service token for an organisation?
  - id: ServiceTokenController_revealToken_v2.0
    intent: Reveal a service token's value
    question: How do I read the actual value of a service token?
  - id: ServiceTokenController_updateToken_v2.0
    intent: Rename a service token
    question: Can I rename an existing service token?
  - id: ServiceTokenController_deleteToken_v2.0
    intent: Delete a service token
    question: How do I revoke a service token?
  phrasing_ops: 5
  slug: cm-com-service-tokens-api
- baseURL: https://globalticket.com/webservices/scanapi
  baseurl_source: contract
  description: The SetBarcodeStatus API from CM.com — 1 operation(s) for setbarcodestatus.
  name: CM.com Set Barcode Status API
  phrasing_intents:
  - id: setbarcodestatus
    intent: Check in a ticket by barcode
    question: How do I mark a ticket as checked in at the venue?
  phrasing_ops: 1
  slug: cm-com-setbarcodestatus-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: System and organisation settings
  name: CM.com Settings API
  phrasing_intents:
  - id: ToolsController_syncCdpData_v1.0
    intent: Sync CDP data for an organisation (v1.0)
    question: How do I push CDP data for an organisation into the v1.0 sync tool?
  - id: ToolsController_syncCdpData_v2.0
    intent: Sync CDP data for an organisation (v2.0)
    question: How do I sync CDP data for an organisation using the v2.0 endpoint?
  phrasing_ops: 2
  slug: cm-com-settings-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The ShadowToken API from CM.com — 2 operation(s) for shadowtoken.
  name: CM.com Shadow Token API
  phrasing_intents:
  - id: ShadowToken_AddMessageUsingProductTokenAsync
    intent: Create a campaign message
    question: How do I create a new campaign message for a product token?
  - id: ShadowToken_TriggerMessageUsingProductTokenAsync
    intent: Trigger a campaign message
    question: How do I send a campaign message immediately instead of scheduling it?
  phrasing_ops: 2
  slug: cm-com-shadowtoken-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Request a SIM Swap check
  name: CM.com SIM Swap API
  phrasing_intents:
  - id: create_sim_swap
    intent: Request a SIM swap for a phone number
    question: How do I request a SIM swap for a phone number?
  phrasing_ops: 1
  slug: cm-com-sim-swap-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Sip Account Thresholds API from CM.com — 2 operation(s) for sip account thresholds.
  name: CM.com Sip Account Thresholds API
  phrasing_intents:
  - id: postVoiceThresholdsapiV1ByAccountGuidSipthresholds
    intent: Set a SIP cost threshold
    question: How do I get an email when my SIP account hits a cost limit?
  - id: getVoiceThresholdsapiV1ByAccountGuidSipthresholds
    intent: Get SIP cost thresholds
    question: What cost thresholds are set on my SIP account?
  - id: putVoiceThresholdsapiV1ByAccountGuidSipthresholdsBySipAccountThresholdGuid
    intent: Update an existing SIP cost threshold
    question: How do I change the amount on a SIP cost threshold I already created?
  - id: deleteVoiceThresholdsapiV1ByAccountGuidSipthresholdsBySipAccountThresholdGuid
    intent: Remove a SIP cost threshold
    question: How do I remove a SIP threshold?
  phrasing_ops: 4
  slug: cm-com-sip-account-thresholds-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Sip Accounts API from CM.com — 8 operation(s) for sip accounts.
  name: CM.com Sip Accounts API
  phrasing_intents:
  - id: getVoiceSipaccountsapiV1ByVoiceAccountGuidSipAccountsBySipAccountGuid
    intent: Get one SIP account
    question: What are the details of a single SIP account?
  - id: deleteVoiceSipaccountsapiV1ByVoiceAccountGuidSipAccountsBySipAccountGuid
    intent: Delete a SIP account
    question: How do I delete a SIP account?
  - id: getVoiceSipaccountsapiV1ByVoiceAccountGuidSipAccounts
    intent: List SIP accounts
    question: Which SIP accounts belong to my voice account?
  - id: postVoiceSipaccountsapiV1ByVoiceAccountGuidSipAccounts
    intent: Create a SIP account
    question: How do I create a new SIP account?
  - id: putVoiceSipaccountsapiV1ByVoiceAccountGuidSipAccountsBySipAccountGuidEnable
    intent: Enable a SIP account
    question: How do I reactivate a disabled SIP account?
  - id: putVoiceSipaccountsapiV1ByVoiceAccountGuidSipAccountsBySipAccountGuidDisable
    intent: Disable a SIP account
    question: How do I stop a SIP account from making or receiving calls?
  - id: deleteVoiceSipaccountsapiV1ByVoiceAccountGuidSipAccountsBySipAccountGuidPrison
    intent: Remove a SIP account from prison
    question: How do I lift the temporary ban on a SIP account?
  - id: putVoiceSipaccountsapiV1ByVoiceAccountGuidSipAccountsBySipAccountGuidDisplayname
    intent: Rename a SIP account
    question: How do I change the display name of a SIP account?
  phrasing_ops: 10
  slug: cm-com-sip-accounts-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Sip Config API from CM.com — 3 operation(s) for sip config.
  name: CM.com Sip Config API
  phrasing_intents:
  - id: getVoiceSipaccountsapiV1ByVoiceAccountGuidSipAccountsBySipAccountGuidConfig
    intent: Get a SIP account's configuration
    question: What are the call limits and caller ID settings on my SIP account?
  - id: putVoiceSipaccountsapiV1ByVoiceAccountGuidSipAccountsBySipAccountGuidConfig
    intent: Update a SIP account's configuration
    question: How do I set a call per second limit on a SIP account?
  - id: getVoiceSipaccountsapiV1ByVoiceAccountGuidSipAccountsBySipAccountGuidTrunks
    intent: List active SIP trunks for a SIP account
    question: Which SIP trunks are currently active for my SIP account?
  - id: getVoiceSipaccountsapiV1ByVoiceAccountGuidSipAccountsBySipAccountGuidPlatformdomains
    intent: List active platform domains for a SIP account
    question: What platform domains are active for my SIP account?
  phrasing_ops: 4
  slug: cm-com-sip-config-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Sip Endpoints API from CM.com — 1 operation(s) for sip endpoints.
  name: CM.com Sip Endpoints API
  phrasing_intents:
  - id: getVoiceSipaccountsapiV1ByVoiceAccountGuidSipAccountsBySipAccountGuidSipEndpoints
    intent: List SIP endpoints for a SIP account
    question: Which SIP endpoints are configured for a SIP account?
  - id: putVoiceSipaccountsapiV1ByVoiceAccountGuidSipAccountsBySipAccountGuidSipEndpoints
    intent: Replace all SIP endpoints on a SIP account
    question: How do I overwrite every SIP endpoint on a SIP account?
  phrasing_ops: 2
  slug: cm-com-sip-endpoints-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Status API from CM.com — 2 operation(s) for status.
  name: CM.com Status API
  phrasing_intents:
  - id: Status_GetStatus
    intent: Get the status of messaging channels
    question: Are my messaging channels up and responding?
  - id: Status_ProcessStatusReportsAsync
    intent: Process status reports for messages
    question: How do I send status reports for delivered messages?
  phrasing_ops: 2
  slug: cm-com-status-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Operations related to stores
  name: CM.com Stores API
  phrasing_intents:
  - id: listStores
    intent: List all stores
    question: Which stores does PayPlaza know about?
  phrasing_ops: 1
  slug: cm-com-stores-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Client-side structured log ingestion
  name: CM.com Structured Logging API
  phrasing_intents:
  - id: StructuredLoggingController_handleStructuredLog_v1.0
    intent: Submit structured log entries (v1.0)
    question: How do I send structured log entries to the v1.0 endpoint?
  - id: StructuredLoggingController_handleStructuredLog_v2.0
    intent: Send log entries to the structured logger
    question: How do I push structured log entries to the entrance logger?
  phrasing_ops: 2
  slug: cm-com-structured-logging-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Studio API from CM.com — 4 operation(s) for studio.
  name: CM.com Studio API
  phrasing_intents:
  - id: get_cultures
    intent: List cultures for an account
    question: Which cultures are available in my HALO account?
  - id: get_culture_by_code
    intent: Get a culture by code
    question: How do I look up a single culture by its code?
  - id: get_profiles
    intent: List profiles for an account
    question: What profiles exist in my account?
  - id: get_profile_by_id
    intent: Get a profile by ID
    question: How do I fetch one profile by its ID?
  phrasing_ops: 4
  slug: cm-com-studio-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Suppressions API from CM.com — 3 operation(s) for suppressions.
  name: CM.com Suppressions API
  phrasing_intents:
  - id: op_15
    intent: Add a manual suppression
    question: How do I manually suppress an email address so it never receives mail?
  - id: op_16
    intent: Search unsubscribes
    question: How do I find unsubscribes within a date range?
  - id: op_17
    intent: List suppression subscriptions
    question: Which email addresses are suppressed on my sender account?
  - id: op_18
    intent: Update a suppression
    question: How do I change the reason on an existing suppression?
  phrasing_ops: 4
  slug: cm-com-suppressions-api
- baseURL: http://api.cm.com
  baseurl_source: contract
  description: The Template API from CM.com — 5 operation(s) for template.
  name: CM.com Template API
  phrasing_intents:
  - id: Template_GetTemplatesAsync
    intent: List an account's email templates
    question: What email templates are available in my account?
  - id: Template_AddTemplateAsync
    intent: Create an email template
    question: How do I create a new email template with HTML and text bodies?
  - id: Template_GetTemplateAsync
    intent: Get an email template
    question: How do I fetch one email template by ID?
  - id: Template_UpdateTemplateAsync
    intent: Update an email template
    question: How do I change the HTML body of an existing email template?
  - id: Template_DeleteTemplateAsync
    intent: Delete an email template
    question: How do I delete an email template?
  - id: Template_GetDemoTemplatesAsync
    intent: List demo email templates
    question: What demo templates come with the email service?
  - id: list_templates
    intent: List all templates
    question: Which templates exist across all accounts?
  - id: create_template
    intent: Create a template
    question: How do I create a new template with invitees and fields?
  phrasing_ops: 11
  slug: cm-com-template-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The TenDlc API from CM.com — 9 operation(s) for tendlc.
  name: CM.com Ten Dlc API
  phrasing_intents:
  - id: TenDlc_GetTenDlcBrandsAsync
    intent: List brands on a 10DLC request
    question: Which brands are on my 10DLC request?
  - id: TenDlc_AddTenDlcBrandAsync
    intent: Add a brand to a 10DLC request
    question: How do I add a brand to a 10DLC request?
  - id: TenDlc_GetTenDlcBrandAsync
    intent: Get a brand on a 10DLC request
    question: What are the details of one brand on my 10DLC request?
  - id: TenDlc_CancelTenDlcBrandAsync
    intent: Cancel a brand on a 10DLC request
    question: How do I remove a brand from a 10DLC request?
  - id: TenDlc_GetTenDlcBrandFormInputAsync
    intent: Get a brand's 10DLC form input
    question: What form fields does a brand need before vetting?
  - id: TenDlc_AddTenDlcBrandFormInputAsync
    intent: Submit a brand's 10DLC form input
    question: How do I fill in the form fields for a brand on a 10DLC request?
  - id: TenDlc_GetTenDlcBrandVettingStatusAsync
    intent: Check a brand's 10DLC vetting status
    question: Has my brand been vetted yet?
  - id: TenDlc_GetTenDlcCampaignsAsync
    intent: List campaigns on a 10DLC request
    question: Which campaigns are on my 10DLC request?
  phrasing_ops: 15
  slug: cm-com-tendlc-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Operations related to terminals
  name: CM.com Terminals API
  phrasing_intents:
  - id: listTerminals
    intent: List payment terminals
    question: Which payment terminals are registered in PayPlaza?
  - id: getTerminal
    intent: Get a payment terminal
    question: What model and serial number does a specific terminal have?
  - id: getTerminalDayTotals
    intent: Get a terminal's day totals
    question: How much has a terminal rung up today?
  - id: listTerminalTransactions
    intent: List a terminal's transactions
    question: What transactions has a terminal processed?
  - id: createTerminalTransaction
    intent: Create a transaction on a terminal
    question: How do I push a new transaction onto a terminal?
  - id: getTerminalTransaction
    intent: Get a transaction on a terminal
    question: What is the status of a transaction on a terminal?
  - id: deleteTerminalTransaction
    intent: Abort a transaction on a terminal
    question: How do I cancel a transaction that hasn't been retrieved yet?
  phrasing_ops: 7
  slug: cm-com-terminals-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Ticket management and lookup
  name: CM.com Tickets API
  phrasing_intents:
  - id: TicketsController_create_v1.0
    intent: Create a ticket (v1.0)
    question: How do I create a ticket with a barcode and product for an event?
  - id: TicketsController_findAll_v1.0
    intent: List scanned tickets (v1.0)
    question: Which tickets were scanned at an event between two dates?
  - id: TicketsController_findOne_v1.0
    intent: Get a ticket (v1.0)
    question: What product and status does a single ticket have in v1.0?
  - id: TicketsController_patch_v1.0
    intent: Update a ticket (v1.0)
    question: How do I change the status of an existing ticket with v1.0?
  - id: TicketsController_remove_v1.0
    intent: Delete a ticket (v1.0)
    question: How do I delete a ticket by UUID with v1.0?
  - id: TicketsController_findOrder_v1.0
    intent: List tickets by order (v1.0)
    question: Which tickets were sold as part of one order?
  - id: TicketsController_create_v2.0
    intent: Create a scanned ticket
    question: Can I add a ticket that was scanned in, and what do I need?
  - id: TicketsController_findAll_v2.0
    intent: List scanned tickets
    question: Which tickets were scanned into my venue yesterday?
  phrasing_ops: 12
  slug: cm-com-tickets-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Transaction API from CM.com — 4 operation(s) for transaction.
  name: CM.com Transaction API
  phrasing_intents:
  - id: create_transaction
    intent: Start a transaction and get its URL
    question: How do I start a transaction and get the hosted URL for the end-user?
  - id: get_transaction
    intent: Get a transaction's status and collected data
    question: Has a transaction been completed and what data did the user provide?
  - id: postTransaction
    intent: Start an authentication or information request
    question: How do I start an authentication request for a user's name and date of birth?
  - id: get_status
    intent: Check whether a user returned from an authentication
    question: How do I confirm a user returned from the bank after an authentication?
  phrasing_ops: 4
  slug: cm-com-transaction-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Create or get transactions with identification tasks.
  name: CM.com Transactions API
  phrasing_intents:
  - id: create_transaction
    intent: Start an ID scan transaction
    question: How do I start an ID scan so a user can upload their passport?
  - id: list_transactions
    intent: List ID scan transactions
    question: Which ID scan transactions were created between two dates?
  - id: get_transaction
    intent: Get an ID scan transaction
    question: What is the current state of an ID scan transaction?
  - id: get_transaction_result
    intent: Get results of a completed ID scan
    question: Where do I get the face and document results after an ID scan completes?
  - id: get_transaction_report
    intent: Get an audit report for an ID scan
    question: Can I get a sealed audit report of an ID scan transaction?
  phrasing_ops: 5
  slug: cm-com-transactions-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Trials API from CM.com — 3 operation(s) for trials.
  name: CM.com Trials API
  phrasing_intents:
  - id: Trials_GetMessagingTrialStatusAsync
    intent: Check a messaging trial
    question: Is my messaging trial active?
  - id: Trials_GetMessagingTrialNumberWhitelistAsync
    intent: List trial whitelisted numbers
    question: Which phone numbers are whitelisted for my trial?
  - id: Trials_AddMessagingTrialWhitelistNumberAsync
    intent: Whitelist a trial number
    question: How do I add a number to my trial whitelist?
  - id: Trials_DeleteMessagingTrialWhitelistNumberAsync
    intent: Remove a trial whitelisted number
    question: How do I remove a number from my trial whitelist?
  phrasing_ops: 4
  slug: cm-com-trials-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Twitter API from CM.com — 5 operation(s) for twitter.
  name: CM.com Twitter API
  phrasing_intents:
  - id: Twitter_GetTwitterAccountsAsync
    intent: List Twitter accounts on a channel request
    question: Which Twitter accounts are connected to a channel request?
  - id: Twitter_AddTwitterAccountAsync
    intent: Add a Twitter account to a channel request
    question: How do I connect a Twitter account to a channel request?
  - id: Twitter_GetTwitterAccountAsync
    intent: Get a Twitter account on a channel request
    question: What are the details of one Twitter account on a channel request?
  - id: Twitter_DeleteAccountAsync
    intent: Remove a Twitter account from a channel request
    question: How do I disconnect a Twitter account from a channel request?
  - id: Twitter_GetTwitterAccountFormInputAsync
    intent: Get the form input for a Twitter account
    question: What form fields are needed to add a Twitter account?
  - id: Twitter_AddTwitterAccountFormInputAsync
    intent: Submit form input for a Twitter account
    question: How do I send the form input for a Twitter account on file?
  - id: Twitter_GetTwitterAccountAuthenticationUrlAsync
    intent: Get the Twitter OAuth authorization URL
    question: How do I start authorizing a Twitter account?
  - id: Twitter_VerifyTwitterAccountAsync
    intent: Verify a Twitter account after OAuth
    question: How do I finish authorizing a Twitter account with its OAuth tokens?
  phrasing_ops: 8
  slug: cm-com-twitter-api
- baseURL: http://api.cm.com
  baseurl_source: contract
  description: The Unsubscription API from CM.com — 2 operation(s) for unsubscription.
  name: CM.com Unsubscription API
  phrasing_intents:
  - id: Unsubscription_GetUnsubscriptionsAsync
    intent: List email unsubscriptions
    question: Which email addresses have unsubscribed from my bulk email list?
  - id: Unsubscription_AddUnsubscriptionAsync
    intent: Add an email to the unsubscription list
    question: How do I add an email address to the unsubscription list?
  - id: Unsubscription_DeleteUnsubscriptionAsync
    intent: Remove an unsubscription
    question: How do I undo an unsubscription for one email address?
  phrasing_ops: 3
  slug: cm-com-unsubscription-api
- baseURL: https://globalticket.com/webservices/scanapi
  baseurl_source: contract
  description: The UpdateReservation API from CM.com — 1 operation(s) for updatereservation.
  name: CM.com Update Reservation API
  phrasing_intents:
  - id: updatereservation
    intent: Update a reservation
    question: How do I change the date or time of a ticket in a reservation?
  phrasing_ops: 1
  slug: cm-com-updatereservation-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: File upload handling
  name: CM.com Uploads API
  phrasing_intents:
  - id: UploadController_importTicketsCsv_v1.0
    intent: Import tickets from a CSV file (v1.0)
    question: How do I bulk import tickets into an organisation using the v1.0 API?
  - id: UploadController_importTicketsCsv_v2.0
    intent: Import tickets from a CSV file
    question: How do I bulk-import ticket data into Live Entrance?
  phrasing_ops: 2
  slug: cm-com-uploads-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: User management and role assignment
  name: CM.com Users API
  phrasing_intents:
  - id: UsersController_createUser_v1.0
    intent: Create a user in v1.0
    question: How do I create a new user through the v1.0 API?
  - id: UsersController_patchUser_v1.0
    intent: Update a user in v1.0
    question: How do I change a user's name or email in v1.0?
  - id: UsersController_remove_v1.0
    intent: Delete a user from an entrance plan in v1.0
    question: How do I remove a user from an organisation and entrance plan in v1.0?
  - id: UsersController_patchUserClaims_v1.0
    intent: Update a user's claims in v1.0
    question: How do I give a user claims on an organisation in v1.0?
  - id: UsersController_getUser_v1.0
    intent: Get the authenticated user in v1.0
    question: Which user am I authenticated as in v1.0?
  - id: UsersController_createUser_v2.0
    intent: Create a user in v2.0
    question: How do I create a user through the v2.0 API?
  - id: UsersController_patchUser_v2.0
    intent: Update a user's details and password
    question: How do I reset a guest's password?
  - id: UsersController_remove_v2.0
    intent: Delete a user from an entrance plan
    question: How do I remove a guest from an entrance plan?
  phrasing_ops: 10
  slug: cm-com-users-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Utility endpoints for health checks and other functionalities.
  name: CM.com Utils API
  phrasing_intents:
  - id: headHealthCheck
    intent: Check the payments API health
    question: Is the payments gateway up and responding?
  - id: getCSELibrary
    intent: Get the client-side encryption library
    question: Where do I get the client-side encryption library for card details?
  phrasing_ops: 2
  slug: cm-com-utils-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Venue configuration
  name: CM.com Venues API
  phrasing_intents:
  - id: VenuesController_create_v1.0
    intent: Create a venue (v1.0)
    question: How do I add a new venue to an organisation with the v1.0 entrance API?
  - id: VenuesController_findAllByOrganisation_v1.0
    intent: List an organisation's venues (v1.0)
    question: Which entrances and venues does an organisation have in the v1.0 entrance API?
  - id: VenuesController_findOne_v1.0
    intent: Get a venue (v1.0)
    question: Can I fetch one venue by UUID in the v1.0 entrance API?
  - id: VenuesController_patch_v1.0
    intent: Update a venue (v1.0)
    question: Can I rename a venue or change its sections with the v1.0 entrance API?
  - id: VenuesController_remove_v1.0
    intent: Delete a venue (v1.0)
    question: How do I delete a venue from an organisation in v1.0?
  - id: VenuesController_findVenueEntrancePlans_v1.0
    intent: List a venue's entrance plans (v1.0)
    question: What entrance plans exist for a venue in the v1.0 entrance API?
  - id: VenuesController_removeSection_v1.0
    intent: Delete a venue section (v1.0)
    question: How do I remove a section from a venue in the v1.0 entrance API?
  - id: VenuesController_patchSection_v1.0
    intent: Update a venue section (v1.0)
    question: Can I rename a section of a venue in the v1.0 entrance API?
  phrasing_ops: 19
  slug: cm-com-venues-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The VerifiedSms API from CM.com — 3 operation(s) for verifiedsms.
  name: CM.com Verified Sms API
  phrasing_intents:
  - id: VerifiedSms_GetVSmsAccountAsync
    intent: Get the account created for a channel request
    question: Has my application for a verified SMS account been approved yet?
  - id: VerifiedSms_GetVSmsAccountFormInputAsync
    intent: Get the submitted form input for a channel request
    question: What did I originally submit on my application form for a verified SMS account?
  - id: VerifiedSms_AddVSmsAccountFormInputAsync
    intent: Submit form input for a verified SMS account
    question: How do I submit the account details for a verified SMS account?
  phrasing_ops: 3
  slug: cm-com-verifiedsms-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Retrieves system information
  name: CM.com Version API
  phrasing_intents:
  - id: getVersion
    intent: Get the PayPlaza system version
    question: Which version of the PayPlaza system is running?
  phrasing_ops: 1
  slug: cm-com-version-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Viber API from CM.com — 3 operation(s) for viber.
  name: CM.com Viber API
  phrasing_intents:
  - id: Viber_GetViberAccountAsync
    intent: Get a Viber account
    question: What is the status of my Viber account on a channel request?
  - id: Viber_AddViberAccountAsync
    intent: Add a Viber account
    question: How do I add a Viber account to a channel request?
  - id: Viber_GetViberAccountFormInputAsync
    intent: Get the Viber account form input
    question: What form input is needed to add a Viber account?
  - id: Viber_AddViberAccountFormInputAsync
    intent: Submit Viber account form input
    question: How do I submit the form input for a Viber account?
  phrasing_ops: 4
  slug: cm-com-viber-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Voice Accounts API from CM.com — 1 operation(s) for voice accounts.
  name: CM.com Voice Accounts API
  phrasing_intents:
  - id: postVoiceAccountsapiV1OrganizationByOrganizationId
    intent: Create Voice Accounts for reseller customers
    question: How do I bulk-create Voice Accounts for my reseller customers?
  phrasing_ops: 1
  slug: cm-com-voice-accounts-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Voices API from CM.com — 2 operation(s) for voices.
  name: CM.com Voices API
  phrasing_intents:
  - id: getVoiceTtsV1Voices
    intent: List text-to-speech voices
    question: Which text-to-speech voices are available for my app?
  - id: postVoiceTtsV1VoicesPreview
    intent: Preview a TTS voice
    question: How do I hear how a text-to-speech voice sounds before using it?
  phrasing_ops: 2
  slug: cm-com-voices-api
- baseURL: http://api.cm.com
  baseurl_source: contract
  description: The Webhook API from CM.com — 3 operation(s) for webhook.
  name: CM.com Webhook API
  phrasing_intents:
  - id: Webhook_GetWebhookAsync
    intent: Get the bulk email webhook
    question: What URL is my bulk email account's webhook set to?
  - id: Webhook_UpdateWebhookAsync
    intent: Set the bulk email webhook
    question: How do I change the URL my bulk email account receives webhooks at?
  - id: Webhook_DeleteWebhookAsync
    intent: Delete the bulk email webhook
    question: How do I remove the webhook from my bulk email account?
  - id: create_client_webhook
    intent: Add a webhook for a client
    question: How do I start receiving webhooks for a client?
  - id: list_client_webhooks
    intent: List a client's webhooks
    question: Which webhooks are configured for a client?
  - id: get_client_webhook
    intent: Get a client webhook
    question: What URL and events does a specific client webhook have?
  - id: replace_client_webhook
    intent: Update a client webhook
    question: How do I change the URL of an existing client webhook?
  - id: delete_client_webhook
    intent: Delete a client webhook
    question: How do I stop a client webhook from receiving events?
  phrasing_ops: 8
  slug: cm-com-webhook-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Events sent to your webhook URL when something happens in the lifetime of a dossier. Webhooks are subscribed to via the `Webhook` endpoints. More event types might be added in the future, so implement
  name: CM.com Webhook Events API
  slug: cm-com-webhook-events-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Webhooks API from CM.com — 5 operation(s) for webhooks.
  name: CM.com Webhooks API
  phrasing_intents:
  - id: op_12
    intent: Create a webhook for an account
    question: How do I register a webhook URL for an account?
  - id: op_13
    intent: List an account's webhooks
    question: Which webhooks are registered on an account?
  - id: op_14
    intent: Delete a webhook from an account
    question: How do I remove a webhook from an account?
  - id: create_webhook
    intent: Add a webhook URL
    question: How do I register a URL to receive webhook events?
  - id: list_webhooks
    intent: List all webhooks
    question: What webhooks are registered across all accounts?
  - id: get_webhook
    intent: Retrieve a webhook
    question: What URL and events does a specific webhook have?
  - id: replace_webhook
    intent: Update a webhook URL
    question: How do I change the URL a webhook posts to?
  - id: delete_webhook
    intent: Delete a webhook
    question: How do I stop a webhook from receiving events?
  phrasing_ops: 8
  slug: cm-com-webhooks-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The WhatsAppPartnerSolution API from CM.com — 3 operation(s) for whatsapppartnersolution.
  name: CM.com Whats App Partner Solution API
  phrasing_intents:
  - id: WhatsAppPartnerSolution_GetWhatsAppPartnerSolutionsAsync
    intent: List WhatsApp partner solutions for a channel request
    question: Which WhatsApp partner solutions exist for a channel request?
  - id: WhatsAppPartnerSolution_GetWhatsAppPartnerSolutionAsync
    intent: Get one WhatsApp partner solution
    question: What are the details of a specific WhatsApp partner solution?
  - id: WhatsAppPartnerSolution_GetWhatsAppPartnerSolutionBusinessAccountsAsync
    intent: List business accounts for a WhatsApp partner solution
    question: Which business accounts are linked to a WhatsApp partner solution?
  phrasing_ops: 3
  slug: cm-com-whatsapppartnersolution-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Workflows API from CM.com — 9 operation(s) for workflows.
  name: CM.com Workflows API
  phrasing_intents:
  - id: getProfileV10TenantsByTenantIdWorkflowsCount
    intent: Count a tenant's workflows
    question: How many workflows does a tenant have?
  - id: postProfileV10TenantsByTenantIdWorkflowsQuery
    intent: Search a tenant's workflows
    question: Which workflows does a tenant have enabled or disabled?
  - id: getProfileV10TenantsByTenantIdWorkflowsById
    intent: Get a workflow
    question: How do I read one workflow's steps and goal?
  - id: putProfileV10TenantsByTenantIdWorkflowsById
    intent: Replace a workflow
    question: How do I overwrite a workflow's steps and goal?
  - id: deleteProfileV10TenantsByTenantIdWorkflowsById
    intent: Delete a workflow
    question: How do I delete a workflow?
  - id: postProfileV10TenantsByTenantIdWorkflowsByIdCopy
    intent: Copy a workflow
    question: How do I duplicate a workflow?
  - id: postProfileV10TenantsByTenantIdWorkflowsByIdManual
    intent: Run a workflow manually
    question: How do I trigger a workflow manually?
  - id: putProfileV10TenantsByTenantIdWorkflowsByIdEnable
    intent: Enable a workflow
    question: How do I turn a workflow on?
  phrasing_ops: 11
  slug: cm-com-workflows-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: Apple Pay is a mobile payment and digital wallet service that allows customers to make secure, contactless payments in stores (using NFC), within iOS apps, and on the web.
  name: CM.com Apple Pay API
  phrasing_intents:
  - id: createApplePaySession
    intent: Initialize an Apple Pay session
    question: How do I set up Apple Pay on my checkout so shoppers can pay with Apple Pay?
  - id: startApplePaySession
    intent: Start an Apple Pay session
    question: How do I finalize an Apple Pay session after the shopper chooses a card?
  - id: getApplePaySession
    intent: Get an Apple Pay session
    question: What is the status of an Apple Pay session I initialized?
  - id: createApplePaySessionTransaction
    intent: Authorize an Apple Pay transaction
    question: How do I authorize a shopper's Apple Pay payment after they choose a card?
  - id: getApplePaySessionTransactions
    intent: List transactions in an Apple Pay session
    question: Which transactions were made in an Apple Pay session?
  - id: getApplePaySessionTransaction
    intent: Get one Apple Pay transaction
    question: What are the details of a single transaction in an Apple Pay session?
  - id: createApplePaySessionTransactionRefund
    intent: Refund an Apple Pay transaction
    question: How do I refund a shopper's Apple Pay payment?
  - id: getApplePaySessionTransactionRefunds
    intent: List refunds for an Apple Pay transaction
    question: Which refunds were issued for an Apple Pay transaction?
  phrasing_ops: 8
  slug: cm-com-apple-pay-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Event Types API from CM.com — 3 operation(s) for event types.
  name: CM.com Event Types API
  phrasing_intents:
  - id: getProfileV10TenantsByTenantIdEventtypes
    intent: List event types for a tenant
    question: Which event types are defined for my tenant?
  - id: postProfileV10TenantsByTenantIdEventtypes
    intent: Create an event type for a tenant
    question: How do I add a new event type to a tenant?
  - id: getProfileV10TenantsByTenantIdProfiletypesByProfileTypeIdEventtypes
    intent: List event types for a profile type
    question: What event types belong to a given profile type?
  - id: getProfileV10TenantsByTenantIdEventtypesByEventTypeId
    intent: Get an event type
    question: What properties does a specific event type have?
  - id: putProfileV10TenantsByTenantIdEventtypesByEventTypeId
    intent: Replace an event type
    question: How do I overwrite an event type's properties completely?
  - id: patchProfileV10TenantsByTenantIdEventtypesByEventTypeId
    intent: Update an event type
    question: Can I rename an existing event type without replacing it?
  - id: deleteProfileV10TenantsByTenantIdEventtypesByEventTypeId
    intent: Delete an event type
    question: How do I remove an event type from a tenant?
  phrasing_ops: 7
  slug: cm-com-event-types-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: PayPal is a widely used online payment system that allows customers to pay for goods and services using their PayPal account.
  name: CM.com Pay Pal API
  phrasing_intents:
  - id: createPayPalTransaction
    intent: Create a PayPal payment (v1)
    question: How do I start a PayPal payment with the v1 API?
  - id: getPayPalTransaction
    intent: Get a PayPal payment (v1)
    question: What is the status of a v1 PayPal transaction?
  - id: createPayPalRefund
    intent: Refund a PayPal payment (v1)
    question: How do I refund a v1 PayPal transaction?
  - id: getPayPalRefunds
    intent: List refunds on a PayPal payment (v1)
    question: Which refunds have been issued against a v1 PayPal transaction?
  - id: createPayPalV2Transaction
    intent: Create a PayPal payment (v2)
    question: How do I create a PayPal transaction with the v2 API?
  - id: getPayPalV2Transaction
    intent: Get a PayPal payment (v2)
    question: What is the status of a v2 PayPal transaction?
  - id: createPayPalV2Refund
    intent: Refund a PayPal payment (v2)
    question: How do I refund a v2 PayPal transaction?
  - id: getPayPalV2Refunds
    intent: List refunds on a PayPal payment (v2)
    question: Which refunds have been issued against a v2 PayPal transaction?
  phrasing_ops: 8
  slug: cm-com-pay-pal-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Phone Numbers API from CM.com — 5 operation(s) for phone numbers.
  name: CM.com Phone Numbers API
  phrasing_intents:
  - id: PhoneNumbers_GetPhoneNumbersAsync
    intent: List available phone numbers
    question: Which phone numbers are available for SMS or WhatsApp in a country?
  - id: PhoneNumbers_GetPhoneNumberAsync
    intent: Get a phone number
    question: What are the details of one phone number?
  - id: PhoneNumbers_CancelPhoneNumberAsync
    intent: Cancel a dedicated phone number
    question: How do I cancel a dedicated phone number I no longer need?
  - id: PhoneNumbers_GetNumberTypesAsync
    intent: List available phone number types
    question: What number types can I buy for SMS or WhatsApp in a country?
  - id: PhoneNumbers_GetPhoneNumberRequestsAsync
    intent: List phone number requests
    question: Which phone number requests are still pending?
  - id: PhoneNumbers_AddPhoneNumberRequestAsync
    intent: Request a dedicated phone number
    question: How do I request a dedicated phone number for SMS?
  - id: PhoneNumbers_GetPhoneNumberRequestAsync
    intent: Get a phone number request
    question: What is the status of a phone number request?
  phrasing_ops: 7
  slug: cm-com-phone-numbers-api
- baseURL: https://api.cm.com
  baseurl_source: declared
  description: The Whats App API from CM.com — 37 operation(s) for whats app.
  name: CM.com Whats App API
  phrasing_intents:
  - id: WhatsApp_GetBusinessAccountMarketingLiteApiEligibilityStatusAsync
    intent: Check a WhatsApp number's marketing API eligibility
    question: Is my WhatsApp number eligible for the Meta business marketing API?
  - id: WhatsApp_StartBusinessAccountMarketingLiteApiBusinessOnboardingAsync
    intent: Start marketing API onboarding for a WhatsApp number
    question: How do I begin marketing API onboarding for my WhatsApp number?
  - id: WhatsApp_GetBusinessAccountMarketingLiteApiNumberEligibilityStatusAsync
    intent: Check which WhatsApp numbers are eligible for marketing API
    question: Which phone numbers on my WhatsApp business account are eligible for the marketing API?
  - id: WhatsApp_StartBusinessAccountMarketingLiteApiEligibleNumberOnboardingAsync
    intent: Onboard an eligible WhatsApp number for marketing API
    question: Can I onboard an eligible WhatsApp number for the marketing API?
  - id: WhatsApp_ProcessEmbeddedSignUpSessionTokenAsync
    intent: Process an embedded WhatsApp sign-up session token
    question: How do I finish a WhatsApp sign-up using the session token from the embedded flow?
  - id: WhatsApp_ProcessEmbeddedSignUpSessionCodeAsync
    intent: Process an embedded WhatsApp sign-up session code
    question: How do I confirm a WhatsApp sign-up with the session code from the embedded flow?
  - id: WhatsApp_GetBusinessAccountAsync
    intent: Get a WhatsApp business account
    question: What details are stored for my WhatsApp business account?
  - id: WhatsApp_AddBusinessAccountAsync
    intent: Add a WhatsApp business account
    question: How do I connect a Facebook business account to WhatsApp?
  phrasing_ops: 50
  slug: cm-com-whats-app-api
artifact_total: 382
asyncapis:
- description: ''
  name: Cm Com Webhooks
  slug: cm-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/cm-com/plans/cm-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cm-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/cm-com/capabilities/cm-com-capability-edges.yml
  title: CM.com Business Capability Map
  type: CapabilityMap
  url: capabilities/cm-com-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/cm-com/scopes/cm-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cm-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/cm-com/well-known/cm-com-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cm-com-status-security.txt
- group: build
  href: https://artifacts.apis.io/cm-com/integrations/cm-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cm-com-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/cm-com/well-known/cm-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cm-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/cm-com/agentic-access/cm-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cm-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/cm-com/rules/cm-com-rules.yml
  title: ''
  type: Spectral
  url: rules/cm-com-rules.yml
- group: design
  href: https://artifacts.apis.io/cm-com/json-ld/cm-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cm-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/cm-com/vocabulary/cm-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cm-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cm-com/asyncapi/cm-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cm-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cm-com/data-model/cm-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cm-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/cm-com/conventions/cm-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cm-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/cm-com/conventions/cm-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cm-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://app.intigriti.com/programs/cmcom/cmcom/detail
- group: design
  href: https://artifacts.apis.io/cm-com/errors/cm-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cm-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cm-com/conformance/cm-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cm-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cm-com/llms/cm-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cm-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/cm-com/well-known/cm-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cm-com-security.txt
- group: auth
  href: https://artifacts.apis.io/cm-com/well-known/cm-com-releasenotes-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cm-com-releasenotes-security.txt
- group: auth
  href: https://artifacts.apis.io/cm-com/well-known/cm-com-login-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cm-com-login-security.txt
- group: auth
  href: https://artifacts.apis.io/cm-com/well-known/cm-com-jobs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cm-com-jobs-security.txt
- group: auth
  href: https://artifacts.apis.io/cm-com/well-known/cm-com-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cm-com-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/cm-com/well-known/cm-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cm-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/cm-com/well-known/cm-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cm-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cm-com/hosts/cm-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cm-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cm-com/vendors/cm-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cm-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cmdotcom
- group: docs
  title: ''
  type: APIReference
  url: https://developers.cm.com/messaging/reference/messages_sendmessage
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cm.com/conversational-ai/guides/getting-started
- group: auth
  href: https://artifacts.apis.io/cm-com/authentication/cm-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cm-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cm-com/security/cm-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cm-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cm-com/security/cm-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cm-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cm.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cm.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.cm.com/
- group: other
  title: ''
  type: APICatalog
  url: https://docs.cm.com/.well-known/api-catalog
- group: agent
  title: ''
  type: MCPServer
  url: https://docs.cm.com/mcp
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.cm.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.cm.com/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://releasenotes.cm.com/release-notes
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cm.com/
- group: start
  title: ''
  type: Login
  url: https://login.cm.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.cm.com/register/?product=other
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cm.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://www.cm.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cm.com/app/legal/cm-com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cm.com/app/legal/cm-com/terms-and-conditions/
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.cm.com/trust-center/
- group: company
  title: ''
  type: Newsroom
  url: https://www.cm.com/press/
- group: other
  href: https://artifacts.apis.io/cm-com/compliance/cm-com-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cm-com-compliance.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://cm.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.cm.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.cm.com/.well-known/agent-skills/index.json
created: '2026-10-13'
description: CM.com is a Dutch CPaaS and commerce company providing APIs for business messaging (SMS, WhatsApp, RCS, email), voice, payments, identity verification, electronic signing, live-event ticketing and customer engagement.
finops:
- has_sources: true
  method: derived
  name: CM.com Finops
  primary_unit: ''
  service_category: ''
  slug: cm-com-finops
  template: true
json_schemas:
- name: AnalyticsReportSubscription
  property_count: 12
  slug: cm-com-analytics-report-subscription
- name: Available Numbers
  property_count: 9
  slug: cm-com-api-available-numbers
- name: Company Profile
  property_count: 26
  slug: cm-com-api-company-profile
- name: Company Profile Status
  property_count: 2
  slug: cm-com-api-company-profile-status
- name: Conversation
  property_count: 26
  slug: cm-com-api-conversation
- name: Create Number Request
  property_count: 9
  slug: cm-com-api-create-number-request
- name: Create Porting Request
  property_count: 7
  slug: cm-com-api-create-porting-request
- name: Distribution Group
  property_count: 5
  slug: cm-com-api-distribution-group
- name: ApiDocumentMetadata
  property_count: 3
  slug: cm-com-api-document-metadata
- name: Endpoint
  property_count: 8
  slug: cm-com-api-endpoint
- name: Logical Account
  property_count: 2
  slug: cm-com-api-logical-account
- name: Phone Number Config Direct Forwarding
  property_count: 5
  slug: cm-com-api-phone-number-config-direct-forwarding
- name: Phone Number Config Flow Builder
  property_count: 4
  slug: cm-com-api-phone-number-config-flow-builder
- name: Phone Number Config Halo
  property_count: 5
  slug: cm-com-api-phone-number-config-halo
- name: Phone Number Config Notification
  property_count: 9
  slug: cm-com-api-phone-number-config-notification
- name: Phone Number Config Sip
  property_count: 6
  slug: cm-com-api-phone-number-config-sip
- name: Phone Number Range
  property_count: 8
  slug: cm-com-api-phone-number-range
- name: Phone Number
  property_count: 13
  slug: cm-com-api-phone-number
- name: Platform Domain
  property_count: 2
  slug: cm-com-api-platform-domain
- name: Porting Request Order
  property_count: 9
  slug: cm-com-api-porting-request-order
- name: Required Field Validation Result
  property_count: 3
  slug: cm-com-api-required-field-validation-result
- name: Restriction
  property_count: 4
  slug: cm-com-api-restriction
- name: Sip Account
  property_count: 8
  slug: cm-com-api-sip-account
- name: Sip Account Threshold Rule
  property_count: 8
  slug: cm-com-api-sip-account-threshold-rule
- name: Sip Config
  property_count: 10
  slug: cm-com-api-sip-config
- name: Sip Endpoint
  property_count: 7
  slug: cm-com-api-sip-endpoint
- name: Street Number And Postal Code Validation Request
  property_count: 3
  slug: cm-com-api-street-number-and-postal-code-validation-request
- name: Street Number And Postal Code Validation Result
  property_count: 1
  slug: cm-com-api-street-number-and-postal-code-validation-result
- name: Trunk
  property_count: 5
  slug: cm-com-api-trunk
- name: ApiTtsPreviewRequest
  property_count: 5
  slug: cm-com-api-tts-preview-request
- name: Tts Voice
  property_count: 5
  slug: cm-com-api-tts-voice
- name: Update Company Profile
  property_count: 14
  slug: cm-com-api-update-company-profile
- name: Uploaded Document
  property_count: 2
  slug: cm-com-api-uploaded-document
- name: Voice Account
  property_count: 8
  slug: cm-com-api-voice-account
- name: Archive
  property_count: 7
  slug: cm-com-archive
- name: AuthorizeGooglePayTransaction
  property_count: 4
  slug: cm-com-authorize-google-pay-transaction
- name: Branding
  property_count: 6
  slug: cm-com-branding
- name: Call Queued Event
  property_count: 8
  slug: cm-com-call-queued-event
- name: CardPaymentV2
  property_count: 9
  slug: cm-com-card-payment-v2
- name: CheckoutPayments
  property_count: 1
  slug: cm-com-checkout-payments
- name: ClientCreate
  property_count: 8
  slug: cm-com-client-create
- name: Client
  property_count: 7
  slug: cm-com-client
- name: CM.Data.Core.Profiles.Api.Models.ApiProfileExport
  property_count: 4
  slug: cm-com-cm-data-core-profiles-api-models-api-profile-export
- name: CM.Data.Core.Profiles.Api.Models.ApiProfile
  property_count: 6
  slug: cm-com-cm-data-core-profiles-api-models-api-profile
- name: CM.Data.Core.Profiles.Api.Models.ApiProfileTypeProperty
  property_count: 12
  slug: cm-com-cm-data-core-profiles-api-models-api-profile-type-property
- name: CM.Data.Core.Profiles.Api.Models.ApiSegment
  property_count: 7
  slug: cm-com-cm-data-core-profiles-api-models-api-segment
- name: CM.Data.Core.Workflows.Api.Models.ApiWorkflowSearchFilter
  property_count: 5
  slug: cm-com-cm-data-core-workflows-api-models-api-workflow-search-filter
- name: CM.Data.Core.Workflows.Api.Models.Workflows.ApiWorkflow
  property_count: 13
  slug: cm-com-cm-data-core-workflows-api-models-workflows-api-workflow
- name: CM.Email.EmailValidation.Api.Models.ApiEmailAddressValidation
  property_count: 3
  slug: cm-com-cm-email-email-validation-api-models-api-email-address-validation
- name: CM.Platform.Channels.Models.ApiSettings.ApiMTRecipientCountryFilterConfigurationResponse
  property_count: 3
  slug: cm-com-cm-platform-channels-models-api-settings-api-mtrecipient-country-filter-configuration-response
- name: CM.Platform.Channels.Models.ApiSettings.ApiRateLimitingConfigurationResponse
  property_count: 2
  slug: cm-com-cm-platform-channels-models-api-settings-api-rate-limiting-configuration-response
- name: CM.Platform.Channels.Models.ApiSettings.ApiSmssAccountHttp
  property_count: 11
  slug: cm-com-cm-platform-channels-models-api-settings-api-smss-account-http
- name: CM.Platform.Channels.Models.ApiSettings.ApiSmssAccountSmpp
  property_count: 20
  slug: cm-com-cm-platform-channels-models-api-settings-api-smss-account-smpp
- name: CM.Platform.Channels.Models.ApiSettings.ApiStatusReportsConfigurationResponse
  property_count: 9
  slug: cm-com-cm-platform-channels-models-api-settings-api-status-reports-configuration-response
- name: CM.Platform.Channels.Models.ChannelTypes.Abc.ApiAbcAccount
  property_count: 9
  slug: cm-com-cm-platform-channels-models-channel-types-abc-api-abc-account
- name: CM.Platform.Channels.Models.ChannelTypes.Facebook.ApiFacebookAccount
  property_count: 7
  slug: cm-com-cm-platform-channels-models-channel-types-facebook-api-facebook-account
- name: CM.Platform.Channels.Models.ChannelTypes.Facebook.ApiFacebookConnectionBase
  property_count: 14
  slug: cm-com-cm-platform-channels-models-channel-types-facebook-api-facebook-connection-base
- name: CM.Platform.Channels.Models.ChannelTypes.Facebook.ApiFacebookConnection
  property_count: 18
  slug: cm-com-cm-platform-channels-models-channel-types-facebook-api-facebook-connection
- name: CM.Platform.Channels.Models.ChannelTypes.GooglesBusinessMessages.ApiGooglesBusinessMessagesAgent
  property_count: 23
  slug: cm-com-cm-platform-channels-models-channel-types-googles-business-messages-api-googles-business-messages-agent
- name: CM.Platform.Channels.Models.ChannelTypes.Instagram.ApiInstagramAccount
  property_count: 7
  slug: cm-com-cm-platform-channels-models-channel-types-instagram-api-instagram-account
- name: CM.Platform.Channels.Models.ChannelTypes.Instagram.ApiInstagramConnectionBase
  property_count: 15
  slug: cm-com-cm-platform-channels-models-channel-types-instagram-api-instagram-connection-base
- name: CM.Platform.Channels.Models.ChannelTypes.Instagram.ApiInstagramConnection
  property_count: 19
  slug: cm-com-cm-platform-channels-models-channel-types-instagram-api-instagram-connection
- name: CM.Platform.Channels.Models.ChannelTypes.MobilePush.ApiMobilePushApplication
  property_count: 22
  slug: cm-com-cm-platform-channels-models-channel-types-mobile-push-api-mobile-push-application
- name: CM.Platform.Channels.Models.ChannelTypes.WhatsApp.ApiWhatsAppProfile
  property_count: 23
  slug: cm-com-cm-platform-channels-models-channel-types-whats-app-api-whats-app-profile
- name: CM.Platform.Channels.Models.ChannelTypes.WhatsApp.ApiWhatsAppTemplateBaseResponse
  property_count: 24
  slug: cm-com-cm-platform-channels-models-channel-types-whats-app-api-whats-app-template-base-response
- name: CM.Platform.Channels.Models.ChannelTypes.WhatsApp.ApiWhatsAppTemplateLanguageResponse
  property_count: 24
  slug: cm-com-cm-platform-channels-models-channel-types-whats-app-api-whats-app-template-language-response
- name: CM.Platform.Channels.Models.ChannelTypes.WhatsApp.ApiWhatsAppTemplateResponse
  property_count: 29
  slug: cm-com-cm-platform-channels-models-channel-types-whats-app-api-whats-app-template-response
- name: CM.Platform.Channels.Models.Channels.ChannelConfiguration.ApiChannelConfigurationResponse
  property_count: 4
  slug: cm-com-cm-platform-channels-models-channels-channel-configuration-api-channel-configuration-response
- name: CM.Platform.Channels.Models.Channels.ChannelConfiguration.ApiChannelConfigurations
  property_count: 2
  slug: cm-com-cm-platform-channels-models-channels-channel-configuration-api-channel-configurations
- name: CM.Platform.Channels.Models.Channels.ChannelConfiguration.ApiChannelEmailConfigurationResponse
  property_count: 5
  slug: cm-com-cm-platform-channels-models-channels-channel-configuration-api-channel-email-configuration-response
- name: CM.Platform.Channels.Models.Channels.ChannelConfiguration.ApiChannelEventWebHookConfigurationResponse
  property_count: 5
  slug: cm-com-cm-platform-channels-models-channels-channel-configuration-api-channel-event-web-hook-configuration-response
- name: CM.Platform.Channels.Models.Channels.ChannelConfiguration.ApiChannelMessagingLogConfigurationResponse
  property_count: 4
  slug: cm-com-cm-platform-channels-models-channels-channel-configuration-api-channel-messaging-log-configuration-response
- name: CM.Platform.Channels.Models.Channels.ChannelConfiguration.ApiChannelWebHookConfigurationResponse
  property_count: 5
  slug: cm-com-cm-platform-channels-models-channels-channel-configuration-api-channel-web-hook-configuration-response
- name: CM.Platform.Channels.Models.EventLogging.ApiBusinessMessagingEntityEvent
  property_count: 8
  slug: cm-com-cm-platform-channels-models-event-logging-api-business-messaging-entity-event
- name: CM.Platform.Channels.Models.RequestForms.ApiChannelRequestFormInputResponse
  property_count: 5
  slug: cm-com-cm-platform-channels-models-request-forms-api-channel-request-form-input-response
- name: CM.Platform.Messages.Models.ApiMessageChannel
  property_count: 8
  slug: cm-com-cm-platform-messages-models-api-message-channel
- name: CM.Platform.Messages.Models.ApiMessageCost
  property_count: 13
  slug: cm-com-cm-platform-messages-models-api-message-cost
- name: CM.Platform.Messages.Models.ApiMessagePreview
  property_count: 10
  slug: cm-com-cm-platform-messages-models-api-message-preview
- name: CM.Platform.Messages.Models.ApiMessageResponse
  property_count: 24
  slug: cm-com-cm-platform-messages-models-api-message-response
- name: CM.Platform.Messages.Models.ApiRecipient
  property_count: 5
  slug: cm-com-cm-platform-messages-models-api-recipient
- name: CM.Platform.Messages.Models.ApiStatusReport
  property_count: 22
  slug: cm-com-cm-platform-messages-models-api-status-report
- name: CM.Tooling.BulkEmail.Api.Models.ApiCampaign
  property_count: 24
  slug: cm-com-cm-tooling-bulk-email-api-models-api-campaign
- name: CM.Tooling.BulkEmail.Api.Models.ApiCampaignTag
  property_count: 9
  slug: cm-com-cm-tooling-bulk-email-api-models-api-campaign-tag
- name: CM.Tooling.BulkEmail.Api.Models.ApiFromAddress
  property_count: 10
  slug: cm-com-cm-tooling-bulk-email-api-models-api-from-address
- name: CM.Tooling.BulkEmail.Api.Models.ApiFromDomain
  property_count: 11
  slug: cm-com-cm-tooling-bulk-email-api-models-api-from-domain
- name: CM.Tooling.BulkEmail.Api.Models.ApiMail
  property_count: 13
  slug: cm-com-cm-tooling-bulk-email-api-models-api-mail
- name: CM.Tooling.BulkEmail.Api.Models.ApiMailing
  property_count: 17
  slug: cm-com-cm-tooling-bulk-email-api-models-api-mailing
- name: CM.Tooling.BulkEmail.Api.Models.ApiSingleMail
  property_count: 20
  slug: cm-com-cm-tooling-bulk-email-api-models-api-single-mail
- name: CM.Tooling.BulkEmail.Api.Models.ApiTemplate
  property_count: 15
  slug: cm-com-cm-tooling-bulk-email-api-models-api-template
- name: Config
  property_count: 1
  slug: cm-com-config
- name: Configuration_ConfigResponse
  property_count: 3
  slug: cm-com-configuration-config-response
- name: Configuration_DnsRecordGetResponse
  property_count: 4
  slug: cm-com-configuration-dns-record-get-response
- name: Configuration_DomainConfigIEnumerableControllerResponse
  property_count: 4
  slug: cm-com-configuration-domain-config-ienumerable-controller-response
- name: Configuration_DomainConfigPostDto
  property_count: 4
  slug: cm-com-configuration-domain-config-post-dto
- name: Configuration_DomainConfigResponse
  property_count: 4
  slug: cm-com-configuration-domain-config-response
- name: Configuration_DomainValidityResponse
  property_count: 4
  slug: cm-com-configuration-domain-validity-response
- name: Configuration_EmailAlertDto
  property_count: 4
  slug: cm-com-configuration-email-alert-dto
- name: Configuration_EmailAlertListControllerResponse
  property_count: 4
  slug: cm-com-configuration-email-alert-list-controller-response
- name: Configuration_EmailInboundWebhookControllerResponse
  property_count: 4
  slug: cm-com-configuration-email-inbound-webhook-controller-response
- name: Configuration_EmailInboundWebhookRequest
  property_count: 4
  slug: cm-com-configuration-email-inbound-webhook-request
- name: Configuration_EmailInboundWebhookUpdateRequest
  property_count: 6
  slug: cm-com-configuration-email-inbound-webhook-update-request
- name: Configuration_Int32ControllerResponse
  property_count: 4
  slug: cm-com-configuration-int32-controller-response
- name: Configuration_MultiDomainConfigResponse
  property_count: 4
  slug: cm-com-configuration-multi-domain-config-response
- name: ConnectCustom
  property_count: 4
  slug: cm-com-connect-custom
- name: Constraint
  property_count: 3
  slug: cm-com-constraint
- name: ConversationItem
  property_count: 0
  slug: cm-com-conversation-item
- name: Conversation
  property_count: 25
  slug: cm-com-conversation
- name: ConversationsResponse
  property_count: 8
  slug: cm-com-conversations-response
- name: CreateAnalyticsReportSubscriptionDto
  property_count: 7
  slug: cm-com-create-analytics-report-subscription-dto
- name: CreateAPIKeyRequest
  property_count: 2
  slug: cm-com-create-apikey-request
- name: CreateAPIKeyResponse
  property_count: 3
  slug: cm-com-create-apikey-response
- name: CreateCheckout-2
  property_count: 17
  slug: cm-com-create-checkout-2
- name: CreateCheckout
  property_count: 12
  slug: cm-com-create-checkout
- name: CreateConstraintDto
  property_count: 2
  slug: cm-com-create-constraint-dto
- name: CreateDossier
  property_count: 20
  slug: cm-com-create-dossier
- name: CreateFeedbackScoreRequest
  property_count: 7
  slug: cm-com-create-feedback-score-request
- name: CreateFilterPresetDto
  property_count: 3
  slug: cm-com-create-filter-preset-dto
- name: Create OTP (Email)
  property_count: 6
  slug: cm-com-create-otp-email
- name: Create OTP (Push)
  property_count: 7
  slug: cm-com-create-otp-push
- name: Create OTP (Voice)
  property_count: 11
  slug: cm-com-create-otp-voice
- name: Create OTP (WhatsApp)
  property_count: 7
  slug: cm-com-create-otp-whats-app
- name: CreateRuleDto
  property_count: 21
  slug: cm-com-create-rule-dto
- name: CreateTemplate
  property_count: 5
  slug: cm-com-create-template
- name: CreateTicketDto
  property_count: 23
  slug: cm-com-create-ticket-dto
- name: CreateTransactionRequest
  property_count: 4
  slug: cm-com-create-transaction-request
- name: CreateTransactionResponse
  property_count: 2
  slug: cm-com-create-transaction-response
- name: CreateTransaction
  property_count: 12
  slug: cm-com-create-transaction
- name: CultureView
  property_count: 2
  slug: cm-com-culture-view
- name: DeleteImportsDto
  property_count: 1
  slug: cm-com-delete-imports-dto
- name: ArrayOfCountries
  property_count: 0
  slug: cm-com-directory-response
- name: event.CreateEventRequest
  property_count: 19
  slug: cm-com-event-create-event-request
- name: FeedbackScoreResponse
  property_count: 8
  slug: cm-com-feedback-score-response
- name: File
  property_count: 6
  slug: cm-com-file
- name: FileUpload
  property_count: 1
  slug: cm-com-file-upload
- name: FilterPreset
  property_count: 4
  slug: cm-com-filter-preset
- name: Filtered Conversations
  property_count: 2
  slug: cm-com-filtered-conversations
- name: Flow Builder Instruction
  property_count: 10
  slug: cm-com-flow-builder-instruction
- name: Gateway_GatewayRequest
  property_count: 14
  slug: cm-com-gateway-gateway-request
- name: Generate request
  property_count: 9
  slug: cm-com-generate-request
- name: Generate response
  property_count: 3
  slug: cm-com-generate-response
- name: GetAPIKeyResponse
  property_count: 4
  slug: cm-com-get-apikey-response
- name: handler.createDiscountResponse
  property_count: 11
  slug: cm-com-handler-create-discount-response
- name: handler.productResponse
  property_count: 20
  slug: cm-com-handler-product-response
- name: handler.viewCustomerProductResponse
  property_count: 23
  slug: cm-com-handler-view-customer-product-response
- name: handler.viewEventResponse
  property_count: 22
  slug: cm-com-handler-view-event-response
- name: handler.viewOrderResponse
  property_count: 17
  slug: cm-com-handler-view-order-response
- name: HandoverInput
  property_count: 0
  slug: cm-com-handover-input
- name: Health Response
  property_count: 3
  slug: cm-com-health-response
- name: IdealQRTransaction
  property_count: 15
  slug: cm-com-ideal-qrtransaction
- name: IdealTransaction
  property_count: 20
  slug: cm-com-ideal-transaction
- name: Identification
  property_count: 3
  slug: cm-com-identification-result
- name: IdentityMatchMatchResponse
  property_count: 7
  slug: cm-com-identity-match-match-response
- name: IdentityMatchRequest
  property_count: 9
  slug: cm-com-identity-match-request
- name: IdentityMatchScoreResponse
  property_count: 7
  slug: cm-com-identity-match-score-response
- name: Import
  property_count: 9
  slug: cm-com-import
- name: In3Payment
  property_count: 5
  slug: cm-com-in3-payment
- name: Invite
  property_count: 10
  slug: cm-com-invite
- name: LoginDto
  property_count: 4
  slug: cm-com-login-dto
- name: LoginOrganisationEntrancePlanDto
  property_count: 2
  slug: cm-com-login-organisation-entrance-plan-dto
- name: Merchant information
  property_count: 5
  slug: cm-com-merchant-response
- name: MetricsData
  property_count: 5
  slug: cm-com-metrics-data
- name: NewTransaction
  property_count: 4
  slug: cm-com-new-transaction
- name: NoContentResult
  property_count: 1
  slug: cm-com-no-content-result
- name: Notification Instruction
  property_count: 15
  slug: cm-com-notification-instruction
- name: NumberCheckRequest
  property_count: 2
  slug: cm-com-number-check-request
- name: NumberCheckResponse
  property_count: 13
  slug: cm-com-number-check-response
- name: NumberVerifyRequest
  property_count: 2
  slug: cm-com-number-verify-request
- name: NumberVerifyResponse
  property_count: 3
  slug: cm-com-number-verify-response
- name: OtpInstruction
  property_count: 21
  slug: cm-com-otp-instruction
- name: OTP Response
  property_count: 5
  slug: cm-com-otp-response
- name: OTP Verification Request
  property_count: 1
  slug: cm-com-otp-verify
- name: PageDto
  property_count: 2
  slug: cm-com-page-dto
- name: Venue
  property_count: 3
  slug: cm-com-partner-api-venue
- name: ProfileView
  property_count: 3
  slug: cm-com-profile-view
- name: ReassignRequest
  property_count: 9
  slug: cm-com-reassign-request
- name: Refund
  property_count: 2
  slug: cm-com-refund
- name: Request Dtmf Instruction
  property_count: 21
  slug: cm-com-request-dtmf-instruction
- name: RivertyTransaction
  property_count: 17
  slug: cm-com-riverty-transaction
- name: RuleDto
  property_count: 22
  slug: cm-com-rule-dto
- name: Rule
  property_count: 22
  slug: cm-com-rule
- name: Seal a Document
  property_count: 2
  slug: cm-com-seal-document
- name: SimSwapRequest
  property_count: 2
  slug: cm-com-sim-swap-request
- name: StatusRequest
  property_count: 3
  slug: cm-com-status-request
- name: The results of the information requested.
  property_count: 5
  slug: cm-com-status-response
- name: Store
  property_count: 3
  slug: cm-com-store
- name: Suppression_EmailUnsubscribeFilters
  property_count: 5
  slug: cm-com-suppression-email-unsubscribe-filters
- name: Suppression_UnsubscribeRequestDto
  property_count: 4
  slug: cm-com-suppression-unsubscribe-request-dto
- name: Template
  property_count: 8
  slug: cm-com-template
- name: Ticket
  property_count: 24
  slug: cm-com-ticket
- name: TransactionDetail
  property_count: 6
  slug: cm-com-transaction-detail
- name: TransactionPage
  property_count: 3
  slug: cm-com-transaction-page
- name: Transaction request
  property_count: 3
  slug: cm-com-transaction-request
- name: Transaction response
  property_count: 3
  slug: cm-com-transaction-response
- name: TransactionResult
  property_count: 3
  slug: cm-com-transaction-result
- name: Transaction
  property_count: 16
  slug: cm-com-transaction
- name: UpdateAnalyticsReportSubscriptionDto
  property_count: 8
  slug: cm-com-update-analytics-report-subscription-dto
- name: UpdateConstraintDto
  property_count: 2
  slug: cm-com-update-constraint-dto
- name: UpdateFilterPresetDto
  property_count: 3
  slug: cm-com-update-filter-preset-dto
- name: UpdateRuleDto
  property_count: 21
  slug: cm-com-update-rule-dto
- name: UserDto
  property_count: 7
  slug: cm-com-user-dto
- name: UserUsernameDto
  property_count: 1
  slug: cm-com-user-username-dto
- name: Verify request
  property_count: 2
  slug: cm-com-verify-request
- name: Verify response
  property_count: 1
  slug: cm-com-verify-response
- name: Webhook
  property_count: 6
  slug: cm-com-webhook
jsonld:
- class_count: 120
  name: Cm Com Context
  property_count: 253
  slug: cm-com-context
layout: provider
mcp_servers:
- description: ''
  name: CM.com MCP Server
  slug: mcp
modified: '2026-10-13'
name: CM.com
nav: Providers
network: true
overview: 'CM.com publishes 52 API contracts, indexed on the [APIs.io](https://apis.io/) network as 167 APIs, including Add Contact API, Analytics API, Analytics - Filter Presets API, and 164 more. Tagged areas include Company, CPaaS, Messaging, SMS, and Voice.


  The CM.com catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  CM.com''s developer surface includes API reference, getting-started guide, authentication, documentation, engineering blog, changelog, signup flow, and 47 more developer resources.'
plans:
- name: CM.com Plans Pricing
  plan_count: 0
  slug: cm-com-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: CM.com API Rules
  rule_count: 12
  severity_counts:
    error: 3
    hint: 0
    info: 6
    warn: 3
  slug: cm-com-rules
scopes:
- name: CM.com Scopes
  scope_count: 0
  slug: cm-com-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 60.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.99
      facet: regulatory
      mean: 20.4
      score: 40.3
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 55.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.06
  coverage:
    artifact_dirs: 35
    catalog_earned: 63.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 73.4
    developer_ergonomics: 52.8
    discoverability: 88.3
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 80.7
      derived: 0
      marker_coverage: 16.2
      total: 167
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 40.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/cm-com/cm-com-2026-11-03T124623.png
security:
- kind: authentication
  name: CM.com Authentication
  slug: cm-com-authentication
  summary_line: apiKey/http/oauth2 · 10 schemes
- kind: domain-security
  name: CM.com Domain Security
  slug: cm-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: CM.com Vulnerability Disclosure
  slug: cm-com-vulnerability-disclosure
  summary_line: Intigriti · security.txt · contact published
slug: cm-com
tags:
- Company
- CPaaS
- Messaging
- SMS
- Voice
- Payments
- Verification
- Ticketing
website: https://www.cm.com
---
