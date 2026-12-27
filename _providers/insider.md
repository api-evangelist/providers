---
access_model:
  confidence: high
  label: Enterprise · Contact sales
  onboarding: approval
  pricing: enterprise
  public: false
  source:
  - plans/insider-plans-pricing.yml
  - https://insiderone.com/request-a-demo/
  - authentication/insider-authentication.yml
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.8
  scored_at: '2026-12-26'
api_count: 18
apis:
- description: First-party remote Model Context Protocol server exposing 35 tools across Email, SMS, WhatsApp, Web Push, Mobile App and Architect — 28 read-only and 7 that create drafts for human review. Authenticat
  name: Insider One MCP Server
  slug: insider-one-mcp-server
- baseURL: https://unification.useinsider.com
  baseurl_source: declared
  description: The Algorithm Descriptions API from Insider — 19 operation(s) for algorithm descriptions.
  name: Insider Algorithm Descriptions API
  phrasing_intents:
  - id: chef
    intent: Let Chef pick the best mixed strategy
    question: Can Chef automatically choose the best combination of recommendation algorithms?
  - id: complementaryProducts
    intent: Show products that go with the current item
    question: Can I show complementary products for the item a shopper is viewing?
  - id: highestDiscountedProducts
    intent: Show products with the highest discount ratio
    question: Which products have the highest discount ratio?
  - id: purchasedWithLastPurchased
    intent: Recommend products bought with the last purchase
    question: Can I recommend products that others bought with the user's last purchase?
  - id: manualMerchandising
    intent: Show manually specified products
    question: Can I manually promote specific products in recommendations?
  - id: mixedStrategy
    intent: Combine different recommendation types
    question: Can I mix different recommendation types into one strategy?
  - id: mostPopularItems
    intent: Show products with the most page views
    question: Which products are the most popular by page views?
  - id: mostValuableProducts
    intent: Show products that generate the most revenue
    question: Which products contribute most to my revenue?
  phrasing_ops: 19
  slug: insider-algorithm-descriptions-api
- baseURL: https://unification.useinsider.com
  baseurl_source: declared
  description: The Architect API from Insider — 6 operation(s) for architect.
  name: Insider Architect API
  phrasing_intents:
  - id: getArchitectChannelAnalytics
    intent: Get channel analytics for an Architect campaign
    question: How did a specific campaign element perform in Architect?
  - id: getConversionGoalsInformation
    intent: List Architect conversion goals and the journeys they cover
    question: Which journeys use each Architect conversion goal?
  - id: getConversionGoalsAnalytics
    intent: Get conversion metrics for all Architect goals
    question: What are the conversion metrics for every Architect goal in a journey?
  - id: getArchitectJourneyAnalytics
    intent: Get analytics for an Architect journey
    question: How did a specific Architect journey perform?
  - id: exportJourneyList
    intent: Export all journeys with metadata
    question: Which journeys exist in Architect and what are their statuses?
  - id: getArchitectOverallAnalytics
    intent: Get overall analytics for all Architect journeys
    question: What are the overall metrics across all Architect journeys?
  phrasing_ops: 6
  slug: insider-architect-api
- baseURL: https://unification.useinsider.com
  baseurl_source: declared
  description: The Catalog APIs API from Insider — 5 operation(s) for catalog apis.
  name: Insider Catalog APIs API
  phrasing_intents:
  - id: addNewProductsInAFlatFormat
    intent: Add products to the catalog in flat format
    question: How do I bulk insert new products into the catalog as flat rows?
  - id: addNewProductsInANestedFormat
    intent: Add products to the catalog in nested format
    question: Can I send new products to the catalog as nested items?
  - id: createLocaleConfigurations
    intent: Create locale configurations for the catalog
    question: How do I set up locale configurations for my product catalog?
  - id: updateExistingProductsInAFlatFormat
    intent: Update existing products in flat format
    question: How do I update products already in the catalog using flat format?
  - id: updateExistingProductsInANestedFormat
    intent: Update existing products in nested format
    question: Can I update products in the catalog with a nested structure?
  phrasing_ops: 5
  slug: insider-catalog-apis-api
- baseURL: https://unification.useinsider.com
  baseurl_source: declared
  description: The Category Merchandising API API from Insider — 2 operation(s) for category merchandising api.
  name: Insider Category Merchandising API
  phrasing_intents:
  - id: categoryCollection
    intent: List products in a category
    question: How do I get all products in a specific category?
  - id: manageProductListingPages
    intent: Manage product listing pages
    question: How do I manage the product listing pages for a category type?
  phrasing_ops: 2
  slug: insider-category-merchandising-api-api
- baseURL: https://unification.useinsider.com
  baseurl_source: declared
  description: The Conversational API API from Insider — 3 operation(s) for conversational api.
  name: Insider Conversational API
  phrasing_intents:
  - id: sendConversationalWhatsappMessagesWithOauth20
    intent: Send a conversational WhatsApp message over v2
    question: How do I send a conversational WhatsApp message through the v2 API?
  - id: updateConversationalWhatsappWebhookSettingsWithOauth20
    intent: Update the conversational WhatsApp webhook
    question: How do I change the webhook URL for conversational WhatsApp messages?
  - id: sendConversationalWhatsappMessageTemplate
    intent: Send a conversational WhatsApp template message
    question: How do I send a WhatsApp template message that starts a conversation?
  phrasing_ops: 3
  slug: insider-conversational-api-api
- baseURL: https://unification.useinsider.com
  baseurl_source: declared
  description: The Data Governance APIs API from Insider — 4 operation(s) for data governance apis.
  name: Insider Data Governance APIs API
  phrasing_intents:
  - id: setDataProcessingConsentForAppUsers
    intent: Record a user's GDPR data processing consent
    question: How do I send a user's GDPR consent to Insider programmatically?
  - id: deleteUserPiiDataUsingProfileId
    intent: Anonymize a user's PII by profile ID
    question: How do I delete a user's PII when I only have their Insider profile ID?
  - id: deleteUserPiiDataUsingIdentifier
    intent: Anonymize a user's PII by identifier
    question: How do I remove a known user's PII by their identifier without deleting the whole profile?
  - id: deleteUserProfile
    intent: Delete a customer's profile and all their data
    question: How do I completely delete a customer and their data after a right-to-be-forgotten request?
  phrasing_ops: 4
  slug: insider-data-governance-apis-api
- baseURL: https://unification.useinsider.com
  baseurl_source: declared
  description: The Email API from Insider — 10 operation(s) for email.
  name: Insider Email API
  phrasing_intents:
  - id: getEmailCampaignList
    intent: List email campaigns (v1)
    question: Which email campaigns were sent in a given period?
  - id: getEmailCampaignAnalytics
    intent: Get email campaign analytics (v1)
    question: How do I see open and bounce rates for my email campaigns over a period?
  - id: getOverallAnalytics
    intent: Get overall email campaign analytics (v1)
    question: What are the overall email campaign results for a period?
  - id: getEmailCampaignListV2
    intent: List email campaigns (v2)
    question: Which email campaigns were sent, with more metrics than v1?
  - id: getEmailCampaignAnalyticsV2
    intent: Get email campaign analytics (v2)
    question: Does the v2 email analytics call include more metrics than the original?
  - id: getOverallAnalyticsV2
    intent: Get overall email campaign analytics (v2)
    question: What are the overall email campaign results with more metrics than v1?
  - id: resubscribeEmailUsers
    intent: Resubscribe one unreachable email address
    question: How do I set a single unreachable email address back to reachable on Insider's email platform?
  - id: unsubscribeEmailUsersFromDatabase
    intent: Unsubscribe one user from the email platform
    question: How do I unsubscribe one user from Insider's email platform?
  phrasing_ops: 10
  slug: insider-email-api
- baseURL: https://unification.useinsider.com
  baseurl_source: declared
  description: The Email APIs API from Insider — 2 operation(s) for email apis.
  name: Insider Email APIs API
  phrasing_intents:
  - id: createEmailCampaigns
    intent: Create an email campaign
    question: How do I create a new email campaign from my back-end?
  - id: sendTransactionalEmails
    intent: Send a transactional email
    question: How do I send a personalized one-to-one email to a user?
  phrasing_ops: 2
  slug: insider-email-apis-api
- baseURL: https://unification.useinsider.com
  baseurl_source: declared
  description: The Event Collection API API from Insider — 1 operation(s) for event collection api.
  name: Insider Event Collection API
  phrasing_intents:
  - id: collectUserEvent
    intent: Send a user's search event to Eureka
    question: How do I send a search event from a user's session to Eureka?
  phrasing_ops: 1
  slug: insider-event-collection-api-api
- baseURL: https://unification.useinsider.com
  baseurl_source: declared
  description: The Live Activities API from Insider — 6 operation(s) for live activities.
  name: Insider Live Activities API
  phrasing_intents:
  - id: addUsers
    intent: Add users to a live activity segment
    question: How do I include new users' devices in an existing live activity?
  - id: endLiveActivities
    intent: End a live activity
    question: How do I stop a live activity that was started with /start?
  - id: registerLiveActivities
    intent: Register users for a live activity type
    question: How do I pre-register users for a live activity type?
  - id: removeUsers
    intent: Remove users from a live activity segment
    question: How do I stop users from receiving a live activity when it starts?
  - id: startLiveActivities
    intent: Start a live activity
    question: How do I actually begin a live activity that was registered?
  - id: updateLiveActivities
    intent: Update a live activity's content
    question: How do I change the content of a live activity that is already running?
  phrasing_ops: 6
  slug: insider-live-activities-api
- baseURL: https://unification.useinsider.com
  baseurl_source: declared
  description: The Mobile App API from Insider — 1 operation(s) for mobile app.
  name: Insider Mobile App API
  phrasing_intents:
  - id: getAppPushAnalytics
    intent: Get today's app push analytics
    question: How many app push campaigns have been sent so far today?
  phrasing_ops: 1
  slug: insider-mobile-app-api
- baseURL: https://unification.useinsider.com
  baseurl_source: declared
  description: The Mobile App APIs API from Insider — 6 operation(s) for mobile app apis.
  name: Insider Mobile App APIs API
  phrasing_intents:
  - id: uploadCustomSegmentsToMobileSuite
    intent: Upload custom segments to the mobile suite
    question: How do I bulk upload custom user segments for mobile app targeting?
  - id: getMessageCenterData
    intent: Get push notifications delivered to users
    question: Which push notifications went to my users in a time window?
  - id: sendBulkAppPushes
    intent: Send bulk push notifications over the web
    question: How do I send the same push to many users over the web?
  - id: sendTargetedAppPushes
    intent: Send targeted push notifications to users
    question: How do I send a status update push to a user?
  - id: getInappCampaignDetails
    intent: Get details of in-app campaigns
    question: What are the details of my in-app template campaigns?
  - id: uploadFcmCertificate
    intent: Upload an FCM certificate for mobile pushes
    question: How do I upload my Firebase Cloud Messaging certificate for mobile pushes?
  phrasing_ops: 6
  slug: insider-mobile-app-apis-api
- baseURL: https://unification.useinsider.com
  baseurl_source: declared
  description: The OnSite API from Insider — 3 operation(s) for onsite.
  name: Insider On Site API
  phrasing_intents:
  - id: getOnsiteOverallAnalytics
    intent: Get overall OnSite analytics
    question: How do I get overall OnSite analytics for a date range?
  - id: getOnsiteCampaignAnalytics
    intent: Get OnSite campaign analytics
    question: How many OnSite campaign impressions and clicks did I get last month?
  - id: changeFilterValues
    intent: Change OnSite filter values
    question: How do I change the filter values on OnSite campaign analytics from my back end?
  phrasing_ops: 3
  slug: insider-onsite-api
- baseURL: https://unification.useinsider.com
  baseurl_source: declared
  description: The OTP for SMS API from Insider — 5 operation(s) for otp for sms.
  name: Insider OTP for SMS API
  phrasing_intents:
  - id: createAChannel
    intent: Create an SMS OTP channel
    question: How do I set up SMS OTP for my brand?
  - id: generateOtpCodes
    intent: Generate and send an SMS OTP code
    question: How do I send a one-time password to a user's phone by SMS?
  - id: listOtpTemplates
    intent: List SMS OTP templates
    question: What SMS templates are available for my OTP channel?
  - id: updateAChannel
    intent: Update an SMS OTP channel
    question: How do I change the settings of an existing SMS OTP channel?
  - id: verifyOtpCodes
    intent: Verify an OTP code a user entered
    question: How can I check that the code a user typed matches the one they received?
  phrasing_ops: 5
  slug: insider-otp-for-sms-api
- baseURL: https://unification.useinsider.com
  baseurl_source: declared
  description: The OTP for WhatsApp API from Insider — 3 operation(s) for otp for whatsapp.
  name: Insider OTP for WhatsApp API
  phrasing_intents:
  - id: generateOtpCodesWhatsapp
    intent: Generate WhatsApp OTP codes
    question: How do I generate a one-time password to send to a user's WhatsApp number?
  - id: createAnOtpTemplate
    intent: Create a WhatsApp OTP template
    question: How do I create a WhatsApp template for sending OTP codes?
  - id: updateOtpTemplates
    intent: Update WhatsApp OTP templates
    question: How do I edit an existing WhatsApp OTP template?
  - id: listOtpTemplatesWhatsapp
    intent: List WhatsApp OTP templates
    question: Which WhatsApp OTP templates have I created?
  phrasing_ops: 4
  slug: insider-otp-for-whatsapp-api
- baseURL: https://unification.useinsider.com
  baseurl_source: declared
  description: The Recommendations API from Insider — 1 operation(s) for recommendations.
  name: Insider Recommendations API
  phrasing_intents:
  - id: getRecommendations
    intent: Get personalized product recommendations
    question: How do I get personalized product suggestions for a shopper?
  phrasing_ops: 1
  slug: insider-recommendations-api
- baseURL: https://unification.useinsider.com
  baseurl_source: declared
  description: The Search APIs API from Insider — 2 operation(s) for search apis.
  name: Insider Search APIs API
  phrasing_intents:
  - id: getSearchResults
    intent: Get search results from Eureka
    question: How do I show Eureka search results on my site?
  - id: getSearchRecommendations
    intent: Get search suggestions as users type
    question: How do I show autocomplete suggestions while a user types a search?
  phrasing_ops: 2
  slug: insider-search-apis-api
- baseURL: https://unification.useinsider.com
  baseurl_source: declared
  description: The SMS API from Insider — 9 operation(s) for sms.
  name: Insider SMS API
  phrasing_intents:
  - id: resubscribeSmsUsers
    intent: Resubscribe unreachable SMS users (v1)
    question: How do I mark an unreachable phone number as reachable on SMS?
  - id: unsubscribeSmsUsersFromDatabase
    intent: Unsubscribe SMS users (v1)
    question: How do I unsubscribe people from SMS with the v1 API?
  - id: resubscribeSmsUsersV2
    intent: Resubscribe SMS users (v2)
    question: Can I resubscribe unreachable users on SMS with the v2 API?
  - id: unsubscribeSmsUsersFromDatabaseV2
    intent: Unsubscribe SMS users (v2)
    question: How do I unsubscribe SMS users with the v2 API?
  - id: getSmsCampaignAnalytics
    intent: Get SMS campaign analytics
    question: How do I see the analytics for one SMS campaign?
  - id: getSmsCampaignList
    intent: List SMS campaigns
    question: Which SMS campaigns are active, test, passive, completed or stopped?
  - id: getOverallSmsCampaignAnalytics
    intent: Get overall SMS campaign analytics
    question: What are the overall SMS campaign results for a time period?
  - id: getTransactionalSmsAnalytics
    intent: Get transactional SMS analytics
    question: How do I see transactional SMS results for a time period?
  phrasing_ops: 9
  slug: insider-sms-api
- baseURL: https://unification.useinsider.com
  baseurl_source: declared
  description: The Transactional API API from Insider — 3 operation(s) for transactional api.
  name: Insider Transactional API
  phrasing_intents:
  - id: sendTransactionalWhatsappMessagesWithOauth20
    intent: Send transactional WhatsApp messages
    question: How do I send a transactional WhatsApp message to a user?
  - id: updateTransactionalWhatsappWebhookSettingsWithOauth20
    intent: Update transactional WhatsApp webhook settings
    question: How do I change the webhook URL for transactional WhatsApp messages?
  - id: sendTransactionalWhatsappTemplateMessage
    intent: Send a transactional WhatsApp template message
    question: How do I send a WhatsApp template message to a user?
  phrasing_ops: 3
  slug: insider-transactional-api-api
- baseURL: https://unification.useinsider.com
  baseurl_source: declared
  description: The Transactional Journeys API from Insider — 1 operation(s) for transactional journeys.
  name: Insider Transactional Journeys API
  phrasing_intents:
  - id: sendTransactionalJourney
    intent: Enter a user into a transactional journey
    question: How do I trigger a transactional journey from my backend?
  phrasing_ops: 1
  slug: insider-transactional-journeys-api
- baseURL: https://unification.useinsider.com
  baseurl_source: declared
  description: The Transactional SMS API from Insider — 2 operation(s) for transactional sms.
  name: Insider Transactional SMS API
  phrasing_intents:
  - id: sendTransactionalSingleSms
    intent: Send one transactional SMS
    question: How do I send a one-off transactional SMS to a user?
  - id: sendTransactionalBulkSms
    intent: Send transactional SMS to many users
    question: How do I send the same transactional SMS to a list of users at once?
  phrasing_ops: 2
  slug: insider-transactional-sms-api
- baseURL: https://unification.useinsider.com
  baseurl_source: declared
  description: The User Data APIs API from Insider — 6 operation(s) for user data apis.
  name: Insider User Data APIs API
  phrasing_intents:
  - id: uploadFirstPartySegments
    intent: Upload first-party segments
    question: How do I create a first-party segment through the API?
  - id: exportRawUserData
    intent: Export raw user data to S3
    question: How do I get a copy of all my raw user data?
  - id: deleteUserAttribute
    intent: Delete a customer attribute
    question: How do I remove a customer attribute I no longer track?
  - id: updateIdentifiers
    intent: Update an existing identifier value
    question: How do I change a user's email or phone number?
  - id: deleteIdentifiers
    intent: Delete identifier values
    question: How do I clear a phone number or email value from a user?
  - id: getUserProfiles
    intent: Get a user's attributes and events
    question: What attributes and events does a specific user have?
  - id: upsertUserData
    intent: Send user attributes and events
    question: How do I send user attributes and events to Insider?
  phrasing_ops: 7
  slug: insider-user-data-apis-api
- baseURL: https://unification.useinsider.com
  baseurl_source: declared
  description: The Web Push API from Insider — 3 operation(s) for web push.
  name: Insider Web Push API
  phrasing_intents:
  - id: getWebPushCampaignMetricsAnalytics
    intent: Get web push campaign analytics
    question: How do I pull campaign-level web push analytics from my back end?
  - id: getWebPushOverallMetricsAnalytics
    intent: Get overall web push metrics
    question: What are my overall web push engagement numbers across all campaigns?
  - id: getWebPushTopMetricsAnalytics
    intent: Get top web push metrics
    question: What are my top web push metrics without campaign details?
  phrasing_ops: 3
  slug: insider-web-push-api
- baseURL: https://unification.useinsider.com
  baseurl_source: declared
  description: The Web Push APIs API from Insider — 3 operation(s) for web push apis.
  name: Insider Web Push APIs API
  phrasing_intents:
  - id: createSingleWebPushes
    intent: Send a single web push notification
    question: How do I send a one-off web push notification from my own backend?
  - id: launchSingleWebPushesV1
    intent: Launch a single web push (v1)
    question: How do I launch a single web push using the v1 endpoint?
  - id: deleteSingleWebPushes
    intent: Delete a single web push
    question: Can I delete a single web push notification I sent from my back end?
  - id: launchSingleWebPushesV2
    intent: Launch a single web push (v2)
    question: Can I launch a single web push with the v2 endpoint?
  phrasing_ops: 4
  slug: insider-web-push-apis-api
- baseURL: https://mcp.insiderone.com/mcp
  baseurl_source: declared
  description: The Whats App API from Insider — 4 operation(s) for whats app.
  name: Insider Whats App API
  phrasing_intents:
  - id: resubscribeWhatsappUsers
    intent: Mark unreachable WhatsApp users as reachable
    question: How do I resubscribe WhatsApp users whose number was unreachable?
  - id: unsubscribeWhatsappUsersFromDatabase
    intent: Unsubscribe WhatsApp users from the database
    question: How do I unsubscribe WhatsApp users from the database?
  - id: resubscribeWhatsappUsersV2
    intent: Resubscribe WhatsApp users via v2
    question: How do I resubscribe WhatsApp users with the v2 endpoint?
  - id: unsubscribeWhatsappUsersFromDatabaseV2
    intent: Unsubscribe WhatsApp users via v2
    question: How do I unsubscribe WhatsApp users with the v2 endpoint?
  phrasing_ops: 4
  slug: insider-whats-app-api
artifact_total: 61
asyncapis:
- description: ''
  name: Insider Whatsapp Webhooks
  slug: insider-whatsapp-webhooks
collections:
- collection_type: postman
  name: Insider One APIs
  slug: postman-insider-one-apis
- collection_type: open
  name: Insider One Analytics API
  slug: open-insider-analytics
- collection_type: open
  name: Insider One Architect Analytics API
  slug: open-insider-architect-analytics
- collection_type: open
  name: Insider One Architect Transactional Journey API
  slug: open-insider-architect-transactional
- collection_type: open
  name: Insider One Catalog API
  slug: open-insider-catalog
- collection_type: open
  name: Insider One Contact API
  slug: open-insider-contact
- collection_type: open
  name: Insider One Eureka Event Collection API
  slug: open-insider-eureka-events
- collection_type: open
  name: Insider One Eureka Search API
  slug: open-insider-eureka-search
- collection_type: open
  name: Insider One Gateway API (OAuth 2.0)
  slug: open-insider-gateway
- collection_type: open
  name: Insider One Live Activity API
  slug: open-insider-live-activity
- collection_type: open
  name: Insider One Mail API
  slug: open-insider-mail
- collection_type: open
  name: Insider One Mobile Settings API
  slug: open-insider-mobile-settings
- collection_type: open
  name: Insider One Mobile App API
  slug: open-insider-mobile
- collection_type: open
  name: Insider One Recommendation API
  slug: open-insider-recommendation
- collection_type: open
  name: Insider One SMS API
  slug: open-insider-sms
- collection_type: open
  name: Insider One Unification API
  slug: open-insider-unification
- collection_type: open
  name: Insider One Verify (OTP) API
  slug: open-insider-verify
- collection_type: open
  name: Insider One Web Push API
  slug: open-insider-web-push
- collection_type: open
  name: Insider One WhatsApp API
  slug: open-insider-whatsapp
common:
- group: other
  href: https://artifacts.apis.io/insider/capabilities/insider-capability-edges.yml
  title: Insider Business Capability Map
  type: CapabilityMap
  url: capabilities/insider-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://insiderone.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://insiderone.com/feed/
- group: other
  href: https://artifacts.apis.io/insider/overlays/insider-unification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/insider-unification-overlay.yaml
- group: other
  href: https://artifacts.apis.io/insider/overlays/insider-contact-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/insider-contact-overlay.yaml
- group: other
  href: https://artifacts.apis.io/insider/overlays/insider-mail-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/insider-mail-overlay.yaml
- group: other
  href: https://artifacts.apis.io/insider/overlays/insider-sms-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/insider-sms-overlay.yaml
- group: other
  href: https://artifacts.apis.io/insider/overlays/insider-whatsapp-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/insider-whatsapp-overlay.yaml
- group: other
  href: https://artifacts.apis.io/insider/overlays/insider-gateway-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/insider-gateway-overlay.yaml
- group: other
  href: https://artifacts.apis.io/insider/overlays/insider-web-push-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/insider-web-push-overlay.yaml
- group: other
  href: https://artifacts.apis.io/insider/overlays/insider-mobile-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/insider-mobile-overlay.yaml
- group: other
  href: https://artifacts.apis.io/insider/overlays/insider-mobile-settings-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/insider-mobile-settings-overlay.yaml
- group: other
  href: https://artifacts.apis.io/insider/overlays/insider-live-activity-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/insider-live-activity-overlay.yaml
- group: other
  href: https://artifacts.apis.io/insider/overlays/insider-verify-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/insider-verify-overlay.yaml
- group: other
  href: https://artifacts.apis.io/insider/overlays/insider-catalog-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/insider-catalog-overlay.yaml
- group: other
  href: https://artifacts.apis.io/insider/overlays/insider-recommendation-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/insider-recommendation-overlay.yaml
- group: other
  href: https://artifacts.apis.io/insider/overlays/insider-eureka-search-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/insider-eureka-search-overlay.yaml
- group: other
  href: https://artifacts.apis.io/insider/overlays/insider-eureka-events-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/insider-eureka-events-overlay.yaml
- group: other
  href: https://artifacts.apis.io/insider/overlays/insider-analytics-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/insider-analytics-overlay.yaml
- group: other
  href: https://artifacts.apis.io/insider/overlays/insider-architect-analytics-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/insider-architect-analytics-overlay.yaml
- group: other
  href: https://artifacts.apis.io/insider/overlays/insider-architect-transactional-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/insider-architect-transactional-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://insiderone.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.insiderone.com/
- group: docs
  title: ''
  type: Documentation
  url: https://academy.insiderone.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://academy.insiderone.com/docs/api-reference-welcome
- group: start
  title: ''
  type: GettingStarted
  url: https://academy.insiderone.com/docs/insider-one-apis-1
- group: operate
  title: ''
  type: Support
  url: https://useinsiderhelp.zendesk.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://insiderone.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/useinsider
- group: commercial
  title: ''
  type: Pricing
  url: https://insiderone.com/request-a-demo/
- group: start
  title: ''
  type: SignUp
  url: https://inone.useinsider.com/login
- group: start
  title: ''
  type: Login
  url: https://inone.useinsider.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://insiderone.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://insiderone.com/privacy-policy/
- group: build
  title: ''
  type: Postman
  url: https://developers.insiderone.com/
- group: agent
  href: https://artifacts.apis.io/insider/llms/insider-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/insider-llms.txt
- group: build
  href: https://artifacts.apis.io/insider/packages/insider-packages.yml
  title: ''
  type: Packages
  url: packages/insider-packages.yml
- group: build
  href: https://artifacts.apis.io/insider/packages/insider-packages.yml
  title: ''
  type: SDKs
  url: packages/insider-packages.yml
- group: auth
  href: https://artifacts.apis.io/insider/authentication/insider-authentication.yml
  title: ''
  type: Authentication
  url: authentication/insider-authentication.yml
- group: auth
  href: https://artifacts.apis.io/insider/scopes/insider-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/insider-scopes.yml
- group: design
  href: https://artifacts.apis.io/insider/conventions/insider-conventions.yml
  title: ''
  type: Conventions
  url: conventions/insider-conventions.yml
- group: operate
  href: https://artifacts.apis.io/insider/rate-limits/insider-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/insider-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/insider/errors/insider-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/insider-problem-types.yml
- group: design
  href: https://artifacts.apis.io/insider/lifecycle/insider-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/insider-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/insider/changelog/insider-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/insider-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/insider/plans/insider-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/insider-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/insider/conformance/insider-conformance.yml
  title: ''
  type: Conformance
  url: conformance/insider-conformance.yml
- group: auth
  href: https://artifacts.apis.io/insider/security/insider-trust-center.yml
  title: ''
  type: Compliance
  url: security/insider-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/insider/security/insider-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/insider-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/insider/security/insider-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insider-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/insider/well-known/insider-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/insider-well-known.yml
- group: design
  href: https://artifacts.apis.io/insider/data-model/insider-data-model.yml
  title: ''
  type: DataModel
  url: data-model/insider-data-model.yml
- group: design
  href: https://artifacts.apis.io/insider/components/insider-components.yml
  title: ''
  type: Components
  url: components/insider-components.yml
- group: design
  href: https://artifacts.apis.io/insider/asyncapi/insider-whatsapp-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/insider-whatsapp-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/insider/mcp/insider-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/insider-mcp.yml
- group: build
  href: https://artifacts.apis.io/insider/mcp/insider-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/insider-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/insider/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/insider/terms/insider-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/insider-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/insider/privacy/insider-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/insider-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/insider/compliance/insider-compliance.yml
  title: ''
  type: Attestations
  url: compliance/insider-compliance.yml
- group: other
  href: https://artifacts.apis.io/insider/eligibility/insider-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/insider-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/insider/data-license/insider-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/insider-data-license.yml
created: '2026-07-17'
description: 'Insider (rebranded Insider One; useinsider.com now redirects to insiderone.com) is an AI-native customer engagement and personalization platform used by 2,000+ global brands. It unifies a Customer Data Platform, cross-channel journey orchestration (Architect), personalization, predictive segmentation, product discovery (Eureka) and behavioural analytics across Web, Email, SMS/RCS, WhatsApp, Web Push, Mobile App, Site Search, InStory and conversational CX. Its developer surface is substantial and public: 113 REST operations across 18 hosts, published as a public Postman collection at developers.insiderone.com, covering the Unified Customer Database, consent and subscription management, transactional email/SMS/WhatsApp, web and app push, iOS Live Activities, OTP verification, product catalog, recommendations, Eureka search and campaign and journey analytics. Insider One also ships a first-party remote MCP server at mcp.insiderone.com with 35 OAuth-scoped tools, an llms.txt indexing
  ~2,800 markdown-retrievable doc pages, and an account-generated Agent Skill (SKILL.md) for Claude Code. It publishes per-endpoint rate limits, a cross-API status-and-error-code reference, and SOC 2 / ISO 27001 / ISO 27701 / CSA STAR attestations — but no OpenAPI, no pricing, no status page and no deprecation policy.'
finops:
- has_sources: true
  method: derived
  name: Insider Finops
  primary_unit: ''
  service_category: ''
  slug: insider-finops
  template: true
image: https://logo.clearbit.com/useinsider.com
layout: provider
mcp_servers:
- description: Insider One ships a first-party REMOTE MCP server at https://mcp.insiderone.com/mcp that exposes 35 tools over the Insider One analytics, campaign and template surface. It is listed in the Claude Conn
  name: Insider MCP Server
  slug: insider-one-mcp
modified: '2026-10-06'
name: Insider
nav: Providers
network: true
overview: 'Insider publishes 18 API contracts, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Algorithm Descriptions API, Architect API, Catalog APIs API, and 23 more. Tagged areas include Company, Customer Engagement, Personalization, Customer Data Platform, and Marketing.


  The Insider catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Insider''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 55 more developer resources.'
plans:
- name: Insider Plans Pricing
  plan_count: 0
  slug: insider-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 60
  name: Insider Rate Limits
  slug: insider-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Insider API Rules
  rule_count: 64
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 11
  slug: insider-rules
scopes:
- name: Insider Scopes
  scope_count: 0
  slug: insider-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 54.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 20.4
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 49.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.03
  coverage:
    artifact_dirs: 41
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 31.8
    contract_quality: 22.3
    developer_ergonomics: 69.2
    discoverability: 80.0
    operational_transparency: 54.8
  previous_composite: 54.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 25
      marker_coverage: 100.0
      total: 25
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/insider/insider-2026-07-25T222527.png
security:
- kind: authentication
  name: Insider Authentication
  slug: insider-authentication
  summary_line: apiKey/oauth2 · 7 schemes
- kind: domain-security
  name: Insider Domain Security
  slug: insider-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Insider Trust Center
  slug: insider-trust-center
  summary_line: SOC 2, ISO 27001:2013, ISO 27701, CSA STAR
skill_count: 6
skills:
- name: insider-campaign-analytics
  slug: insider-campaign-analytics
  url: https://artifacts.apis.io/insider/skills/insider-campaign-analytics.md
- name: insider-catalog-and-recommendations
  slug: insider-catalog-and-recommendations
  url: https://artifacts.apis.io/insider/skills/insider-catalog-and-recommendations.md
- name: insider-consent-and-erasure
  slug: insider-consent-and-erasure
  url: https://artifacts.apis.io/insider/skills/insider-consent-and-erasure.md
- name: insider-identity-resolution
  slug: insider-identity-resolution
  url: https://artifacts.apis.io/insider/skills/insider-identity-resolution.md
- name: insider-ingest-user-data
  slug: insider-ingest-user-data
  url: https://artifacts.apis.io/insider/skills/insider-ingest-user-data.md
- name: insider-transactional-messaging
  slug: insider-transactional-messaging
  url: https://artifacts.apis.io/insider/skills/insider-transactional-messaging.md
slug: insider
tags:
- Company
- Customer Engagement
- Personalization
- Customer Data Platform
- Marketing
- Journey Orchestration
- Omnichannel
- CDP
- Artificial Intelligence
- Messaging
- WhatsApp
- Email
- SMS
- Push Notifications
- Recommendations
- Search
- Product Catalog
- Analytics
- MCP
- Agents
- Consent
- GDPR
website: https://insiderone.com
---
