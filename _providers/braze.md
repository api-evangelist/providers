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
    dynamic_client_registration: true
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
  score: 57.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://rest.iad-01.braze.com
  baseurl_source: declared
  description: The Catalogs > Catalog Items > Asynchronous API from Braze — 1 operation(s) for catalogs > catalog items > asynchronous.
  name: Braze Catalogs > Catalog Items > Asynchronous API
  phrasing_intents:
  - id: deleteCatalogsByCatalogNameItems
    intent: Delete multiple catalog items
    question: How do I remove several catalog items in one request?
  - id: patchCatalogsByCatalogNameItems
    intent: Edit multiple catalog items
    question: How do I edit several catalog items in one request?
  - id: postCatalogsByCatalogNameItems
    intent: Add multiple catalog items
    question: How do I add many items to a catalog at once?
  - id: putCatalogsByCatalogNameItems
    intent: Replace catalog items
    question: How do I overwrite several catalog items in one request?
  phrasing_ops: 4
  slug: braze-catalogs-catalog-items-asynchronous-api
- baseURL: https://rest.iad-01.braze.com
  baseurl_source: declared
  description: The Catalogs > Catalog Items > Synchronous API from Braze — 2 operation(s) for catalogs > catalog items > synchronous.
  name: Braze Catalogs > Catalog Items > Synchronous API
  phrasing_intents:
  - id: getCatalogsByCatalogNameItems
    intent: List items in a catalog
    question: How do I fetch several catalog items at once?
  - id: deleteCatalogsByCatalogNameItemsByItemId
    intent: Delete a catalog item
    question: How do I remove an item from a catalog?
  - id: getCatalogsByCatalogNameItemsByItemId
    intent: Get one catalog item
    question: How do I look up a single catalog item by ID?
  - id: patchCatalogsByCatalogNameItemsByItemId
    intent: Edit a catalog item
    question: How do I edit an existing catalog item?
  - id: postCatalogsByCatalogNameItemsByItemId
    intent: Create a catalog item
    question: How do I add a new item to a catalog?
  - id: putCatalogsByCatalogNameItemsByItemId
    intent: Replace a catalog item
    question: How do I overwrite a catalog item's content?
  phrasing_ops: 6
  slug: braze-catalogs-catalog-items-synchronous-api
- baseURL: https://rest.iad-01.braze.com
  baseurl_source: declared
  description: The Catalogs > Catalog Management > Synchronous API from Braze — 2 operation(s) for catalogs > catalog management > synchronous.
  name: Braze Catalogs > Catalog Management > Synchronous API
  phrasing_intents:
  - id: deleteCatalogsByCatalogName
    intent: Delete a catalog
    question: How do I delete a catalog I no longer use?
  - id: getCatalogs
    intent: List catalogs
    question: Which catalogs exist in my workspace?
  - id: postCatalogs
    intent: Create a catalog
    question: How do I create a new catalog?
  phrasing_ops: 3
  slug: braze-catalogs-catalog-management-synchronous-api
- baseURL: https://rest.iad-01.braze.com
  baseurl_source: declared
  description: Users email subscription status can be updated and retrieved via Braze using a RESTful API. You can use the API to set up bi-directional sync between Braze and other email systems or your own database
  name: Braze Email Lists & Addresses API
  phrasing_intents:
  - id: getEmailHardBounces
    intent: List hard-bounced email addresses
    question: Which of my subscribers' email addresses have hard bounced?
  - id: getEmailUnsubscribes
    intent: List unsubscribed email addresses
    question: Which subscribers have unsubscribed from my emails?
  - id: postEmailStatus
    intent: Set an email address's subscription state
    question: How do I mark a subscriber as unsubscribed without deleting their user?
  - id: postEmailBounceRemove
    intent: Remove hard-bounced addresses from the bounce list
    question: How do I clear a hard-bounced email address from my bounce list?
  - id: postEmailSpamRemove
    intent: Remove email addresses from the spam list
    question: How do I take an address off my spam list?
  - id: postEmailBlocklist
    intent: Blocklist email addresses
    question: How do I blocklist an email address so it never receives my emails?
  - id: postEmailBlacklist
    intent: Blacklist email addresses
    question: How do I blacklist an email address so it is treated as hard bounced?
  phrasing_ops: 7
  slug: braze-email-lists-addresses-api
- baseURL: https://rest.iad-01.braze.com
  baseurl_source: declared
  description: The Export > Campaign API from Braze — 4 operation(s) for export > campaign.
  name: Braze Export > Campaign API
  phrasing_intents:
  - id: getCampaignsDataSeries
    intent: Get a campaign's daily stats over time
    question: How has a campaign performed day by day over the past month?
  - id: getCampaignsDetails
    intent: Get a campaign's details
    question: What are the details of a specific campaign?
  - id: getCampaignsList
    intent: List campaigns
    question: Which campaigns exist in my Braze account?
  - id: getSendsDataSeries
    intent: Get a send's daily stats over time
    question: How did a tracked send perform day by day?
  phrasing_ops: 4
  slug: braze-export-campaign-api
- baseURL: https://rest.iad-01.braze.com
  baseurl_source: declared
  description: The Export > Canvas API from Braze — 4 operation(s) for export > canvas.
  name: Braze Export > Canvas API
  phrasing_intents:
  - id: getCanvasDataSeries
    intent: Export a Canvas's time series data
    question: How do I get daily time series stats for a Canvas over a date range?
  - id: getCanvasDataSummary
    intent: Export a Canvas's summary stats
    question: What are the total conversions and revenue for a Canvas?
  - id: getCanvasDetails
    intent: Export a Canvas's metadata
    question: What is the status and creation date of a Canvas?
  - id: getCanvasList
    intent: List Canvases
    question: Which Canvases exist in my Braze account?
  phrasing_ops: 4
  slug: braze-export-canvas-api
- baseURL: https://rest.iad-01.braze.com
  baseurl_source: declared
  description: The Export > Custom Events API from Braze — 2 operation(s) for export > custom events.
  name: Braze Export > Custom Events API
  phrasing_intents:
  - id: getEventsList
    intent: List custom events recorded in Braze
    question: Which custom events have been recorded in my app?
  - id: getEventsDataSeries
    intent: Get custom event counts over time
    question: How many times has a custom event fired each day over the last month?
  phrasing_ops: 2
  slug: braze-export-custom-events-api
- baseURL: https://rest.iad-01.braze.com
  baseurl_source: declared
  description: The Export > KPI API from Braze — 4 operation(s) for export > kpi.
  name: Braze Export > KPI API
  phrasing_intents:
  - id: getKpiNewUsersDataSeries
    intent: Export daily new users
    question: How many new users did my app get each day?
  - id: getKpiDauDataSeries
    intent: Export daily active users
    question: How many unique users are active each day?
  - id: getKpiMauDataSeries
    intent: Export monthly active users
    question: How many unique users are active over a rolling 30-day window?
  - id: getKpiUninstallsDataSeries
    intent: Export daily app uninstalls
    question: How many users uninstalled my app each day?
  phrasing_ops: 4
  slug: braze-export-kpi-api
- baseURL: https://rest.iad-01.braze.com
  baseurl_source: declared
  description: The Export > News Feed API from Braze — 3 operation(s) for export > news feed.
  name: Braze Export > News Feed API
  phrasing_intents:
  - id: getFeedDataSeries
    intent: Get a card's engagement stats over time
    question: How do I see how a News Feed card was engaged each day?
  - id: getFeedDetails
    intent: Get a News Feed card's details
    question: What is the name and identifier of a News Feed card?
  - id: getFeedList
    intent: List News Feed cards
    question: What News Feed cards do I have?
  phrasing_ops: 3
  slug: braze-export-news-feed-api
- baseURL: https://rest.iad-01.braze.com
  baseurl_source: declared
  description: The Export > Purchases API from Braze — 3 operation(s) for export > purchases.
  name: Braze Export > Purchases API
  phrasing_intents:
  - id: getPurchasesProductList
    intent: List products sold in Braze
    question: Which product IDs have been sold in my app?
  - id: getPurchasesQuantitySeries
    intent: Export total purchases over time
    question: How many times has a given product been purchased each day?
  - id: getPurchasesRevenueSeries
    intent: Export revenue over time
    question: How much money has my app made each day?
  phrasing_ops: 3
  slug: braze-export-purchases-api
- baseURL: https://rest.iad-01.braze.com
  baseurl_source: declared
  description: The Export > Segment API from Braze — 3 operation(s) for export > segment.
  name: Braze Export > Segment API
  phrasing_intents:
  - id: getSegmentsList
    intent: List segments and their analytics status
    question: Which of my segments have analytics tracking enabled?
  - id: getSegmentsDataSeries
    intent: Get a segment's size over time
    question: How has a segment's size changed day by day?
  - id: getSegmentsDetails
    intent: Get details for one segment
    question: What are the details of a specific segment?
  phrasing_ops: 3
  slug: braze-export-segment-api
- baseURL: https://rest.iad-01.braze.com
  baseurl_source: declared
  description: The Export > Session Analytics API from Braze — 1 operation(s) for export > session analytics.
  name: Braze Export > Session Analytics API
  phrasing_intents:
  - id: getSessionsDataSeries
    intent: Export app sessions over time
    question: How many sessions did my app have each day over a period?
  phrasing_ops: 1
  slug: braze-export-session-analytics-api
- baseURL: https://rest.iad-01.braze.com
  baseurl_source: declared
  description: The Export > Users API from Braze — 3 operation(s) for export > users.
  name: Braze Export > Users API
  phrasing_intents:
  - id: postUsersExportIds
    intent: Export a user profile by identifier
    question: How do I pull a user's profile from Braze using their email or external ID?
  - id: postUsersExportSegment
    intent: Export all users in a segment
    question: How do I export every user in a segment for a report?
  - id: postUsersExportGlobalControlGroup
    intent: Export all users in a global control group
    question: How do I export the users in a global control group?
  phrasing_ops: 3
  slug: braze-export-users-api
- baseURL: https://rest.iad-01.braze.com
  baseurl_source: declared
  description: The Messaging > Live Activities API from Braze — 1 operation(s) for messaging > live activities.
  name: Braze Messaging > Live Activities API
  phrasing_intents:
  - id: postMessagesLiveActivityUpdate
    intent: Update or end a Live Activity
    question: How do I end a Live Activity shown on iOS?
  phrasing_ops: 1
  slug: braze-messaging-live-activities-api
- baseURL: https://rest.iad-01.braze.com
  baseurl_source: declared
  description: The Messaging > Schedule Mesages API from Braze — 10 operation(s) for messaging > schedule mesages.
  name: Braze Messaging > Schedule Mesages API
  phrasing_intents:
  - id: getMessagesScheduledBroadcasts
    intent: List scheduled campaigns and Canvases
    question: Which Braze campaigns and Canvases are scheduled to go out before a certain date?
  - id: postMessagesScheduleDelete
    intent: Cancel a scheduled message
    question: How do I cancel a message I scheduled before it was sent?
  - id: postCanvasTriggerScheduleDelete
    intent: Cancel an API-triggered Canvas
    question: Can I cancel a Canvas that was scheduled to send via API-triggered delivery?
  - id: postCampaignsTriggerScheduleDelete
    intent: Cancel an API-triggered campaign
    question: How do I stop a dashboard campaign I scheduled to send via API-triggered delivery?
  - id: postMessagesScheduleCreate
    intent: Schedule a campaign or Canvas
    question: How do I schedule a campaign to go out at a specific time?
  - id: postCampaignsTriggerScheduleCreate
    intent: Schedule an API-triggered campaign
    question: Can I schedule a dashboard campaign to send only when a specific action happens?
  - id: postCanvasTriggerScheduleCreate
    intent: Schedule an API-triggered Canvas
    question: How do I schedule a Canvas to send only after a user performs an action?
  - id: postMessagesScheduleUpdate
    intent: Update a scheduled message
    question: Can I reschedule a message I already scheduled?
  phrasing_ops: 10
  slug: braze-messaging-schedule-mesages-api
- baseURL: https://rest.iad-01.braze.com
  baseurl_source: declared
  description: The Messaging > Send Messages API from Braze — 5 operation(s) for messaging > send messages.
  name: Braze Messaging > Send Messages API
  phrasing_intents:
  - id: postSendsIdCreate
    intent: Create a send ID for tracking
    question: How do I get a send ID so I can track a message without a campaign?
  - id: postMessagesSend
    intent: Send an immediate ad-hoc message
    question: Can I send a one-off message to a user right now without a campaign?
  - id: postTransactionalV1CampaignsByCampaignIdSend
    intent: Send a transactional email trigger
    question: How do I send a transactional email triggered by an API call?
  - id: postCampaignsTriggerSend
    intent: Send a campaign message via API trigger
    question: Can I fire a campaign message through the API instead of a scheduled send?
  - id: postCanvasTriggerSend
    intent: Send a Canvas message via API trigger
    question: How do I send a Canvas message through the API?
  phrasing_ops: 5
  slug: braze-messaging-send-messages-api
- baseURL: https://rest.iad-01.braze.com
  baseurl_source: declared
  description: The Preference Center API from Braze — 4 operation(s) for preference center.
  name: Braze Preference Center API
  phrasing_intents:
  - id: getPreferenceCenterV1ByPreferenceCenterExternalIDUrlByUserID
    intent: Generate a preference center URL for a user
    question: How do I give a user a link to manage their email preferences?
  - id: getPreferenceCenterV1List
    intent: List preference centers
    question: Which preference centers do I have set up?
  - id: getPreferenceCenterV1ByPreferenceCenterExternalID
    intent: View a preference center's details
    question: When was a preference center created and last updated?
  - id: putPreferenceCenterV1ByPreferenceCenterExternalID
    intent: Update an existing preference center
    question: How do I update a preference center I already created in Braze?
  - id: postPreferenceCenterV1
    intent: Create a preference center
    question: How do I let users manage their email preferences through a preference center?
  phrasing_ops: 5
  slug: braze-preference-center-api
- baseURL: https://rest.iad-01.braze.com
  baseurl_source: declared
  description: The SCIM API from Braze — 2 operation(s) for scim.
  name: Braze SCIM API
  phrasing_intents:
  - id: deleteScimV2UsersById
    intent: Delete a dashboard user account
    question: How do I permanently remove a dashboard user account?
  - id: getScimV2UsersById
    intent: Look up a dashboard user by SCIM ID
    question: How do I find a dashboard user when I have their SCIM resource ID?
  - id: putScimV2UsersById
    intent: Update a dashboard user's name, department or permissions
    question: Can I change a dashboard user's department or permissions through SCIM?
  - id: getScimV2Users
    intent: Look up a dashboard user by email
    question: How do I find a dashboard user account by email address?
  - id: postScimV2Users
    intent: Create a dashboard user account
    question: How do I provision a new dashboard user through SCIM?
  phrasing_ops: 5
  slug: braze-scim-api
- baseURL: https://rest.iad-01.braze.com
  baseurl_source: declared
  description: Use the Braze SMS Endpoints to manage your users phone numbers in your subscription groups.
  name: Braze SMS API
  phrasing_intents:
  - id: getSmsInvalidPhoneNumbers
    intent: List phone numbers invalid for SMS
    question: Which phone numbers were rejected for SMS in a date range?
  - id: postSmsInvalidPhoneNumbersRemove
    intent: Remove phone numbers from the SMS invalid list
    question: How do I unflag a phone number that was marked invalid for SMS?
  phrasing_ops: 2
  slug: braze-sms-api
- baseURL: https://rest.iad-01.braze.com
  baseurl_source: declared
  description: The Subscription Groups > SMS and WhatsApp API from Braze — 4 operation(s) for subscription groups > sms and whatsapp.
  name: Braze Subscription Groups > SMS and WhatsApp API
  phrasing_intents:
  - id: getSubscriptionStatusGet
    intent: Check a user's SMS subscription status
    question: Is a given user subscribed to an SMS subscription group?
  - id: getSubscriptionUserStatus
    intent: List a user's SMS subscription groups
    question: Which SMS subscription groups is a user subscribed to?
  - id: postSubscriptionStatusSet
    intent: Set SMS subscription status for users
    question: How do I unsubscribe a user from an SMS subscription group?
  - id: postV2SubscriptionStatusSet
    intent: Set SMS subscription status in bulk (v2)
    question: Is there a v2 endpoint for updating SMS subscription groups in bulk?
  phrasing_ops: 4
  slug: braze-subscription-groups-sms-and-whatsapp-api
- baseURL: https://rest.iad-01.braze.com
  baseurl_source: declared
  description: 'Content Blocks are an Email Templating feature that allow you to: - Create a consistent look and feel to your Email campaigns using Content Blocks as Headers and Footers. - Distribute the same offer c'
  name: Braze Templates > Content Blocks API
  phrasing_intents:
  - id: getContentBlocksList
    intent: List content blocks
    question: Which content blocks do I have in Braze?
  - id: getContentBlocksInfo
    intent: Get a content block's details
    question: What does a specific content block contain?
  - id: postContentBlocksCreate
    intent: Create a content block
    question: How do I create a reusable content block?
  - id: postContentBlocksUpdate
    intent: Update a content block
    question: How do I change the text of an existing content block?
  phrasing_ops: 4
  slug: braze-templates-content-blocks-api
- baseURL: https://rest.iad-01.braze.com
  baseurl_source: declared
  description: The Templates > Email Templates API from Braze — 4 operation(s) for templates > email templates.
  name: Braze Templates > Email Templates API
  phrasing_intents:
  - id: postTemplatesEmailUpdate
    intent: Update an email template
    question: How do I change the subject line of an existing email template?
  - id: getTemplatesEmailList
    intent: List email templates
    question: Which email templates exist in my Braze account?
  - id: getTemplatesEmailInfo
    intent: Get an email template's details
    question: What subject and body does a particular email template use?
  - id: postTemplatesEmailCreate
    intent: Create an email template
    question: How do I create a new email template through the API?
  phrasing_ops: 4
  slug: braze-templates-email-templates-api
- baseURL: https://rest.iad-01.braze.com
  baseurl_source: declared
  description: The User API allows you to track information on your users by logging data about your users that comes from outside your mobile app. You can also use this API to delete users for testing or other purp
  name: Braze User Data API
  phrasing_intents:
  - id: postUsersTrack
    intent: Track custom events, purchases and profile attributes
    question: How do I record a custom event for a user?
  - id: postUsersAliasUpdate
    intent: Update existing user aliases
    question: How do I change an existing user alias?
  - id: postUsersAliasNew
    intent: Create new user aliases
    question: How do I add a new alias for a user?
  - id: postUsersDelete
    intent: Delete user profiles
    question: How do I permanently delete a user profile?
  - id: postUsersIdentify
    intent: Identify an unidentified user
    question: How do I turn an alias-only user into an identified user?
  - id: postUsersMerge
    intent: Merge one user into another
    question: How do I merge two user profiles together?
  phrasing_ops: 6
  slug: braze-user-data-api
- baseURL: https://rest.iad-01.braze.com
  baseurl_source: declared
  description: The External ID Migration API allows you to rename existing external IDs (creating a new primary ID and deprecating the existing ID) and remove deprecated IDs post-migration. <br><br> We've architecte
  name: Braze User Data > External ID Migration API
  phrasing_intents:
  - id: postUsersExternalIdsRename
    intent: Rename a user's external ID
    question: How do I change a user's external ID to a new value?
  - id: postUsersExternalIdsRemove
    intent: Remove deprecated external IDs
    question: How do I permanently remove old external IDs I no longer use?
  phrasing_ops: 2
  slug: braze-user-data-external-id-migration-api
artifact_total: 79
asyncapis:
- description: ''
  name: Braze Webhooks
  slug: braze-webhooks
collections:
- collection_type: open
  name: Braze Catalogs > Catalog Items > Asynchronous API
  slug: open-braze-catalogs-catalog-items-asynchronous-api
- collection_type: open
  name: Braze Catalogs > Catalog Items > Synchronous API
  slug: open-braze-catalogs-catalog-items-synchronous-api
- collection_type: open
  name: Braze Catalogs > Catalog Management > Synchronous API
  slug: open-braze-catalogs-catalog-management-synchronous-api
- collection_type: open
  name: Braze Email Lists & Addresses API
  slug: open-braze-email-lists-addresses-api
- collection_type: open
  name: Braze Export > Campaign API
  slug: open-braze-export-campaign-api
- collection_type: open
  name: Braze Export > Canvas API
  slug: open-braze-export-canvas-api
- collection_type: open
  name: Braze Export > Custom Events API
  slug: open-braze-export-custom-events-api
- collection_type: open
  name: Braze Export > KPI API
  slug: open-braze-export-kpi-api
- collection_type: open
  name: Braze Export > News Feed API
  slug: open-braze-export-news-feed-api
- collection_type: open
  name: Braze Export > Purchases API
  slug: open-braze-export-purchases-api
- collection_type: open
  name: Braze Export > Segment API
  slug: open-braze-export-segment-api
- collection_type: open
  name: Braze Export > Session Analytics API
  slug: open-braze-export-session-analytics-api
- collection_type: open
  name: Braze Export > Users API
  slug: open-braze-export-users-api
- collection_type: open
  name: Braze Messaging > Live Activities API
  slug: open-braze-messaging-live-activities-api
- collection_type: open
  name: Braze Messaging > Schedule Mesages API
  slug: open-braze-messaging-schedule-mesages-api
- collection_type: open
  name: Braze Messaging > Send Messages API
  slug: open-braze-messaging-send-messages-api
- collection_type: open
  name: Braze Preference Center API
  slug: open-braze-preference-center-api
- collection_type: open
  name: Braze SCIM API
  slug: open-braze-scim-api
- collection_type: open
  name: Braze SMS API
  slug: open-braze-sms-api
- collection_type: open
  name: Braze Subscription Groups > SMS and WhatsApp API
  slug: open-braze-subscription-groups-sms-and-whatsapp-api
- collection_type: open
  name: Braze Templates > Content Blocks API
  slug: open-braze-templates-content-blocks-api
- collection_type: open
  name: Braze Templates > Email Templates API
  slug: open-braze-templates-email-templates-api
- collection_type: open
  name: Braze User Data API
  slug: open-braze-user-data-api
- collection_type: open
  name: Braze User Data > External ID Migration API
  slug: open-braze-user-data-external-id-migration-api
common:
- group: commercial
  href: https://artifacts.apis.io/braze/finops/braze-finops.yml
  title: ''
  type: FinOps
  url: finops/braze-finops.yml
- group: other
  href: https://artifacts.apis.io/braze/capabilities/braze-capability-edges.yml
  title: Braze Business Capability Map
  type: CapabilityMap
  url: capabilities/braze-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/braze/authentication/braze-authentication.yml
  title: ''
  type: Authentication
  url: authentication/braze-authentication.yml
- group: auth
  href: https://artifacts.apis.io/braze/security/braze-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/braze-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/braze/security/braze-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/braze-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/braze-inc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/braze
- group: company
  title: ''
  type: Website
  url: https://www.braze.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.braze.com/docs
- group: company
  title: ''
  type: Partners
  url: https://www.braze.com/docs/partners/home
- group: operate
  title: ''
  type: Support
  url: https://www.braze.com/docs/help/home
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.braze.com/docs/help/release_notes
- group: operate
  title: ''
  type: FAQ
  url: https://www.braze.com/docs/help/faqs
- group: operate
  title: ''
  type: RateLimits
  url: https://www.braze.com/docs/api/api_limits
- group: other
  title: ''
  type: UseCases
  url: https://www.braze.com/docs/api/use_cases
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.braze.com/docs/user_guide/privacy_portal
- group: company
  title: ''
  type: Blog
  url: https://www.braze.com/resources/articles
- group: learn
  title: ''
  type: Videos
  url: https://www.braze.com/resources/videos
- group: other
  title: ''
  type: CaseStudies
  url: https://www.braze.com/customers
- group: learn
  title: ''
  type: Webinars
  url: https://www.braze.com/resources/webinars-and-events
- group: build
  title: ''
  type: Integrations
  url: https://www.braze.com/partners
- group: agent
  title: ''
  type: LlmsText
  url: https://braze.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/braze/mcp/braze-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/braze-mcp.yml
- group: build
  href: https://artifacts.apis.io/braze/mcp/braze-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/braze-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/braze/packages/braze-packages.yml
  title: ''
  type: Packages
  url: packages/braze-packages.yml
- group: build
  href: https://artifacts.apis.io/braze/packages/braze-packages.yml
  title: ''
  type: SDKs
  url: packages/braze-packages.yml
- group: agent
  href: https://artifacts.apis.io/braze/well-known/braze-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/braze-well-known.yml
- group: auth
  href: https://artifacts.apis.io/braze/well-known/braze-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/braze-security.txt
- group: agent
  href: https://artifacts.apis.io/braze/llms/braze-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/braze-llms.txt
- group: auth
  href: https://artifacts.apis.io/braze/scopes/braze-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/braze-scopes.yml
- group: design
  href: https://artifacts.apis.io/braze/conformance/braze-conformance.yml
  title: ''
  type: Conformance
  url: conformance/braze-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.braze.com/docs/developer_guide/disclosures/security_qualifications
- group: auth
  href: https://artifacts.apis.io/braze/security/braze-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/braze-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/braze_inc
- group: design
  href: https://artifacts.apis.io/braze/errors/braze-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/braze-problem-types.yml
- group: design
  href: https://artifacts.apis.io/braze/lifecycle/braze-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/braze-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.braze.com
- group: operate
  title: ''
  type: Deprecation
  url: https://www.braze.com/docs/releases/deprecations
- group: design
  href: https://artifacts.apis.io/braze/conventions/braze-conventions.yml
  title: ''
  type: Conventions
  url: conventions/braze-conventions.yml
- group: operate
  href: https://artifacts.apis.io/braze/changelog/braze-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/braze-changelog.yml
- group: design
  href: https://artifacts.apis.io/braze/components/braze-components.yml
  title: ''
  type: Components
  url: components/braze-components.yml
- group: design
  href: https://artifacts.apis.io/braze/data-model/braze-data-model.yml
  title: ''
  type: DataModel
  url: data-model/braze-data-model.yml
- group: design
  href: https://artifacts.apis.io/braze/asyncapi/braze-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/braze-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/braze/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/braze/plans/braze-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/braze-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/braze/rate-limits/braze-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/braze-rate-limits.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.braze.com/docs/developer_guide/home
- group: docs
  title: ''
  type: APIReference
  url: https://www.braze.com/docs/api/basics/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.braze.com/docs/developer_guide/sdk_integration/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.braze.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.braze.com/get-started/
- group: start
  title: ''
  type: Login
  url: https://dashboard.braze.com/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.braze.com/company/legal/terms/
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/braze-inc/braze-public-workspace
- group: commercial
  href: https://artifacts.apis.io/braze/terms/braze-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/braze-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/braze/privacy/braze-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/braze-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/braze/deprecation/braze-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/braze-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/braze/compliance/braze-compliance.yml
  title: ''
  type: Attestations
  url: compliance/braze-compliance.yml
- group: other
  href: https://artifacts.apis.io/braze/eligibility/braze-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/braze-eligibility.yml
created: '2025-02-06'
description: Braze is a leading customer engagement platform providing REST APIs for managing user profiles, orchestrating multi-channel messaging campaigns, and exporting analytics. The platform supports email, SMS, push notifications, in-app messages, and content cards across mobile and web channels. Braze uses Bearer token authentication with region-specific REST endpoints and offers extensive webhook and Canvas automation capabilities for lifecycle marketing.
features:
- Custom pricing based on MAU + channels + AI usage
- 'Mid-market: $60K-$200K/year typical'
- 'Enterprise: $1M+/year for large deployments'
- 'Platform Editions: Core, Pro, Enterprise'
- 'Channels: Email, Push, In-App, Content Cards, SMS, WhatsApp, Webhooks'
- REST API at rest.iad-XX.braze.com (region-specific)
- '/users/track: 50,000 req/min/workspace'
- '/messages/send: 250 req/min/workspace'
- '/transactional/send: 250 req/sec/workspace'
- Canvas Flow for advanced journey orchestration
- Predictive AI for churn / conversion likelihood
- Sage AI Copilot for marketers
- Audience Sync to ad platforms
- Data residency in US/EU/AU regions
- SCIM/SSO on Enterprise
- Webhooks for journey triggers
finops:
- has_sources: true
  method: derived
  name: Braze Finops
  primary_unit: ''
  service_category: ''
  slug: braze-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/braze.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.braze.com over HTTP requiring OAuth; 40 tools listed.
  name: Braze MCP Server
  slug: braze
modified: '2026-08-13'
name: Braze
nav: Providers
network: true
overview: 'Braze publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Catalogs > Catalog Items > Asynchronous API, Catalogs > Catalog Items > Synchronous API, Catalogs > Catalog Management > Synchronous API, and 21 more. Tagged areas include Customer Engagement, Marketing Automation, Messaging, Push Notifications, and Email.


  The Braze catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Braze''s developer surface includes authentication, documentation, support, changelog, FAQ, engineering blog, API reference, and 52 more developer resources.'
plans:
- name: Braze Plans Pricing
  plan_count: 4
  slug: braze-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 22
  name: Braze Rate Limits
  slug: braze-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Braze API Rules
  rule_count: 55
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 6
  slug: braze-rules
scopes:
- name: Braze Scopes
  scope_count: 2
  slug: braze-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: exemplar
  composite: 71.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.43
      facet: regulatory
      mean: 20.4
      score: 43.3
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 66.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.64
  coverage:
    artifact_dirs: 42
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 60.5
    developer_ergonomics: 66.9
    discoverability: 75.0
    operational_transparency: 90.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 71.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 24
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 43.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/braze/braze-2026-06-20T173643.png
security:
- kind: authentication
  name: Braze Authentication
  slug: braze-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Braze Domain Security
  slug: braze-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Braze Vulnerability Disclosure
  slug: braze-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Braze Trust Center
  slug: braze-trust-center
  summary_line: ISO 27001, SOC 2 Type 2, TISAX, HIPAA
skill_count: 4
skills:
- name: Export Braze campaign and Canvas performance
  slug: braze-export-campaign-performance
  url: https://artifacts.apis.io/braze/skills/braze-export-campaign-performance.md
- name: Manage Braze subscriptions and the preference center
  slug: braze-manage-subscriptions-and-preference-center
  url: https://artifacts.apis.io/braze/skills/braze-manage-subscriptions-and-preference-center.md
- name: Sync a Braze catalog for personalization
  slug: braze-sync-catalog-for-personalization
  url: https://artifacts.apis.io/braze/skills/braze-sync-catalog-for-personalization.md
- name: Track a user and trigger an API campaign in Braze
  slug: braze-track-user-and-trigger-campaign
  url: https://artifacts.apis.io/braze/skills/braze-track-user-and-trigger-campaign.md
slug: braze
tags:
- Customer Engagement
- Marketing Automation
- Messaging
- Push Notifications
- Email
- SMS
- Mobile
website: https://www.braze.com
---
