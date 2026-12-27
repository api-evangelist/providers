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
  - scopes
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Official remote Model Context Protocol server exposing 54 tools over the Gameball merchant/dashboard surface — customer lookup and points adjustment, tag management, earning configuration and custom e
  name: Gameball MCP Server
  slug: gameball-mcp-server
- baseURL: https://api.gameball.co/api/v4.0
  baseurl_source: declared
  description: The Gameball API API from Gameball — 0 operation(s) for gameball api.
  name: Gameball API
  slug: gameball-gameball-api-api
- baseURL: https://api.gameball.co/api/v4.0
  baseurl_source: declared
  description: The Integrations API from Gameball — 62 operation(s) for integrations.
  name: Gameball Integrations API
  phrasing_intents:
  - id: postApiV1IntegrationsAction
    intent: Send an event to Gameball
    question: How do I send events from my system to Gameball?
  - id: postApiV1IntegrationsEvent
    intent: Send an event to Gameball
    question: How do I send a point-gain or point-loss action to Gameball from my server?
  - id: postApiV1IntegrationsActionReward
    intent: Reward a player for an action
    question: How do I give a player a reward for completing an action?
  - id: postApiV1IntegrationsTransactionReward
    intent: Reward points for a transaction
    question: How do I give a player points for a purchase?
  - id: postApiV1IntegrationsTransactionRedeem
    intent: Redeem points for a transaction
    question: How do I redeem a player's points for a purchase?
  - id: postApiV1IntegrationsTransactionCancel
    intent: Cancel a transaction
    question: How do I cancel a transaction that was sent to Gameball?
  - id: postApiV1IntegrationsTransactionHold
    intent: Hold a transaction
    question: How do I put a hold on a player's points transaction?
  - id: postApiV1IntegrationsTransactionIgnoreHold
    intent: Ignore a hold on a transaction
    question: Can I release a transaction hold without validating the hold reference?
  phrasing_ops: 20
  slug: gameball-integrations-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The Actions API from Gameball — 2 operation(s) for actions.
  name: Gameball Actions API
  phrasing_intents:
  - id: getApiV1ActionsEvents
    intent: List player action events
    question: What actions have been recorded for a player in Gameball?
  - id: getApiV1ActionsSkippedActions
    intent: List skipped actions
    question: Which actions were skipped for a player?
  phrasing_ops: 2
  slug: gameball-actions-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The Ai API from Gameball — 21 operation(s) for ai.
  name: Gameball AI API
  phrasing_intents:
  - id: getApiV1AiRecentCampaigns
    intent: List recent AI-generated campaigns
    question: What campaigns has the AI generated recently?
  - id: getApiV1AiCreditsCheck
    intent: Check credits before an AI action
    question: Do I have enough AI credits for a given action?
  - id: postApiV1AiAsk
    intent: Ask the AI a question
    question: Can I ask the AI to explain a loyalty insight?
  - id: getApiV1AiTiersInsights
    intent: Get AI insights on tier performance
    question: How is each loyalty tier performing according to the AI?
  - id: getApiV1AiStoreInsights
    intent: Get AI insights for the store
    question: What does the AI say about my store's performance?
  - id: postApiV1AiOpportunitiesGenerate
    intent: Generate AI opportunities for the store
    question: Can the AI generate new business opportunities for my store?
  - id: postApiV1AiOpportunitiesGenerateFromMutation
    intent: Generate opportunities from a store mutation
    question: Can the AI generate opportunities based on a recent store change?
  - id: getApiV1AiOpportunitiesByJobIdInsights
    intent: Get insights for an AI opportunity job
    question: What insights did the AI produce for a particular opportunity job?
  phrasing_ops: 21
  slug: gameball-ai-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The Alerts API from Gameball — 5 operation(s) for alerts.
  name: Gameball Alerts API
  phrasing_intents:
  - id: getApiV1Alerts
    intent: List alerts
    question: What alerts are waiting for my attention?
  - id: getApiV1AlertsById
    intent: Get an alert
    question: What does a specific alert say?
  - id: postApiV1AlertsByIdAcknowledge
    intent: Acknowledge an alert
    question: How do I mark an alert as acknowledged?
  - id: postApiV1AlertsByIdApprove
    intent: Approve an alert
    question: How do I approve an alert and run its proposed action?
  - id: postApiV1AlertsByIdReject
    intent: Reject an alert
    question: How do I reject an alert and give a reason?
  phrasing_ops: 5
  slug: gameball-alerts-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The Analytics API from Gameball — 54 operation(s) for analytics.
  name: Gameball Analytics API
  phrasing_intents:
  - id: getApiV1AnalyticsChallengeCompletionOvertime
    intent: Chart challenge completion over time
    question: How has completion of a challenge changed day by day?
  - id: getApiV1AnalyticsQuizParticipationOvertime
    intent: Chart quiz participation over time
    question: How many players took a quiz each day?
  - id: getApiV1AnalyticsCalendarCampaignTopEngagingCampaigns
    intent: Rank top campaigns by engagement
    question: Which calendar campaigns engaged players most?
  - id: getApiV1AnalyticsCalendarCampaignTopEngagingCustomers
    intent: Rank top players by engagement
    question: Who are the most engaged players on a calendar campaign?
  - id: getApiV1AnalyticsCalendarCampaignChildrenStatistics
    intent: Get children's engagement statistics
    question: What are the engagement statistics for children on a calendar campaign?
  - id: getApiV1AnalyticsActionStreakSteps
    intent: Chart action streak steps over time
    question: How do players progress through action streak steps?
  - id: getApiV1AnalyticsTaskCompletionDistribution
    intent: Chart task completion distribution
    question: How are tasks distributed by completion rate?
  - id: getApiV1AnalyticsCustomersByTasksCompleted
    intent: Rank players by tasks completed
    question: Who has completed the most tasks?
  phrasing_ops: 54
  slug: gameball-analytics-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The Audience API from Gameball — 4 operation(s) for audience.
  name: Gameball Audience API
  phrasing_intents:
  - id: postApiV1AudienceCount
    intent: Estimate an audience's size
    question: How many customers would a new campaign reach before I create it?
  - id: getApiV1AudienceCount
    intent: Count audiences matching a filter
    question: How many audiences match a given filter?
  - id: getApiV1AudienceById
    intent: Get an audience by ID
    question: What are the details of one audience?
  - id: deleteApiV1AudienceById
    intent: Delete an audience
    question: How do I delete an audience?
  - id: getApiV1Audience
    intent: List audiences
    question: Which audiences do I have?
  - id: postApiV1Audience
    intent: Create an audience
    question: How do I create a new audience?
  - id: putApiV1Audience
    intent: Replace an audience
    question: How do I overwrite an entire audience definition?
  - id: getApiV1AudiencePaged
    intent: List audiences in pages
    question: Can I page through my audiences?
  phrasing_ops: 8
  slug: gameball-audience-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The Audit API from Gameball — 2 operation(s) for audit.
  name: Gameball Audit API
  phrasing_intents:
  - id: postApiV1AuditPerformanceRun
    intent: Run a performance audit
    question: How do I audit the performance of my API calls?
  - id: postApiV1AuditRelevanceRun
    intent: Run a relevance audit
    question: How do I audit whether my API responses are relevant?
  phrasing_ops: 2
  slug: gameball-audit-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The AuditRuns API from Gameball — 6 operation(s) for auditruns.
  name: Gameball Audit Runs API
  phrasing_intents:
  - id: getApiV1AuditRuns
    intent: List audit run history
    question: What audit runs have been run against my account?
  - id: getApiV1AuditRunsByIdDetails
    intent: Get full details of an audit run
    question: What mutations did a specific audit run make?
  - id: getApiV1AuditRunsLatest
    intent: Get the latest audit run status
    question: Is there a current audit run in progress?
  - id: postApiV1AuditRunsTrigger
    intent: Trigger a full audit pipeline
    question: How do I kick off a full relevance and performance audit?
  - id: getApiV1AuditRunsStatusByJobId
    intent: Poll an audit job's status
    question: Has my triggered audit job finished?
  - id: getApiV1AuditRunsEntityStatus
    intent: Get audit status for tactics and opportunities
    question: Which of my tactics and opportunities are failing audit?
  phrasing_ops: 6
  slug: gameball-auditruns-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The AwsMarketplace API from Gameball — 3 operation(s) for awsmarketplace.
  name: Gameball Aws Marketplace API
  phrasing_intents:
  - id: postV1AwsMarketplaceFulfillment
    intent: Fulfill an AWS Marketplace purchase
    question: What does the buyer see immediately after buying my product on AWS Marketplace?
  - id: postV1AwsMarketplaceRegistration
    intent: Complete signup from an AWS Marketplace buyer
    question: How do I finish a buyer's signup that came from AWS Marketplace?
  - id: postV1AwsMarketplaceEvents
    intent: Handle AWS Marketplace lifecycle events
    question: Where does AWS Marketplace send lifecycle notifications like upgrades?
  phrasing_ops: 3
  slug: gameball-awsmarketplace-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The Billing API from Gameball — 10 operation(s) for billing.
  name: Gameball Billing API
  phrasing_intents:
  - id: getApiV1BillingPaymentMethods
    intent: List payment methods on the account
    question: Which payment methods are saved on my account?
  - id: getApiV1BillingDefaultPayment
    intent: Get the default payment method
    question: Which payment method is charged by default?
  - id: getApiV1BillingAttachCoupon
    intent: Attach a coupon to the account
    question: How do I apply a promo code to my account?
  - id: putApiV1BillingDeattachCoupon
    intent: Remove the coupon from the account
    question: How do I remove a coupon from my account?
  - id: getApiV1BillingCustomerInvoices
    intent: List a customer's invoices
    question: What invoices have been issued to a customer?
  - id: deleteApiV1BillingDeletePayment
    intent: Delete a saved payment method
    question: How do I remove a saved card from my account?
  - id: getApiV1BillingStripeSession
    intent: Get a Stripe checkout session URL
    question: How do I get a Stripe checkout link for a pricing plan?
  - id: getApiV1BillingCurrentSubscription
    intent: Get the current subscription
    question: What subscription is my account on right now?
  phrasing_ops: 10
  slug: gameball-billing-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The Bots API from Gameball — 58 operation(s) for bots.
  name: Gameball Bots API
  phrasing_intents:
  - id: getApiV1BotsBotSettings
    intent: Get the client's bot settings
    question: What bot settings does my client have configured?
  - id: postApiV1BotsBotSettings
    intent: Get bot settings with messages for a player
    question: Can I get the bot settings along with messages for a player?
  - id: getApiV1BotsNotificationsByPlayerId
    intent: Get a player's notifications
    question: What notifications has a player received?
  - id: getApiV1BotsFamilyByFamilyIdMembers
    intent: List a family's members
    question: Who are the members of a family?
  - id: postApiV1BotsFamilyLink
    intent: Link a family member
    question: How do I link a family member to a player?
  - id: getApiV1BotsPlayerInfo
    intent: Get a player's info by identifier
    question: What info is stored for a player by email or mobile?
  - id: postApiV1BotsPlayerInfo
    intent: Create or update a player's info
    question: How do I create a player record with their unique ID?
  - id: getApiV1BotsPlayerInfoReferralCode
    intent: Get a player by referral code
    question: Which player signed up using a given referral code?
  phrasing_ops: 61
  slug: gameball-bots-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The BotsZ API from Gameball — 32 operation(s) for botsz.
  name: Gameball Bots Z API
  phrasing_intents:
  - id: getV1BotsZBotSettings
    intent: Get the BotsZ chatbot settings
    question: What settings are configured for the BotsZ bot?
  - id: postV1BotsZBotSettings
    intent: Get BotSettings with messages for a player
    question: How do I get BotSettings messages for a player through BotsZ?
  - id: getV1Bots2BotSettings
    intent: Get the client's bot settings
    question: What bot settings has the client configured in Gameball Bots Z?
  - id: postV1Bots2BotSettings
    intent: Set bots2 chatbot settings and send messages
    question: How do I configure a player's bots2 settings and send them a welcome message?
  - id: postV1BotsZStreak
    intent: Achieve a daily streak challenge
    question: How do I record a player's daily streak achievement?
  - id: postV1Bots2Streak
    intent: Complete a player's daily streak challenge
    question: How do I mark a player's daily streak challenge as achieved in Bots Z?
  - id: getV1BotsZNotificationsByPlayerId
    intent: Get a player's notifications
    question: How do I get the notifications for a player using the BotsZ endpoint?
  - id: getV1Bots2NotificationsByPlayerId
    intent: Get a player's notifications
    question: How do I get the notifications for a player using the bots2 endpoint?
  phrasing_ops: 36
  slug: gameball-botsz-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The ChallengeROI API from Gameball — 2 operation(s) for challengeroi.
  name: Gameball Challenge ROI API
  phrasing_intents:
  - id: getApiV1ChallengesByChallengeIdRoi
    intent: Get a challenge's return-on-investment summary
    question: What is the return on investment for a specific challenge?
  - id: getApiV1ChallengesByChallengeIdRoiOrders
    intent: List the attributed orders of a challenge
    question: Which orders were attributed to a challenge?
  phrasing_ops: 2
  slug: gameball-challengeroi-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The Challenges API from Gameball — 34 operation(s) for challenges.
  name: Gameball Challenges API
  phrasing_intents:
  - id: getApiV1ChallengesView
    intent: List challenges with view model fields
    question: Can I get a slim challenge list with only the fields I need?
  - id: getApiV1ChallengesView2
    intent: List challenges with view2 fields
    question: Can I get challenges using the view2 field set?
  - id: getApiV1ChallengesCampaignsView
    intent: List challenges campaigns
    question: Can I list challenges that are campaigns?
  - id: getApiV1ChallengesCampaignDetailsById
    intent: Get a challenge campaign's details
    question: Can I see the daily breakdown of a challenge campaign?
  - id: getApiV1ChallengesByIdAchievements
    intent: List a challenge's achievements
    question: Can I see the achievements unlocked in a challenge?
  - id: getApiV1ChallengesByIdAchievementsExport
    intent: Export a challenge's achievements
    question: Can I export the achievements of a challenge?
  - id: getApiV1ChallengesByIdSurveySubmissionsByStatusId
    intent: Get one respondent's survey answers
    question: Can I see a single respondent's full survey answers?
  - id: getApiV1ChallengesByIdWorldCupLeaderboard
    intent: Get a challenge's World Cup leaderboard
    question: Can I see the top players in a World Cup prediction challenge?
  phrasing_ops: 38
  slug: gameball-challenges-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The Client API from Gameball — 43 operation(s) for client.
  name: Gameball Client API
  phrasing_intents:
  - id: postV1ClientShopify
    intent: Create a Shopify store
    question: How do I create a new Shopify store?
  - id: getV1ClientShopify
    intent: Get a Shopify store's info
    question: How do I get the store info for a Shopify shop?
  - id: putV1ClientShopify
    intent: Replace a Shopify store's info
    question: How do I update the info of a Shopify store?
  - id: postV1ClientShopifyLogin
    intent: Create a Shopify login
    question: How do I create a login for a Shopify store?
  - id: postV1ClientRegistration
    intent: Create a client registration
    question: How do I register a new client?
  - id: postV1ClientRegistrationv2
    intent: Create a client registration (v2)
    question: How do I create a client registration with the v2 endpoint?
  - id: postV1ClientValidateClient
    intent: Validate a client
    question: How do I check whether a client name and email are valid?
  - id: putV1ClientShopInfo
    intent: Replace a client's shop info
    question: How do I update a client's shop info?
  phrasing_ops: 49
  slug: gameball-client-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The ClientBotSettings API from Gameball — 13 operation(s) for clientbotsettings.
  name: Gameball Client Bot Settings API
  phrasing_intents:
  - id: getApiV1ClientBotSettings
    intent: Get the client bot settings
    question: What colors and settings does my client bot use?
  - id: putApiV1ClientBotSettings
    intent: Update the client bot settings
    question: How do I change the colors and settings of my client bot?
  - id: postApiV1ClientBotSettings
    intent: Create the client bot settings
    question: How do I create the client bot settings for a new client?
  - id: getApiV1ClientBotSettingsPreview
    intent: Preview the client bot settings
    question: Can I preview how the client bot will look before saving?
  - id: putApiV1ClientBotSettingsStyle
    intent: Update the client bot style
    question: How do I change the colors and theme of the client bot?
  - id: putApiV1ClientBotSettingsGeneral
    intent: Update the client bot general settings
    question: How do I turn on the referral program for my client bot?
  - id: putApiV1ClientBotSettingsGuest
    intent: Update the client bot guest settings
    question: How do I customize the welcome message for guests?
  - id: getApiV1ClientBotSettingsWithOrders
    intent: List client bot settings with orders
    question: Which challenges in the client bot have orders?
  phrasing_ops: 16
  slug: gameball-clientbotsettings-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The ClientCurrencies API from Gameball — 3 operation(s) for clientcurrencies.
  name: Gameball Client Currencies API
  phrasing_intents:
  - id: getApiV1ClientCurrencies
    intent: Get the workspace's multi-currency settings
    question: Which currencies are enabled for my workspace?
  - id: postApiV1ClientCurrencies
    intent: Add a currency with its rate
    question: How do I add a new currency with its exchange rate?
  - id: putApiV1ClientCurrencies
    intent: Replace the workspace's multi-currency list
    question: How do I set the full list of additional currencies at once?
  - id: putApiV1ClientCurrenciesToggle
    intent: Turn multi-currency on or off
    question: How do I turn multi-currency on for my workspace?
  - id: putApiV1ClientCurrenciesByCurrencyCode
    intent: Update an existing currency's rate
    question: How do I change the rate of a currency I already configured?
  - id: deleteApiV1ClientCurrenciesByCurrencyCode
    intent: Remove a currency
    question: How do I remove a currency from my workspace?
  phrasing_ops: 6
  slug: gameball-clientcurrencies-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The ClientGeneralSettings API from Gameball — 17 operation(s) for clientgeneralsettings.
  name: Gameball Client General Settings API
  phrasing_intents:
  - id: getApiV1ClientGeneralSettings
    intent: Get the client's general settings
    question: What general settings are configured for my client?
  - id: putApiV1ClientGeneralSettings
    intent: Replace my client general settings
    question: How do I update my client's general settings like levels method and fraud detection?
  - id: postApiV1ClientGeneralSettings
    intent: Create the client's general settings
    question: How do I set up the client's general settings for the first time?
  - id: getApiV1ClientGeneralSettingsTimeZone
    intent: Get the client's time zone
    question: Which time zone is the client's program running in?
  - id: putApiV1ClientGeneralSettingsLevelsMethod
    intent: Replace the client's level method
    question: How do I change the client's level method?
  - id: getApiV1ClientGeneralSettingsLevelsMethod
    intent: Get the client's level method
    question: What level method is the client using?
  - id: putApiV1ClientGeneralSettingsLevelsRefundedOrders
    intent: Toggle refunded orders in level calculations
    question: How do I make refunded orders count or not count toward customer levels?
  - id: putApiV1ClientGeneralSettingsLevelExpiryType
    intent: Replace the client's level expiry type
    question: How do I change the client's level expiry type?
  phrasing_ops: 27
  slug: gameball-clientgeneralsettings-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The ClientPointsSettings API from Gameball — 17 operation(s) for clientpointssettings.
  name: Gameball Client Points Settings API
  phrasing_intents:
  - id: getApiV1ClientPointsSettings
    intent: Get the client points settings
    question: What points settings are configured for my client?
  - id: postApiV1ClientPointsSettings
    intent: Create a client points settings rule
    question: How do I create a new points rule for my loyalty program?
  - id: putApiV1ClientPointsSettings
    intent: Replace global client points settings
    question: How do I set the factor that determines how many points a customer earns per dollar spent?
  - id: deleteApiV1ClientPointsSettings
    intent: Delete client points settings by rule name
    question: How do I delete all client points settings matching a rule name?
  - id: deleteApiV1ClientPointsSettingsMerchantByMerchantId
    intent: Delete a merchant's points settings
    question: How do I remove points settings for one merchant?
  - id: deleteApiV1ClientPointsSettingsById
    intent: Delete a client points settings rule
    question: How do I delete one client points settings rule?
  - id: getApiV1ClientPointsSettingsById
    intent: Get a client points settings rule
    question: What does one client points settings rule contain?
  - id: getApiV1ClientPointsSettingsProducts
    intent: List products eligible for points
    question: Which products earn points for my client?
  phrasing_ops: 21
  slug: gameball-clientpointssettings-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The ClientWalletPassSettings API from Gameball — 6 operation(s) for clientwalletpasssettings.
  name: Gameball Client Wallet Pass Settings API
  phrasing_intents:
  - id: getApiV1ClientWalletPassSettings
    intent: Get Apple Wallet pass settings
    question: How do I see the Apple Wallet pass configuration for my client?
  - id: putApiV1ClientWalletPassSettings
    intent: Save Apple Wallet pass settings
    question: How do I save the Apple Wallet pass configuration for my client?
  - id: postApiV1ClientWalletPassSettingsBroadcast
    intent: Broadcast a message to Apple Wallet passes
    question: How do I push a message to every Apple Wallet pass at once?
  - id: postApiV1ClientWalletPassSettingsRefresh
    intent: Re-issue all Apple Wallet passes
    question: How do I silently re-issue every Apple Wallet pass?
  - id: getApiV1ClientWalletPassSettingsGoogle
    intent: Get Google Wallet configuration
    question: How do I see the Google Wallet configuration for my client?
  - id: putApiV1ClientWalletPassSettingsGoogle
    intent: Save Google Wallet configuration
    question: How do I save the Google Wallet configuration for my client?
  - id: postApiV1ClientWalletPassSettingsGoogleBroadcast
    intent: Send a Google Wallet message to loyalty objects
    question: How do I send a header and body message to every Google Wallet loyalty object?
  - id: postApiV1ClientWalletPassSettingsGoogleRefresh
    intent: Re-apply Google Wallet loyalty class
    question: How do I re-apply the Google Wallet loyalty class to every loyalty object?
  phrasing_ops: 8
  slug: gameball-clientwalletpasssettings-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The ClientWebhooks API from Gameball — 1 operation(s) for clientwebhooks.
  name: Gameball Client Webhooks API
  phrasing_intents:
  - id: getApiV1ClientWebhooksLogs
    intent: Export failed webhook delivery logs
    question: Which webhook deliveries failed in the dashboard?
  phrasing_ops: 1
  slug: gameball-clientwebhooks-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The Common API from Gameball — 9 operation(s) for common.
  name: Gameball Common API
  phrasing_intents:
  - id: postApiV1CommonImage
    intent: Upload an image for the form
    question: How do I upload an image from a form to the common image endpoint?
  - id: deleteApiV1CommonImage
    intent: Delete an uploaded image
    question: How do I delete an image from the common image endpoint?
  - id: postApiV1CommonInAppMedia
    intent: Upload in-app media for campaigns
    question: How do I upload media for in-app campaigns so it gets stored on S3?
  - id: postApiV1CommonFile
    intent: Upload a file from a form
    question: How do I upload a file from a form to the common file endpoint?
  - id: getApiV1CommonIcons
    intent: List icons in a folder
    question: Which icons are stored in a particular folder?
  - id: getApiV1CommonSegmentIdentify
    intent: Get the segment identify endpoint
    question: What does the segment identify endpoint return?
  - id: getApiV1CommonJobStatus
    intent: Check the common job status
    question: What is the status of the common job queue?
  - id: getApiV1CommonFilesByFileName
    intent: Get a common file by name
    question: How do I retrieve a file by its name from the common files endpoint?
  phrasing_ops: 10
  slug: gameball-common-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The Currencies API from Gameball — 1 operation(s) for currencies.
  name: Gameball Currencies API
  phrasing_intents:
  - id: getApiV1LookupCurrencies
    intent: List currencies and their details
    question: Which currencies and their details are available in Gameball?
  phrasing_ops: 1
  slug: gameball-currencies-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The DataWarehouseIntegrationJobs API from Gameball — 1 operation(s) for datawarehouseintegrationjobs.
  name: Gameball Data Warehouse Integration Jobs API
  phrasing_intents:
  - id: getApiV1DataWarehouseIntegrationJobs
    intent: List data warehouse integration jobs
    question: Which data warehouse integration jobs have run?
  phrasing_ops: 1
  slug: gameball-datawarehouseintegrationjobs-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The DiscountCodes API from Gameball — 11 operation(s) for discountcodes.
  name: Gameball Discount Codes API
  phrasing_intents:
  - id: deleteApiV1DiscountCodesPregeneratedByCouponCodeId
    intent: Delete a pregenerated coupon code
    question: How do I delete a pregenerated coupon code by its coupon code ID?
  - id: putApiV1DiscountCodesByCouponCodeIdActivation
    intent: Activate or deactivate a pregenerated coupon code
    question: How do I activate a pregenerated coupon code so it can be used?
  - id: getApiV1DiscountCodesExport
    intent: Export pregenerated coupon codes (legacy V1)
    question: Can I export all pregenerated coupon codes to a file with the older V1 export?
  - id: getApiV1DiscountCodesExportV2
    intent: Export pregenerated coupon codes to S3 (V2)
    question: Can I export pregenerated coupon codes in a single Redshift UNLOAD to S3?
  - id: getApiV1DiscountCodesPregenerated
    intent: List pregenerated coupon codes
    question: Which pregenerated coupon codes have been issued for a player?
  - id: getApiV1DiscountCodesPregeneratedSummary
    intent: Count a player's pregenerated codes by state
    question: How many of a player's pregenerated codes are still available versus used?
  - id: postApiV1DiscountCodesPregeneratedRows
    intent: Resolve a page of pregenerated coupon rows
    question: How does the coupon engine resolve a page of pregenerated coupon rows?
  - id: getApiV1DiscountCodesById
    intent: Get a discount code
    question: What are the details of a specific discount code?
  phrasing_ops: 14
  slug: gameball-discountcodes-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The FamilyWallet API from Gameball — 3 operation(s) for familywallet.
  name: Gameball Family Wallet API
  phrasing_intents:
  - id: putApiV1FamilyWalletActivation
    intent: Activate or deactivate the family wallet program
    question: How do I turn the family wallet program on or off?
  - id: putApiV1FamilyWalletByIdParent
    intent: Change a family's parent
    question: How do I make a different player the parent of a family?
  - id: getApiV1FamilyWalletByPlayerId
    intent: Get a family's members and details
    question: Who are the members of a family and what are their details?
  phrasing_ops: 3
  slug: gameball-familywallet-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The FamilyWalletLanding API from Gameball — 2 operation(s) for familywalletlanding.
  name: Gameball Family Wallet Landing API
  phrasing_intents:
  - id: getV1FamilyWalletInfo
    intent: Get family wallet info for the landing page
    question: How do I load the family wallet landing page for a player?
  - id: postV1FamilyWalletJoin
    intent: Join a family wallet from an invitation
    question: How does a player accept a family wallet invitation?
  phrasing_ops: 2
  slug: gameball-familywalletlanding-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The FraudScores API from Gameball — 3 operation(s) for fraudscores.
  name: Gameball Fraud Scores API
  phrasing_intents:
  - id: getApiV1FraudScoresView
    intent: List flagged transactions
    question: Which of my transactions were flagged as fraud?
  - id: getApiV1FraudScoresSummary
    intent: Summarize flagged and high-risk transactions
    question: How many transactions were flagged or high-risk?
  - id: getApiV1FraudScoresNotificationSettings
    intent: Get fraud score notification settings
    question: Which fraud score notifications does my app receive?
  - id: putApiV1FraudScoresNotificationSettings
    intent: Update fraud notification preferences
    question: Can I stop getting fraud alerts per transaction?
  phrasing_ops: 4
  slug: gameball-fraudscores-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The Home API from Gameball — 13 operation(s) for home.
  name: Gameball Home API
  phrasing_intents:
  - id: getApiV1HomeInfo
    intent: Get the home page info
    question: What does the home page of the API return?
  - id: getApiV1HomeClientLimits
    intent: Get my client limits
    question: What are my client limits?
  - id: getApiV1HomeInitDashboard
    intent: Load the home dashboard
    question: How do I load the home dashboard?
  - id: getApiV1HomeClientUsageLimit
    intent: Get my client usage limit
    question: How much have I used of my client usage limit?
  - id: getApiV1HomeClientMrcHistory
    intent: Get my MRC history
    question: What is my MRC history?
  - id: getApiV1HomeShopifyBranding
    intent: Get Shopify branding
    question: What Shopify branding is set up?
  - id: getApiV1HomeGenerateWidgetColor
    intent: Generate a widget color
    question: Can I generate a widget color?
  - id: getApiV1HomeTestDdEvent
    intent: Send a Datadog test event
    question: Can I send a test event to Datadog?
  phrasing_ops: 13
  slug: gameball-home-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The Internal API from Gameball — 92 operation(s) for internal.
  name: Gameball Internal API
  phrasing_intents:
  - id: postInternalV1InitializeClientDefaulData
    intent: Initialize a client with default data
    question: How do I seed a new client with default data?
  - id: postInternalV1InitializeClientCriticalData
    intent: Initialize a client with critical data
    question: How do I set up a client's critical data like API keys and plan?
  - id: postInternalV1InitializeSubscription
    intent: Create a client subscription
    question: How do I create a subscription for a new client?
  - id: postInternalV1Subscription
    intent: Create a client subscription via the subscription endpoint
    question: How do I create a client subscription using the /internal/v1/subscription endpoint?
  - id: postInternalV1ImportDataToClient
    intent: Import data into a client
    question: How do I import data into a client's account?
  - id: postInternalV1ExtractClientData
    intent: Extract data from a client
    question: How do I extract a client's data?
  - id: getInternalV1SupportedLanguages
    intent: List supported languages for a client
    question: Which languages are supported for a client?
  - id: getInternalV1ClientWidgetKeys
    intent: Get a client's widget keys
    question: Where do I find the widget keys for a client?
  phrasing_ops: 94
  slug: gameball-internal-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The InternalAI API from Gameball — 1 operation(s) for internalai.
  name: Gameball Internal AI API
  phrasing_intents:
  - id: getInternalV1AiSeedChallengeTemplates
    intent: List AI seed challenge templates
    question: What seed templates does the AI use to generate challenges?
  phrasing_ops: 1
  slug: gameball-internalai-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The InternalLoyaltyAnalyzer API from Gameball — 2 operation(s) for internalloyaltyanalyzer.
  name: Gameball Internal Loyalty Analyzer API
  phrasing_intents:
  - id: postInternalV1LoyaltyAnalyzerTriggerByClientId
    intent: Run the full loyalty analyzer pipeline
    question: How do I kick off the relevance, performance and resolution analysis for a client?
  - id: getInternalV1LoyaltyAnalyzerDebugRelevanceByClientIdByOpportunityId
    intent: Debug one loyalty opportunity's relevance
    question: How do I check the relevance score for a single loyalty opportunity?
  phrasing_ops: 2
  slug: gameball-internalloyaltyanalyzer-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The Levels API from Gameball — 10 operation(s) for levels.
  name: Gameball Levels API
  phrasing_intents:
  - id: getApiV1LevelsView
    intent: List levels with a view model
    question: Can I get a minimal view of all levels?
  - id: getApiV1LevelsByIdPlayers
    intent: List players on a level
    question: Which players are on a particular level?
  - id: getApiV1LevelsByIdChallenges
    intent: List challenges on a level
    question: What challenges are part of a given level?
  - id: postApiV1Levels
    intent: Create a level
    question: How do I add a new level to the loyalty program?
  - id: putApiV1Levels
    intent: Update a level
    question: Can I change the points reward on an existing level?
  - id: getApiV1Levels
    intent: List levels
    question: What levels exist in the loyalty program?
  - id: deleteApiV1LevelsById
    intent: Delete a level
    question: How do I remove a level from the program?
  - id: getApiV1LevelsById
    intent: Get a level by ID
    question: What are the details of one level?
  phrasing_ops: 13
  slug: gameball-levels-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The LookupFile API from Gameball — 1 operation(s) for lookupfile.
  name: Gameball Lookup File API
  phrasing_intents:
  - id: getApiV1LookupFileLookupFileChallenges
    intent: Look up challenge codes for a tag
    question: Can I get the challenge codes for a specific tag?
  phrasing_ops: 1
  slug: gameball-lookupfile-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The Media API from Gameball — 1 operation(s) for media.
  name: Gameball Media API
  phrasing_intents:
  - id: getApiV1Media
    intent: List uploaded media
    question: What images and videos has my client uploaded to Gameball?
  - id: deleteApiV1Media
    intent: Delete an uploaded media file
    question: How do I remove a media file my client uploaded?
  phrasing_ops: 2
  slug: gameball-media-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The Mutations API from Gameball — 6 operation(s) for mutations.
  name: Gameball Mutations API
  phrasing_intents:
  - id: getApiV1Mutations
    intent: List pending mutation proposals
    question: Which changes are waiting on my approval?
  - id: getApiV1MutationsById
    intent: Get a mutation proposal
    question: What does a specific mutation proposal contain?
  - id: postApiV1MutationsByIdApprove
    intent: Approve a mutation proposal
    question: How do I apply a change proposal I've approved?
  - id: postApiV1MutationsByIdReject
    intent: Reject a mutation proposal
    question: Can I turn down a change proposal?
  - id: postApiV1MutationsByIdRevise
    intent: Request a revision of a mutation proposal
    question: Can I ask for a change proposal to be revised?
  - id: getApiV1MutationsRegenerationByJobIdStatus
    intent: Check a mutation regeneration job
    question: Has my mutation regeneration job finished?
  phrasing_ops: 6
  slug: gameball-mutations-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The Ops API from Gameball — 3 operation(s) for ops.
  name: Gameball Ops API
  phrasing_intents:
  - id: postOpsV1AwsMarketplaceReportUsage
    intent: Report an AWS Marketplace usage record
    question: How do I bill a buyer for usage I sold through AWS Marketplace?
  - id: postOpsV1PublishMessage
    intent: Publish a MassTransit message
    question: Can I send a message to the internal messaging bus by its DTO type name?
  - id: postOpsV1InvalidateL1Cache
    intent: Invalidate the FusionCache L1 cache
    question: How do I clear cached entries from the in-memory FusionCache?
  phrasing_ops: 3
  slug: gameball-ops-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The OrderCalculation API from Gameball — 1 operation(s) for ordercalculation.
  name: Gameball Order Calculation API
  phrasing_intents:
  - id: postApiV1OrderCalculationRecalculateOrders
    intent: Recalculate order totals
    question: How do I recalculate the totals for a batch of orders?
  phrasing_ops: 1
  slug: gameball-ordercalculation-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The Plans API from Gameball — 1 operation(s) for plans.
  name: Gameball Plans API
  phrasing_intents:
  - id: getApiV1PlansFeatures
    intent: List the features of all plans
    question: What features does each of my loyalty plans include?
  phrasing_ops: 1
  slug: gameball-plans-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The Players API from Gameball — 45 operation(s) for players.
  name: Gameball Players API
  phrasing_intents:
  - id: getApiV1PlayersView
    intent: List players using the v1 view
    question: How do I list all players with minimal data from the v1 player view?
  - id: getApiV1PlayersView2
    intent: List players using the v2 player view
    question: How do I list players with the v2 player view?
  - id: getApiV1PlayersView3
    intent: List players using the v3 player view
    question: How do I list players with the v3 player view?
  - id: getApiV1PlayersViewOr
    intent: Search players with the v4 player view
    question: How do I search players with the v4 player view?
  - id: getApiV1PlayersView5Or
    intent: Search players with the v5 player view
    question: How do I search players with the v5 player view?
  - id: getApiV1PlayersByIdDetails
    intent: Get a player's profile details
    question: How do I get a player's profile details by their ID?
  - id: getApiV1PlayersByIdLevelDetails
    intent: Get a player's level progression
    question: How do I see a player's current and next level?
  - id: getApiV1PlayersByIdReferrals
    intent: List a player's referred friends
    question: Who has a given player referred?
  phrasing_ops: 48
  slug: gameball-players-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The PlayersActivityLog API from Gameball — 5 operation(s) for playersactivitylog.
  name: Gameball Players Activity Log API
  phrasing_intents:
  - id: getApiV1PlayersActivityLogView
    intent: List a player's activity log
    question: How do I see a player's activity history?
  - id: getApiV1PlayersActivityLogMinimal
    intent: Get recent player activity
    question: What has a player been doing recently?
  - id: getApiV1PlayersActivityLogViewCount
    intent: Count a player's activity log entries
    question: How many activity events does a player have?
  - id: getApiV1PlayersActivityLogExport
    intent: Export a player's activity log
    question: Can I export a player's activity log to a file?
  - id: getApiV1PlayersActivityLogExportV2
    intent: Export player activity log (v2)
    question: Is there a v2 export of a player's activity log?
  phrasing_ops: 5
  slug: gameball-playersactivitylog-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The ProgramAudits API from Gameball — 4 operation(s) for programaudits.
  name: Gameball Program Audits API
  phrasing_intents:
  - id: postApiV1ProgramAuditsTrigger
    intent: Trigger a program audit
    question: How do I kick off a fresh program audit through Hangfire?
  - id: getApiV1ProgramAuditsLatest
    intent: Get the latest program audit summary
    question: What does the most recent program audit summary say?
  - id: getApiV1ProgramAuditsByIdDetails
    intent: Get a program audit's insights and recommendations
    question: What insights and recommendations came out of a specific program audit?
  - id: putApiV1ProgramAuditsRecommendationsByRecommendationIdApprove
    intent: Approve or reject a program audit recommendation
    question: How do I approve a recommendation from a program audit?
  phrasing_ops: 4
  slug: gameball-programaudits-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The Programs API from Gameball — 13 operation(s) for programs.
  name: Gameball Programs API
  phrasing_intents:
  - id: getApiV1Programs
    intent: List loyalty programs
    question: Which loyalty programs are set up in my Gameball account?
  - id: getApiV1ProgramsReward
    intent: Get the loyalty program's reward rules
    question: What rewards are configured in my loyalty program?
  - id: getApiV1ProgramsRewardStatistics
    intent: Get reward redemption statistics
    question: How many rewards have been redeemed in my program?
  - id: getApiV1ProgramsClientPointsSettings
    intent: Get client points settings
    question: How are client points configured in my program?
  - id: getApiV1ProgramsRedemption
    intent: Get the loyalty program's redemption rules
    question: What redemption rules are set up in my loyalty program?
  - id: getApiV1ProgramsRedemptionStatistics
    intent: Get redemption statistics for programs
    question: How are redemption statistics separated from redemption rules in v3?
  - id: getApiV1ProgramsReferrals
    intent: Get the loyalty program's referral rules
    question: What referral program rules are configured in my loyalty program?
  - id: putApiV1ProgramsReferralsActivation
    intent: Activate or deactivate the referral program
    question: How do I turn the referral program on or off?
  phrasing_ops: 13
  slug: gameball-programs-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The SecureInternal API from Gameball — 4 operation(s) for secureinternal.
  name: Gameball Secure Internal API
  phrasing_intents:
  - id: getApiInternalV1PlayerByPlayerUniqueId
    intent: Get a player by unique ID
    question: How do I look up a player's record using their unique ID?
  - id: deleteApiInternalV1PlayerByPlayerUniqueId
    intent: Delete a player by unique ID
    question: How do I remove a player from the internal system by their unique ID?
  - id: postApiInternalV1Player
    intent: Create a player
    question: How do I add a new player to the internal system?
  - id: getApiInternalV1PlayerByPlayerUniqueIdId
    intent: Get a player's ID by unique ID
    question: How do I get the internal player ID for a given unique ID?
  - id: postApiInternalV1DiscountCode
    intent: Create a discount code for a player
    question: How do I create a discount code for a specific player?
  phrasing_ops: 5
  slug: gameball-secureinternal-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The SeedData API from Gameball — 2 operation(s) for seeddata.
  name: Gameball Seed Data API
  phrasing_intents:
  - id: getApiV1SeedDataLookupFileChallenge
    intent: Get a seed data lookup file challenge
    question: How do I get one challenge for a seed data lookup file?
  - id: getApiV1SeedDataLookupFileChallenges
    intent: List seed data lookup file challenges
    question: What seed data lookup challenges exist?
  phrasing_ops: 2
  slug: gameball-seeddata-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The Segment API from Gameball — 18 operation(s) for segment.
  name: Gameball Segment API
  phrasing_intents:
  - id: postApiV1Segment
    intent: Create a customer segment
    question: How do I define a new segment of players with a custom rule?
  - id: putApiV1Segment
    intent: Replace a player segment
    question: How do I overwrite an existing player segment definition?
  - id: getApiV1Segment
    intent: List player segments
    question: How do I list all player segments in my client?
  - id: postApiV1SegmentGetSegmentsDetailed
    intent: Build a segment from rules
    question: How do I build a segment by combining player rules with an AND or OR operator?
  - id: getApiV1SegmentById
    intent: Get a player segment
    question: How do I look up one player segment by its ID?
  - id: deleteApiV1SegmentById
    intent: Delete a player segment
    question: How do I delete a player segment?
  - id: getApiV1SegmentView
    intent: List player segments
    question: How do I list player segments with pagination and sorting?
  - id: getApiV1SegmentViewTotalUsage
    intent: Count segments used in campaigns
    question: How many segments are currently in use by campaigns?
  phrasing_ops: 21
  slug: gameball-segment-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The Shopify API from Gameball — 8 operation(s) for shopify.
  name: Gameball Shopify API
  phrasing_intents:
  - id: getApiV1ShopifyStoreInfo
    intent: Get the connected Shopify store info
    question: What store name and access token does Gameball have for my Shopify store?
  - id: putApiV1ShopifyStoreInfo
    intent: Connect or update the Shopify store
    question: How do I connect my Shopify store to Gameball?
  - id: postApiV1ShopifyCustomersBulkOperation
    intent: Start a bulk import of Shopify customers
    question: How do I import a large batch of Shopify customers into Gameball?
  - id: postApiV1ShopifyBulkOperationFinish
    intent: Finish a bulk Shopify customer import
    question: How do I mark a bulk customer import as finished?
  - id: getApiV1ShopifyAppBlocksThankYouReferral
    intent: Get the thank-you page referral block
    question: What referral block is shown on the thank-you page?
  - id: getApiV1ShopifyAppBlocksCheckoutRedeemOptions
    intent: Get redemption options for the checkout
    question: Which loyalty redemptions can a customer choose at checkout?
  - id: postApiV1ShopifyAppBlocksCheckoutLifetimeReward
    intent: Create a lifetime reward block for checkout
    question: How do I add a lifetime reward block to the checkout?
  - id: postApiV1ShopifyAppBlocksOrderPoints
    intent: Record points for a Shopify order
    question: How do I give a customer points for a Shopify order?
  phrasing_ops: 10
  slug: gameball-shopify-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The ShopifyFlow API from Gameball — 1 operation(s) for shopifyflow.
  name: Gameball Shopify Flow API
  phrasing_intents:
  - id: postV1ShopifyFlowShopifyFlowTrigger
    intent: Trigger a Shopify flow
    question: How do I fire a Shopify flow trigger from my store?
  phrasing_ops: 1
  slug: gameball-shopifyflow-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The Shopline API from Gameball — 1 operation(s) for shopline.
  name: Gameball Shopline API
  phrasing_intents:
  - id: postApiV1ShoplineBulkOperationFinish
    intent: Finish a bulk operation on a shopline
    question: How do I mark a bulk import or export job on a shopline as finished?
  phrasing_ops: 1
  slug: gameball-shopline-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The Subscription API from Gameball — 4 operation(s) for subscription.
  name: Gameball Subscription API
  phrasing_intents:
  - id: getApiV1Subscription
    intent: Get the current subscription
    question: What subscription plan is my account on?
  - id: putApiV1SubscriptionChangePlan
    intent: Change a subscription plan
    question: How do I upgrade or downgrade my subscription plan?
  - id: deleteApiV1SubscriptionAccount
    intent: Delete a subscription account
    question: How do I cancel my subscription account?
  - id: putApiV1SubscriptionShopify
    intent: Initiate a Shopify subscription change
    question: How do I change a Shopify subscription plan?
  phrasing_ops: 4
  slug: gameball-subscription-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The Tactics API from Gameball — 1 operation(s) for tactics.
  name: Gameball Tactics API
  phrasing_intents:
  - id: getApiV1TacticsByTacticIdReport
    intent: Get a composite report for a tactic
    question: Can I see performance, alerts and opportunities for one tactic in one report?
  phrasing_ops: 1
  slug: gameball-tactics-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The Tags API from Gameball — 9 operation(s) for tags.
  name: Gameball Tags API
  phrasing_intents:
  - id: getApiV1Tags
    intent: List all tags
    question: What tags exist in my Gameball account?
  - id: postApiV1Tags
    intent: Create tags
    question: How do I create a new tag for players?
  - id: putApiV1Tags
    intent: Replace tag definitions
    question: How do I overwrite a tag with a new name or color?
  - id: postApiV1TagsAttach
    intent: Attach a tag to an object
    question: How do I give a tag to a player or merchant?
  - id: putApiV1TagsDetach
    intent: Remove a tag from an object
    question: How do I take a tag off a player?
  - id: postApiV1TagsPlayerBulk
    intent: Bulk attach or detach tags to players
    question: How do I tag many players with one request?
  - id: postApiV1TagsPlayerBulkV2
    intent: Enqueue a Hangfire job for bulk tag changes
    question: Can I queue a Hangfire job to tag many players at once?
  - id: getApiV1TagsFiltered
    intent: List tags of a given type
    question: Which tags are of a particular type?
  phrasing_ops: 12
  slug: gameball-tags-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The Tasks API from Gameball — 4 operation(s) for tasks.
  name: Gameball Tasks API
  phrasing_intents:
  - id: getApiV1TasksClient
    intent: List the player tasks client
    question: What tasks are available to a player?
  - id: getApiV1TasksChecklistByGoal
    intent: Get a goal's tasks checklist
    question: What tasks make up a goal's checklist?
  - id: postApiV1TasksCompleteByCode
    intent: Complete a task by code
    question: How do I mark a task as completed?
  - id: getApiV1TasksChecklistStatus
    intent: Get the tasks checklist status
    question: What is the status of my tasks checklist?
  phrasing_ops: 4
  slug: gameball-tasks-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The Wizard API from Gameball — 9 operation(s) for wizard.
  name: Gameball Wizard API
  phrasing_intents:
  - id: postApiV1Wizard
    intent: Create a Gameball shop wizard
    question: How do I set up a new shop with the wizard API?
  - id: getApiV1Wizard
    intent: Get the onboarding wizard state
    question: What has the onboarding wizard recorded about my client so far?
  - id: getApiV1WizardPromoCode
    intent: Look up a promo code from the wizard
    question: What does the wizard say about a promo code I was given?
  - id: getApiV1WizardWidgetKeys
    intent: Get the widget keys from the wizard
    question: Where do I find the widget keys the wizard generated?
  - id: getApiV1WizardWidgetBranding
    intent: Get the widget branding from the wizard
    question: What branding did the wizard set for my widget?
  - id: getApiV1WizardGuest
    intent: Get the wizard guest details
    question: What does the wizard know about the guest who started onboarding?
  - id: putApiV1WizardInfoName
    intent: Update the client's name and email
    question: How do I change the client's name or email in the wizard?
  - id: putApiV1WizardInfoExternal
    intent: Record how the client heard about us
    question: How do I record a client's cancellation reason or industry in the wizard?
  phrasing_ops: 10
  slug: gameball-wizard-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The WorldCupAdmin API from Gameball — 5 operation(s) for worldcupadmin.
  name: Gameball World Cup Admin API
  phrasing_intents:
  - id: postInternalV1WorldCupMatchesByMatchCodeResult
    intent: Set the official result of a World Cup match
    question: How do I record the official score for a World Cup match?
  - id: postInternalV1WorldCupResultsIngest
    intent: Manually trigger World Cup result ingestion
    question: How do I kick off the World Cup result ingestion job manually?
  - id: postInternalV1WorldCupFixturesSync
    intent: Manually trigger World Cup fixtures sync
    question: How do I force a resync of the World Cup fixtures?
  - id: postInternalV1WorldCupMatchesRefresh
    intent: Refresh the cached World Cup fixtures
    question: How do I clear the cached World Cup fixtures so they reload?
  - id: postInternalV1WorldCupLeaderboardReward
    intent: Reward a client's World Cup leaderboard
    question: How do I reward a single client's World Cup leaderboard?
  phrasing_ops: 5
  slug: gameball-worldcupadmin-api
- baseURL: https://mcp.gameball.co/mcp
  baseurl_source: declared
  description: The Add Ons API from Gameball — 3 operation(s) for add ons.
  name: Gameball Add Ons API
  phrasing_intents:
  - id: getApiV1AddonsAvailableAddons
    intent: List add-ons available to a client
    question: Which add-ons can I enable for my client?
  - id: postApiV1AddonsOptin
    intent: Opt a client into an add-on
    question: How do I turn on an add-on for a client?
  - id: postApiV1AddonsOptout
    intent: Opt a client out of an add-on
    question: How do I turn off an add-on a client is on?
  phrasing_ops: 3
  slug: gameball-add-ons-api
artifact_total: 74
asyncapis:
- description: ''
  name: Gameball Webhooks
  slug: gameball-webhooks
collections:
- collection_type: open
  name: Gameball API
  slug: open-gameball
common:
- group: other
  href: https://artifacts.apis.io/gameball/capabilities/gameball-capability-edges.yml
  title: Gameball Business Capability Map
  type: CapabilityMap
  url: capabilities/gameball-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://gameball.co
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.gameball.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gameball.co
- group: docs
  title: ''
  type: APIReference
  url: https://docs.gameball.co/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gameball.co/product-documentation/getting-started/launch-checklist
- group: operate
  title: ''
  type: Support
  url: https://docs.gameball.co/
- group: company
  title: ''
  type: Blog
  url: https://www.gameball.co/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gameballers
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gameball.co/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.gameball.co/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gameball.co/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gameball.co/privacy-policy
- group: auth
  href: https://artifacts.apis.io/gameball/authentication/gameball-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gameball-authentication.yml
- group: build
  href: https://artifacts.apis.io/gameball/packages/gameball-packages.yml
  title: ''
  type: Packages
  url: packages/gameball-packages.yml
- group: build
  href: https://artifacts.apis.io/gameball/packages/gameball-packages.yml
  title: ''
  type: SDKs
  url: packages/gameball-packages.yml
- group: agent
  href: https://artifacts.apis.io/gameball/mcp/gameball-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gameball-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gameball/llms/gameball-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gameball-llms.txt
- group: design
  href: https://artifacts.apis.io/gameball/errors/gameball-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/gameball-error-codes.yml
- group: design
  href: https://artifacts.apis.io/gameball/conventions/gameball-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gameball-conventions.yml
- group: design
  href: https://artifacts.apis.io/gameball/conventions/gameball-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/gameball-conventions.yml
- group: operate
  href: https://artifacts.apis.io/gameball/rate-limits/gameball-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gameball-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/gameball/lifecycle/gameball-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gameball-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/gameball/changelog/gameball-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gameball-changelog.yml
- group: design
  href: https://artifacts.apis.io/gameball/asyncapi/gameball-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gameball-webhooks.yml
- group: design
  href: https://artifacts.apis.io/gameball/components/gameball-components.yml
  title: ''
  type: Components
  url: components/gameball-components.yml
- group: design
  href: https://artifacts.apis.io/gameball/conformance/gameball-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gameball-conformance.yml
- group: design
  href: https://artifacts.apis.io/gameball/data-model/gameball-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gameball-data-model.yml
- group: auth
  href: https://artifacts.apis.io/gameball/security/gameball-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gameball-domain-security.yml
- group: docs
  href: https://artifacts.apis.io/gameball/openapi/_original/gameball-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/gameball-openapi.json
- group: other
  href: https://artifacts.apis.io/gameball/overlays/gameball-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gameball-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/gameball/a2a/gameball-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/gameball-a2a.yml
- group: agent
  href: https://artifacts.apis.io/gameball/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/gameball/well-known/gameball-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gameball-well-known.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://mcp.gameball.co/mcp
- group: build
  href: https://artifacts.apis.io/gameball/mcp/gameball-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/gameball-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/gameball/scopes/gameball-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gameball-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/gameball/plans/gameball-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gameball-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/gameball/sandbox/gameball-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/gameball-sandbox.yml
- group: design
  href: https://artifacts.apis.io/gameball/errors/gameball-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gameball-problem-types.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://gameball.statuspage.io
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.gameball.co/llms.txt
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.gameball.co/changelog/updates
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.gameball.co
- group: operate
  title: ''
  type: Contact
  url: mailto:support@gameball.co
- group: other
  href: https://artifacts.apis.io/gameball/privacy/gameball-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gameball-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/gameball/terms/gameball-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gameball-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gameball/eligibility/gameball-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gameball-eligibility.yml
created: '2026-07-17'
description: Gameball is a customer loyalty and gamification platform that helps consumer brands turn one-time buyers into repeat customers through points, VIP tiers, referrals, cashback, coupons, reward campaigns and gamified experiences (spin the wheel, scratch & win, missions, stamps) plus email/SMS/push communication and automation campaigns. It exposes a RESTful API (base https://api.gameball.co/api/{version}) secured with APIKey and SecretKey headers — v4.1 "Secure Integration Mode" is the documented current release, though the only OpenAPI Gameball publishes is v4.0. Alongside it are server SDKs for Node.js, Python, PHP, Ruby and .NET, actively-maintained mobile client SDKs for iOS, Android, Flutter and React Native, an embeddable web widget, signed webhooks, asynchronous batch ingestion, a test/live dual-key sandbox, an official OAuth-gated remote MCP server at https://mcp.gameball.co exposing 54 dashboard tools, a published A2A agent card and a provider-authored Agent Skill. Gameball
  is trusted by 3,000+ brands across 70+ countries and is a 500 Global portfolio company.
finops:
- has_sources: true
  method: derived
  name: Gameball Finops
  primary_unit: subscription
  service_category: ''
  slug: gameball-finops
  template: false
image: https://cdn.prod.website-files.com/6908b0d43805904c24a1139a/6909d1a17d9fb50ab471f71f_logo.svg
layout: provider
mcp_servers:
- description: Remote MCP server over HTTP; 54 tools listed.
  name: Gameball MCP Server
  slug: gameball-mcp
modified: '2026-09-16'
name: Gameball
nav: Providers
network: true
overview: 'Gameball publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 58 APIs, including Integrations API, Actions API, and 56 more. Tagged areas include Company, Loyalty, Rewards, Gamification, and Customer Engagement.


  The Gameball catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Gameball''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 41 more developer resources.'
plans:
- name: Gameball Plans Pricing
  plan_count: 4
  slug: gameball-plans-pricing
- name: Gameball Price Estimates
  plan_count: 0
  slug: gameball-price-estimates
random_paper: 21
rate_limits:
- limit_count: 8
  name: Gameball Rate Limits
  slug: gameball-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Gameball API Rules
  rule_count: 39
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 3
  slug: gameball-rules
scopes:
- name: Gameball Scopes
  scope_count: 1
  slug: gameball-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 60.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.53
  coverage:
    artifact_dirs: 41
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 47.4
    developer_ergonomics: 76.7
    discoverability: 71.7
    operational_transparency: 69.0
  previous_composite: 60.5
  provenance:
    conformance: derived
    contracts:
      callable: 1.8
      derived: 0
      marker_coverage: 98.2
      total: 57
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gameball/gameball-2026-07-25T215414.png
security:
- kind: authentication
  name: Gameball Authentication
  slug: gameball-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Gameball Domain Security
  slug: gameball-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: gameball-award-points-for-an-order
  slug: gameball-award-points-for-an-order
  url: https://artifacts.apis.io/gameball/skills/gameball-award-points-for-an-order.md
- name: gameball-bulk-ingest
  slug: gameball-bulk-ingest
  url: https://artifacts.apis.io/gameball/skills/gameball-bulk-ingest.md
- name: gameball-redeem-points-at-checkout
  slug: gameball-redeem-points-at-checkout
  url: https://artifacts.apis.io/gameball/skills/gameball-redeem-points-at-checkout.md
- name: Gameball
  slug: gameball-skill
  url: https://artifacts.apis.io/gameball/skills/gameball-skill.md
- name: gameball-track-events-and-referrals
  slug: gameball-track-events-and-referrals
  url: https://artifacts.apis.io/gameball/skills/gameball-track-events-and-referrals.md
slug: gameball
tags:
- Company
- Loyalty
- Rewards
- Gamification
- Customer Engagement
- Retention
- Referrals
- Marketing
- E-Commerce
- A2A
- Loyalty & Incentives
website: https://gameball.co
---
