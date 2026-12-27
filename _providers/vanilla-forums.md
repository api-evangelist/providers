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
  - '{''url'': ''https://vanillaforums.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.higherlogic.com/vanilla/ — a different registrable domain (vanillaforums.com -> higherlogic.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 35.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The AI Processing Preferences API from Vanilla Forums — 1 operation(s) for ai processing preferences.
  name: Vanilla Forums AI Processing Preferences API
  phrasing_intents:
  - id: getAiProcessingPreferencesById
    intent: Get a user's AI processing preferences
    question: What AI processing settings does a user have?
  - id: patchAiProcessingPreferencesById
    intent: Update a user's AI processing preferences
    question: How do I turn off AI processing for a user?
  phrasing_ops: 2
  slug: vanilla-forums-ai-processing-preferences-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The AI Settings API from Vanilla Forums — 3 operation(s) for ai settings.
  name: Vanilla Forums AI Settings API
  phrasing_intents:
  - id: getAiSettingsBotShield
    intent: Get Bot Shield settings
    question: Is Bot Shield enabled on my community?
  - id: postAiSettingsBotShield
    intent: Update Bot Shield settings
    question: How do I turn Bot Shield on or off?
  - id: getAiSettingsFeatureNotificationStatus
    intent: Get AI feature notification status
    question: Are AI feature notifications turned on?
  - id: postAiSettingsFeatureNotifications
    intent: Send AI feature disclosure notifications
    question: How do I send AI feature disclosure notifications to users?
  phrasing_ops: 4
  slug: vanilla-forums-ai-settings-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The Analytics API from Vanilla Forums — 10 operation(s) for analytics.
  name: Vanilla Forums Analytics API
  phrasing_intents:
  - id: postAnalyticsAnalysis
    intent: Run an analytics query over event data
    question: How do I get a count of unique users from my analytics event collection over a time range?
  - id: getAnalyticsCatalog
    intent: Get the analytics data catalog
    question: What analytics event collections and properties are available to query?
  - id: getAnalyticsCatalogDataSources
    intent: List analytics data sources
    question: Which data sources feed my analytics events?
  - id: getAnalyticsCatalogDataSourcesByKey
    intent: Get one analytics data source
    question: What are the details of a single analytics data source?
  - id: getAnalyticsDashboardNavigation
    intent: List analytics dashboards
    question: What analytics dashboards are available in my community?
  - id: postAnalyticsDashboards
    intent: Create an analytics dashboard
    question: How do I create a new analytics dashboard?
  - id: getAnalyticsDashboards
    intent: List analytics dashboards
    question: Which analytics dashboards exist in my community?
  - id: getAnalyticsDashboardsById
    intent: Get an analytics dashboard
    question: What are the settings of one analytics dashboard?
  phrasing_ops: 13
  slug: vanilla-forums-analytics-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The Appeals API from Vanilla Forums — 2 operation(s) for appeals.
  name: Vanilla Forums Appeals API
  phrasing_intents:
  - id: postAppeals
    intent: Appeal a ban or content removal
    question: How do I appeal a ban on my account?
  - id: getAppeals
    intent: List appeals
    question: Which appeals are still open?
  - id: getAppealsById
    intent: Get an appeal
    question: What is the status of a specific appeal?
  - id: patchAppealsById
    intent: Update an appeal's status or assignment
    question: Can I close an appeal by changing its status?
  phrasing_ops: 4
  slug: vanilla-forums-appeals-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The Assets API from Vanilla Forums — 1 operation(s) for assets.
  name: Vanilla Forums Assets API
  phrasing_intents:
  - id: getAssetsEmbedScript
    intent: Get the latest embed script URL
    question: Where do I get the embed script URL for my community?
  phrasing_ops: 1
  slug: vanilla-forums-assets-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The Audit Logs API from Vanilla Forums — 2 operation(s) for audit logs.
  name: Vanilla Forums Audit Logs API
  phrasing_intents:
  - id: getAuditLogs
    intent: List audit log records
    question: Who changed settings or posted in my community recently?
  - id: getAuditLogsById
    intent: Get one audit log record
    question: What exactly happened in a specific audit log entry?
  phrasing_ops: 2
  slug: vanilla-forums-audit-logs-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The Authenticators API from Vanilla Forums — 5 operation(s) for authenticators.
  name: Vanilla Forums Authenticators API
  phrasing_intents:
  - id: getAuthenticatorTypes
    intent: List authenticator types
    question: Which login authenticator types can I set up?
  - id: getAuthenticators
    intent: List authenticators
    question: Which sign-in methods are set up on my community?
  - id: deleteAuthenticatorsById
    intent: Delete an authenticator
    question: How do I remove a sign-in method from my community?
  - id: getAuthenticatorsById
    intent: Get an authenticator
    question: How do I look up one authenticator by its ID?
  - id: patchAuthenticatorsById
    intent: Update an authenticator
    question: How do I turn an authenticator on or off?
  - id: putAuthenticatorsByIdDebug
    intent: Turn debug logging on or off for an authenticator
    question: How do I turn on debug logging for a sign-in method?
  - id: getAuthenticatorsByIdDebugLogs
    intent: Get debug logs of a login attempt
    question: How do I see the debug log attempts for an authenticator?
  phrasing_ops: 7
  slug: vanilla-forums-authenticators-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The Automation Rules API from Vanilla Forums — 3 operation(s) for automation rules.
  name: Vanilla Forums Automation Rules API
  phrasing_intents:
  - id: getAutomationRulesDispatches
    intent: List automation rule dispatches
    question: Which automation rules ran in my community and what was their status?
  - id: getAutomationRulesByAutomationRuleIDDispatches
    intent: List dispatches for one automation rule
    question: What did a specific automation rule dispatch last time?
  - id: getAutomationRulesByAutomationRuleIDDispatchesByRuleDispatchID
    intent: Get one automation rule dispatch
    question: Did a particular automation rule dispatch succeed?
  phrasing_ops: 3
  slug: vanilla-forums-automation-rules-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The Calls API from Vanilla Forums — 1 operation(s) for calls.
  name: Vanilla Forums Calls API
  phrasing_intents:
  - id: postCallsRun
    intent: Continue a callback payload from a previous call
    question: How do I keep processing a callback payload from a previous API call?
  phrasing_ops: 1
  slug: vanilla-forums-calls-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Categories API from Vanilla Forums — 6 operation(s) for categories.
  name: Vanilla Forums Categories API
  phrasing_intents:
  - id: getCategories
    intent: List discussion categories
    question: How do I list all discussion categories in my community?
  - id: postCategories
    intent: Create a discussion category
    question: How do I create a new discussion category with its own URL code?
  - id: getCategoriesSearch
    intent: Search discussion categories
    question: How do I search categories by name?
  - id: deleteCategoriesById
    intent: Delete a discussion category
    question: How do I delete a discussion category?
  - id: getCategoriesById
    intent: Get a discussion category
    question: How do I look up one discussion category by ID?
  - id: patchCategoriesById
    intent: Update a discussion category
    question: How do I rename an existing discussion category?
  - id: getCategoriesByIdEdit
    intent: Get a category for editing
    question: How do I fetch a category's current settings before editing it?
  - id: putCategoriesByIdFollow
    intent: Follow or unfollow a category
    question: How do I follow a discussion category so I get notifications?
  phrasing_ops: 10
  slug: vanilla-forums-categories-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The Collections API from Vanilla Forums — 5 operation(s) for collections.
  name: Vanilla Forums Collections API
  phrasing_intents:
  - id: getCollections
    intent: List content collections
    question: Which content collections exist in my community?
  - id: postCollections
    intent: Create a content collection
    question: How do I create a new collection to group content?
  - id: getCollectionsByResource
    intent: List collections a record belongs to
    question: Which collections contain a given discussion or comment?
  - id: putCollectionsByResource
    intent: Add a record to collections
    question: How do I add a discussion to several collections at once?
  - id: getCollectionsContentsByLocale
    intent: List collections and their contents in a locale
    question: What content is in each collection for a given locale?
  - id: getCollectionsById
    intent: Get a content collection
    question: How do I look up one collection by ID?
  - id: patchCollectionsById
    intent: Rename or update a collection
    question: Can I rename an existing collection?
  - id: deleteCollectionsById
    intent: Delete a content collection
    question: How do I delete a collection I no longer need?
  phrasing_ops: 9
  slug: vanilla-forums-collections-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Comments API from Vanilla Forums — 6 operation(s) for comments.
  name: Vanilla Forums Comments API
  phrasing_intents:
  - id: getComments
    intent: List comments in a discussion
    question: How do I list the comments in a discussion?
  - id: postComments
    intent: Post a comment to a discussion
    question: How do I post a comment to a discussion?
  - id: getCommentsSearch
    intent: Search comments
    question: How do I search comments for a keyword?
  - id: deleteCommentsById
    intent: Delete a forum comment
    question: Can I delete a comment people have already read?
  - id: getCommentsById
    intent: Get a comment
    question: How do I read one comment?
  - id: patchCommentsById
    intent: Edit a comment
    question: How do I edit a comment's text?
  - id: patchCommentsByIdAnswer
    intent: Mark a comment as the answer
    question: How do I mark a comment as the answer to a discussion?
  - id: getCommentsByIdEdit
    intent: Get a comment for editing
    question: How do I fetch a comment so I can edit it?
  phrasing_ops: 9
  slug: vanilla-forums-comments-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Config API from Vanilla Forums — 1 operation(s) for config.
  name: Vanilla Forums Config API
  phrasing_intents:
  - id: getConfig
    intent: Get the site's configuration
    question: What branding, locale and SEO settings are configured for my community?
  - id: patchConfig
    intent: Update site configuration settings
    question: How do I change the site's title, favicon and branding colors?
  phrasing_ops: 2
  slug: vanilla-forums-config-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The Conversations API from Vanilla Forums — 6 operation(s) for conversations.
  name: Vanilla Forums Conversations API
  phrasing_intents:
  - id: getConversations
    intent: List conversations a user is in
    question: How do I see all the conversations I'm participating in?
  - id: postConversations
    intent: Start a new conversation
    question: How do I start a new group conversation with several people?
  - id: getConversationsById
    intent: Get a conversation
    question: How do I read the full text of one conversation?
  - id: deleteConversationsByIdLeave
    intent: Leave a conversation
    question: How do I leave a conversation I no longer want to be part of?
  - id: getConversationsByIdParticipants
    intent: List participants in a conversation
    question: Who is in a particular conversation?
  - id: postConversationsByIdParticipants
    intent: Add participants to a conversation
    question: How do I add more people to an existing conversation?
  - id: getMessages
    intent: List messages in a conversation
    question: How do I read all the messages in one conversation?
  - id: postMessages
    intent: Post a message to a conversation
    question: How do I reply to a conversation?
  phrasing_ops: 9
  slug: vanilla-forums-conversations-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The Dashboard API from Vanilla Forums — 1 operation(s) for dashboard.
  name: Vanilla Forums Dashboard API
  phrasing_intents:
  - id: getDashboardMenus
    intent: List the dashboard navigation structure
    question: What main menu sections and links make up the dashboard?
  phrasing_ops: 1
  slug: vanilla-forums-dashboard-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Discussion Statuses API from Vanilla Forums — 3 operation(s) for discussion statuses.
  name: Vanilla Forums Discussion Statuses API
  phrasing_intents:
  - id: getDiscussionsStatuses
    intent: List discussion statuses
    question: What discussion statuses are defined in my community?
  - id: postDiscussionsStatuses
    intent: Create a discussion status
    question: How do I add a new status like 'In Progress' to discussions?
  - id: getDiscussionsStatusesById
    intent: Get a discussion status
    question: What state and scope does a particular discussion status have?
  - id: patchDiscussionsStatusesById
    intent: Update a discussion status
    question: Can I rename an existing discussion status?
  - id: deleteDiscussionsStatusesById
    intent: Delete a discussion status
    question: How do I remove a discussion status I no longer use?
  - id: putDiscussionsToggleScopedStatuses
    intent: Turn scoped statuses on or off
    question: How do I enable or disable scoped discussion statuses?
  phrasing_ops: 6
  slug: vanilla-forums-discussion-statuses-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Discussions API from Vanilla Forums — 28 operation(s) for discussions.
  name: Vanilla Forums Discussions API
  phrasing_intents:
  - id: deleteCommentsList
    intent: Delete a list of comments
    question: How do I delete several comments at once?
  - id: getDiscussions
    intent: List discussions
    question: Which discussions exist in a category?
  - id: postDiscussions
    intent: Start a discussion
    question: How do I start a new discussion in a category?
  - id: getDiscussionsBookmarked
    intent: List my bookmarked discussions
    question: Which discussions have I bookmarked?
  - id: patchDiscussionsClose
    intent: Close or reopen discussions
    question: How do I close a list of discussions?
  - id: postDiscussionsIdea
    intent: Submit an idea as a discussion
    question: How do I submit an idea as a discussion?
  - id: deleteDiscussionsList
    intent: Delete a list of discussions
    question: How do I delete several discussions at once?
  - id: patchDiscussionsMerge
    intent: Merge discussions into one
    question: How do I merge several discussions into one?
  phrasing_ops: 34
  slug: vanilla-forums-discussions-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The Drafts API from Vanilla Forums — 3 operation(s) for drafts.
  name: Vanilla Forums Drafts API
  phrasing_intents:
  - id: getDrafts
    intent: List my drafts
    question: What drafts have I saved but not published yet?
  - id: postDrafts
    intent: Create a draft
    question: How do I save a draft of a post before publishing it?
  - id: deleteDraftsById
    intent: Delete a draft
    question: How do I permanently delete a draft I no longer need?
  - id: getDraftsById
    intent: Get a draft
    question: How do I view the content of one saved draft?
  - id: patchDraftsById
    intent: Update a scheduled draft
    question: How do I change when an unscheduled draft publishes?
  - id: getDraftsByIdEdit
    intent: Get a draft for editing
    question: How do I open a draft in the editor?
  phrasing_ops: 6
  slug: vanilla-forums-drafts-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The email-templates API from Vanilla Forums — 1 operation(s) for email-templates.
  name: Vanilla Forums Email Templates API
  phrasing_intents:
  - id: getEmailTemplatesById
    intent: Get an email template
    question: What subject and body does one of my email templates have?
  - id: patchEmailTemplatesById
    intent: Update an email template
    question: Can I change the subject of an existing email template?
  - id: deleteEmailTemplatesById
    intent: Delete an email template
    question: How do I remove an email template I no longer use?
  - id: getEmailTemplates
    intent: List email templates
    question: Which email templates are active in a knowledge category?
  - id: postEmailTemplates
    intent: Create an email template
    question: How do I create a template for a welcome email that gets sent to new members?
  - id: getEmailTemplatesByIdPreview
    intent: Preview an email template
    question: Can I preview how an email template will render before sending?
  - id: postEmailTemplatesByIdSendTestEmail
    intent: Send a test email from a template
    question: How do I send a test email from a template to check it?
  phrasing_ops: 7
  slug: vanilla-forums-email-templates-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The Emails API from Vanilla Forums — 3 operation(s) for emails.
  name: Vanilla Forums Emails API
  phrasing_intents:
  - id: postEmailsPreview
    intent: Preview an email before sending
    question: How do I see what a notification email will look like before sending it?
  - id: postEmailsSendTest
    intent: Send a test email to an address
    question: How do I send a test email to myself to check the formatting?
  - id: postEmailsSendTestDigest
    intent: Send a digest email to a user's address
    question: How do I send a digest email to a user's inbox for testing?
  phrasing_ops: 3
  slug: vanilla-forums-emails-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The Exports API from Vanilla Forums — 3 operation(s) for exports.
  name: Vanilla Forums Exports API
  phrasing_intents:
  - id: getExports
    intent: List data exports
    question: Which data exports have I created?
  - id: getExportsByExportUUID
    intent: Get a data export
    question: Has my data export finished?
  - id: deleteExportsByExportUUID
    intent: Delete a data export
    question: Can I delete an old data export?
  - id: getExportsByExportUUIDDownload
    intent: Download a data export
    question: How do I download a finished data export?
  phrasing_ops: 4
  slug: vanilla-forums-exports-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Features API from Vanilla Forums — 2 operation(s) for features.
  name: Vanilla Forums Features API
  phrasing_intents:
  - id: listFeatures
    intent: List plan and usage feature settings
    question: Which plan features are enabled on my community?
  - id: getFeature
    intent: Get a plan or usage feature's settings
    question: What are the settings for a specific feature?
  phrasing_ops: 2
  slug: vanilla-forums-features-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Icons API from Vanilla Forums — 6 operation(s) for icons.
  name: Vanilla Forums Icons API
  phrasing_intents:
  - id: deleteIcons:iconUUID
    intent: Delete an icon variant
    question: How do I remove an icon variant I no longer use?
  - id: getIconsActive
    intent: List the active icon variants
    question: Which icon variants are currently active?
  - id: getIconsByName
    intent: Find icon variants by name
    question: How do I find all variants of an icon by its name?
  - id: postIconsOverride
    intent: Create or replace icon variants
    question: How do I add new icon variants and make them active?
  - id: postIconsRestore
    intent: Restore existing icon revisions
    question: How do I bring back old icon variants that were deactivated?
  - id: getIconsSystem
    intent: List all system icons
    question: Which icons are built into the platform?
  phrasing_ops: 6
  slug: vanilla-forums-icons-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The Job Queue API from Vanilla Forums — 2 operation(s) for job queue.
  name: Vanilla Forums Job Queue API
  phrasing_intents:
  - id: patchJobQueueFeedback
    intent: Track feedback on jobs in the queue
    question: How do I report feedback on jobs that ran in the queue?
  - id: postJobQueueHealthCheck
    intent: Trigger a health check on the job queue
    question: Can I trigger a health check on the job queue?
  phrasing_ops: 2
  slug: vanilla-forums-job-queue-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Locales API from Vanilla Forums — 2 operation(s) for locales.
  name: Vanilla Forums Locales API
  phrasing_intents:
  - id: getLocales
    intent: List enabled site locales
    question: Which languages are enabled on my community site?
  - id: postLocales
    intent: Create a new locale
    question: How do I add a new language to my community?
  - id: getLocalesByLocale
    intent: Get a single locale
    question: What settings does one specific locale have?
  - id: patchLocalesByLocale
    intent: Update an existing locale
    question: How do I change the settings of a locale that already exists?
  phrasing_ops: 4
  slug: vanilla-forums-locales-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The Media API from Vanilla Forums — 11 operation(s) for media.
  name: Vanilla Forums Media API
  phrasing_intents:
  - id: getMedia
    intent: List uploaded media files
    question: Which images and files have been uploaded to my community?
  - id: postMedia
    intent: Upload a file to the media library
    question: How do I upload an image or document to the community media library?
  - id: deleteMediaByUrl
    intent: Delete a media file by its URL
    question: How do I remove a file from the media library using its URL?
  - id: getMediaByUrl
    intent: Look up a media file by its URL
    question: Can I find a media item when I only have its URL?
  - id: deleteMediaList
    intent: Delete several images by ID
    question: How do I permanently delete a batch of media files by their IDs?
  - id: deleteMediaListByUrl
    intent: Delete several images by URL
    question: Can I purge a list of media by the URLs they were uploaded from?
  - id: postMediaScrape
    intent: Scrape metadata from a URL
    question: Can I fetch a thumbnail and title for a link before posting it?
  - id: postMediaUploadSessionCompleteByUploadSessionID
    intent: Finish a chunked upload session
    question: How do I confirm a large file upload that was split into chunks?
  phrasing_ops: 15
  slug: vanilla-forums-media-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The Moderation Messages API from Vanilla Forums — 3 operation(s) for moderation messages.
  name: Vanilla Forums Moderation Messages API
  phrasing_intents:
  - id: postModerationMessages
    intent: Post a moderation message
    question: How do I show a banner message to users on a category page?
  - id: getModerationMessages
    intent: List moderation messages
    question: What moderation messages are enabled on my community?
  - id: getModerationMessagesById
    intent: Get a moderation message
    question: What does a specific moderation message say?
  - id: patchModerationMessagesById
    intent: Edit a moderation message
    question: Can I change the text of an existing moderation message?
  - id: deleteModerationMessagesById
    intent: Delete a moderation message
    question: How do I remove a moderation message from my community?
  - id: putModerationMessagesByIdDismiss
    intent: Dismiss a moderation message for me
    question: How do I hide a moderation message for just my session?
  phrasing_ops: 6
  slug: vanilla-forums-moderation-messages-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The Notification Preferences API from Vanilla Forums — 2 operation(s) for notification preferences.
  name: Vanilla Forums Notification Preferences API
  phrasing_intents:
  - id: getNotificationPreferencesSchema
    intent: Get the notification preferences schema
    question: What notification preferences can a user choose from?
  - id: getNotificationPreferencesById
    intent: Get a user's notification preferences
    question: Which notifications is a user currently subscribed to?
  - id: patchNotificationPreferencesById
    intent: Update a user's notification preferences
    question: How do I turn off email notifications for a user?
  phrasing_ops: 3
  slug: vanilla-forums-notification-preferences-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The Notifications API from Vanilla Forums — 3 operation(s) for notifications.
  name: Vanilla Forums Notifications API
  phrasing_intents:
  - id: getNotifications
    intent: List my notifications
    question: What new notifications have I received in Vanilla?
  - id: patchNotifications
    intent: Mark all my community notifications read
    question: How do I clear all unread notifications in Vanilla Forums?
  - id: getNotificationsById
    intent: Get one notification
    question: What does a specific notification say?
  - id: patchNotificationsById
    intent: Mark one notification read
    question: How do I mark a single notification as read?
  - id: putNotificationsByIdRead
    intent: Mark one notification read (PUT)
    question: Is there a PUT endpoint that marks a notification read?
  phrasing_ops: 5
  slug: vanilla-forums-notifications-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Polls API from Vanilla Forums — 4 operation(s) for polls.
  name: Vanilla Forums Polls API
  phrasing_intents:
  - id: getPolls
    intent: List polls
    question: What polls have been created in my community?
  - id: postPolls
    intent: Create a poll
    question: How do I create a poll in a discussion?
  - id: deletePollsById
    intent: Delete a poll
    question: Can I delete a poll from the community?
  - id: getPollsById
    intent: Get a poll
    question: What are the details of a specific poll?
  - id: deletePollsByIdVote
    intent: Delete a poll vote
    question: How do I take back a vote on a poll?
  - id: postPollsByIdVote
    intent: Vote on a poll option
    question: How do I vote for an option in a poll?
  - id: getPollsByIdVotes
    intent: List votes on a poll
    question: Who voted for each option in a poll?
  phrasing_ops: 7
  slug: vanilla-forums-polls-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The Posts API from Vanilla Forums — 1 operation(s) for posts.
  name: Vanilla Forums Posts API
  phrasing_intents:
  - id: getPosts
    intent: List posts a role can see
    question: Which posts can a given role read?
  phrasing_ops: 1
  slug: vanilla-forums-posts-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The Product Messages API from Vanilla Forums — 4 operation(s) for product messages.
  name: Vanilla Forums Product Messages API
  phrasing_intents:
  - id: getProductMessage
    intent: Get a product message
    question: What does a specific product message say?
  - id: listProductMessages
    intent: List product messages
    question: Which product messages are waiting for me?
  - id: dismissAllProductMessages
    intent: Dismiss all product messages
    question: How do I clear every product message at once?
  - id: dismissProductMessage
    intent: Dismiss one product message
    question: How do I dismiss a single product message?
  phrasing_ops: 4
  slug: vanilla-forums-product-messages-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Profile Fields API from Vanilla Forums — 3 operation(s) for profile fields.
  name: Vanilla Forums Profile Fields API
  phrasing_intents:
  - id: getProfileFields
    intent: List profile fields
    question: Which profile fields are enabled on my community?
  - id: postProfileFields
    intent: Create a profile field
    question: How do I add a new field to my community's profile form?
  - id: putProfileFieldsSorts
    intent: Reorder profile fields
    question: How do I change the order profile fields appear in?
  - id: getProfileFieldsByApiName
    intent: Get a profile field
    question: What are the settings of one profile field?
  - id: patchProfileFieldsByApiName
    intent: Update a profile field
    question: How do I rename an existing profile field?
  - id: deleteProfileFieldsByApiName
    intent: Delete a profile field
    question: How do I remove a custom profile field from my community?
  phrasing_ops: 6
  slug: vanilla-forums-profile-fields-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Ranks API from Vanilla Forums — 3 operation(s) for ranks.
  name: Vanilla Forums Ranks API
  phrasing_intents:
  - id: getRanks
    intent: List user ranks
    question: What ranks are defined in my community?
  - id: postRanks
    intent: Add a new user rank
    question: How do I create a new rank for my community?
  - id: deleteRanksById
    intent: Delete a user rank
    question: How do I remove a rank from my community?
  - id: getRanksById
    intent: Get a user rank
    question: What level and title does a particular rank have?
  - id: patchRanksById
    intent: Edit a user rank
    question: Can I change the title or level of an existing rank?
  - id: getRanksByIdEdit
    intent: Get a rank for editing
    question: What does a rank look like when I open it to edit?
  phrasing_ops: 6
  slug: vanilla-forums-ranks-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The Reactions API from Vanilla Forums — 3 operation(s) for reactions.
  name: Vanilla Forums Reactions API
  phrasing_intents:
  - id: getReactions
    intent: List reaction types
    question: What reaction types are available in my community?
  - id: getReactionsEditByUrlCode
    intent: Get a reaction type for editing
    question: How do I edit an existing reaction type?
  - id: getReactionsByUrlCode
    intent: Get a reaction type
    question: What does a specific reaction type do?
  - id: patchReactionsByUrlCode
    intent: Update a reaction type
    question: How do I rename or reposition an emoji reaction type?
  phrasing_ops: 4
  slug: vanilla-forums-reactions-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The Reports & Escalations API from Vanilla Forums — 14 operation(s) for reports & escalations.
  name: Vanilla Forums Reports & Escalations API
  phrasing_intents:
  - id: postEscalations
    intent: Escalate a reported post to moderation
    question: How do I escalate a reported post to a moderator?
  - id: getEscalations
    intent: List content escalations
    question: Which reported posts have been escalated to moderation?
  - id: getEscalations:escalationID
    intent: Get an escalation
    question: What is the status of a specific escalation?
  - id: patchEscalations:escalationID
    intent: Update an escalation
    question: How do I reassign an escalation to another moderator?
  - id: getEscalationsLog
    intent: List escalation log entries
    question: Who escalated a post and when?
  - id: getEscalationsLog:escalationLogID
    intent: Get an escalation log entry
    question: What happened in a specific escalation log entry?
  - id: getEscalationsLookupAssignee
    intent: Find users who could be assigned an escalation
    question: Which moderators could be assigned to an escalation?
  - id: getReportReasons
    intent: List report reasons
    question: What reasons can users report content for?
  phrasing_ops: 20
  slug: vanilla-forums-reports-escalations-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The Resources API from Vanilla Forums — 3 operation(s) for resources.
  name: Vanilla Forums Resources API
  phrasing_intents:
  - id: getResources
    intent: List the site's resources
    question: What resources are available on my site?
  - id: deleteResourcesDirtyRecordsByRecordType
    intent: Delete dirty records for a resource type
    question: How do I clean up stale dirty records for a resource type?
  - id: getResourcesByRecordType
    intent: Get a resource type's details
    question: What are the details of a resource type?
  phrasing_ops: 3
  slug: vanilla-forums-resources-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The Rich API from Vanilla Forums — 1 operation(s) for rich.
  name: Vanilla Forums Rich API
  phrasing_intents:
  - id: postRichQuote
    intent: Render quoted text as rich HTML
    question: How do I turn a plain quote into rich HTML for a post?
  phrasing_ops: 1
  slug: vanilla-forums-rich-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The Role Requests API from Vanilla Forums — 4 operation(s) for role requests.
  name: Vanilla Forums Role Requests API
  phrasing_intents:
  - id: postRoleRequestsApplications
    intent: Apply for a role
    question: How do I apply for a moderator or admin role?
  - id: getRoleRequestsApplications
    intent: List role applications
    question: Who has applied for a role in my community?
  - id: getRoleRequestsApplicationsById
    intent: Get a role application
    question: What did a specific user say in their role application?
  - id: patchRoleRequestsApplicationsById
    intent: Update a role application
    question: Can I change the status of a role application?
  - id: deleteRoleRequestsApplicationsById
    intent: Delete a role application
    question: Can I withdraw a role application I submitted?
  - id: putRoleRequestsMetas
    intent: Add or update a role request meta definition
    question: How do I add a new role request type?
  - id: getRoleRequestsMetas
    intent: List role request meta definitions
    question: What role request types are configured in my community?
  - id: getRoleRequestsMetasByTypeByRoleID
    intent: Get a role request meta definition
    question: What text is shown to users applying for a role?
  phrasing_ops: 9
  slug: vanilla-forums-role-requests-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The Roles API from Vanilla Forums — 4 operation(s) for roles.
  name: Vanilla Forums Roles API
  phrasing_intents:
  - id: getRoles
    intent: List roles
    question: What roles exist in my community?
  - id: postRoles
    intent: Create a role
    question: How do I create a role for a group of email domains?
  - id: deleteRolesById
    intent: Delete a role
    question: How do I remove a role I no longer need?
  - id: getRolesById
    intent: Get a role
    question: What permissions does a specific role have?
  - id: patchRolesById
    intent: Update a role
    question: How do I change the permissions on an existing role?
  - id: getRolesByIdEdit
    intent: Get a role for editing
    question: What does a role look like when I open it to edit?
  - id: patchRolesByIdPermissions
    intent: Update permissions on a role
    question: Can I add individual permissions to a role?
  - id: putRolesByIdPermissions
    intent: Overwrite all permissions for a role
    question: How do I clear every permission on a role and replace the whole set at once?
  phrasing_ops: 8
  slug: vanilla-forums-roles-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Rules API from Vanilla Forums — 2 operation(s) for rules.
  name: Vanilla Forums Rules API
  phrasing_intents:
  - id: getRules
    intent: List community rules
    question: What rules apply to my community?
  - id: postRules
    intent: Create a community rule
    question: How do I add a new rule to my community?
  - id: deleteRulesById
    intent: Delete a community rule
    question: How do I remove a rule from my community?
  - id: getRulesById
    intent: Get a community rule
    question: What does one specific rule say?
  - id: patchRulesById
    intent: Update a community rule
    question: How do I change the name or description of a rule?
  phrasing_ops: 5
  slug: vanilla-forums-rules-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Search API from Vanilla Forums — 1 operation(s) for search.
  name: Vanilla Forums Search API
  phrasing_intents:
  - id: getSearch
    intent: Search community records
    question: How do I search discussions and comments in a category?
  phrasing_ops: 1
  slug: vanilla-forums-search-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The Sessions API from Vanilla Forums — 1 operation(s) for sessions.
  name: Vanilla Forums Sessions API
  phrasing_intents:
  - id: getSessions
    intent: List a user's sessions
    question: Which sessions are still valid for a user?
  - id: deleteSessions
    intent: End a user's session
    question: How do I log a user out of one session?
  phrasing_ops: 2
  slug: vanilla-forums-sessions-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The Site Totals API from Vanilla Forums — 1 operation(s) for site totals.
  name: Vanilla Forums Site Totals API
  phrasing_intents:
  - id: getSiteTotals
    intent: Get site-wide community totals
    question: How many members, posts and discussions does my community have?
  phrasing_ops: 1
  slug: vanilla-forums-site-totals-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The Statistics API from Vanilla Forums — 1 operation(s) for statistics.
  name: Vanilla Forums Statistics API
  phrasing_intents:
  - id: postTick
    intent: Record a page view for analytics
    question: How do I send a page view hit so it shows up in my stats?
  phrasing_ops: 1
  slug: vanilla-forums-statistics-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The Statuses (Deprecated) API from Vanilla Forums — 3 operation(s) for statuses (deprecated).
  name: Vanilla Forums Statuses (Deprecated) API
  phrasing_intents:
  - id: getStatuses
    intent: List idea statuses
    question: What idea statuses are available for my community?
  - id: postStatuses
    intent: Create an idea status
    question: How do I add a new status like Open or Closed for ideas?
  - id: deleteStatusesById
    intent: Delete an idea status
    question: How do I remove a status that no one uses?
  - id: getStatusesById
    intent: Get one idea status
    question: What state and name does a particular idea status have?
  - id: patchStatusesById
    intent: Update an idea status
    question: Can I rename an existing idea status?
  - id: getStatusesByIdEdit
    intent: Get editable fields for an idea status
    question: Which fields of an idea status can I edit?
  phrasing_ops: 6
  slug: vanilla-forums-statuses-deprecated-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Tags API from Vanilla Forums — 4 operation(s) for tags.
  name: Vanilla Forums Tags API
  phrasing_intents:
  - id: getTags
    intent: List discussion tags
    question: How do I list all tags in my community?
  - id: postTags
    intent: Add a discussion tag
    question: How do I create a new tag for discussions?
  - id: getTagsById
    intent: Get a discussion tag
    question: What are the details of one tag?
  - id: patchTagsById
    intent: Update a discussion tag
    question: How do I rename or re-parent an existing tag?
  - id: deleteTagsById
    intent: Delete a discussion tag
    question: How do I delete a tag?
  - id: getTagsByIdDeleteInfo
    intent: Preview the impact of deleting a tag
    question: What would happen if I deleted a tag?
  - id: getTagsByIdPreferencesByUserID
    intent: Get a user's tag preferences
    question: Which tags is a user following?
  - id: patchTagsByIdPreferencesByUserID
    intent: Set a user's tag preferences
    question: How do I make a user follow a tag by email?
  phrasing_ops: 8
  slug: vanilla-forums-tags-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  conformant_ops: 7
  description: The Theme Assets API from Vanilla Forums — 12 operation(s) for theme assets.
  name: Vanilla Forums Theme Assets API
  phrasing_intents:
  - id: getThemesByThemeIDAssetsFooter
    intent: Get a theme's footer asset
    question: How do I read the footer asset of a theme?
  - id: putThemesByThemeIDAssetsFooter
    intent: Set a theme's footer asset
    question: How do I upload a footer asset to a theme?
  - id: deleteThemesByThemeIDAssetsFooter
    intent: Delete a theme's footer asset
    question: How do I remove the footer asset from a theme?
  - id: getThemesByThemeIDAssetsFooterHtml
    intent: Get a theme's footer HTML
    question: How do I get the footer HTML of a theme?
  - id: putThemesByThemeIDAssetsFooterHtml
    intent: Set a theme's footer HTML
    question: How do I upload footer HTML to a theme?
  - id: getThemesByThemeIDAssetsHeader
    intent: Get a theme's header asset
    question: How do I read the header asset of a theme?
  - id: putThemesByThemeIDAssetsHeader
    intent: Set a theme's header asset
    question: How do I upload a header asset to a theme?
  - id: deleteThemesByThemeIDAssetsHeader
    intent: Delete a theme's header asset
    question: How do I remove the header asset from a theme?
  phrasing_ops: 32
  slug: vanilla-forums-theme-assets-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Themes API from Vanilla Forums — 5 operation(s) for themes.
  name: Vanilla Forums Themes API
  phrasing_intents:
  - id: getThemes
    intent: List all themes
    question: Which themes are available to install?
  - id: postThemes
    intent: Create a theme
    question: How do I create a new theme with a parent template?
  - id: getThemesCurrent
    intent: Get the current theme
    question: What theme is currently active?
  - id: putThemesCurrent
    intent: Set the current theme
    question: How do I make a theme the active theme?
  - id: putThemesPreview
    intent: Preview a theme in my session
    question: Can I preview a theme without making it live?
  - id: getThemesByThemeID
    intent: Get a theme
    question: How do I look up one theme by its slug?
  - id: patchThemesByThemeID
    intent: Rename or update a theme
    question: Can I rename a theme?
  - id: deleteThemesByThemeID
    intent: Delete a theme
    question: How do I delete a theme?
  phrasing_ops: 9
  slug: vanilla-forums-themes-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The Tokens API from Vanilla Forums — 4 operation(s) for tokens.
  name: Vanilla Forums Tokens API
  phrasing_intents:
  - id: getTokens
    intent: List my access tokens
    question: Which access tokens have I issued?
  - id: postTokens
    intent: Issue a new access token
    question: How do I issue a new access token for my app?
  - id: postTokensOauth
    intent: Exchange an OAuth token for a Vanilla token
    question: How do I turn my OAuth access token into a Vanilla access token?
  - id: postTokensRoles
    intent: Get a JWT with my roles
    question: Can I get a JWT that carries my roles without exposing my identity?
  - id: deleteTokensById
    intent: Revoke an access token
    question: How do I revoke an access token I no longer need?
  - id: getTokensById
    intent: Reveal a usable access token
    question: How do I get the actual token value for a token ID?
  phrasing_ops: 6
  slug: vanilla-forums-tokens-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The Translations API from Vanilla Forums — 4 operation(s) for translations.
  name: Vanilla Forums Translations API
  phrasing_intents:
  - id: getLocalesTranslationsByLocale
    intent: Get all application translation strings for a locale
    question: What text strings are available in a given language?
  - id: getLocalesTranslations{locale}Js
    intent: Get a language pack as JavaScript
    question: How do I load the translated texts for a locale into a browser?
  - id: getTranslationsByResourceUrlCode
    intent: Get translations for a resource
    question: What translations exist for a specific resource?
  - id: patchTranslationsByResourceUrlCode
    intent: Add or update translations for a resource
    question: How do I add new translations to a resource?
  - id: patchTranslationsByResourceUrlCodeRemove
    intent: Remove translations for a page
    question: How do I remove a language translation from a page?
  phrasing_ops: 5
  slug: vanilla-forums-translations-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The User Mentions API from Vanilla Forums — 2 operation(s) for user mentions.
  name: Vanilla Forums User Mentions API
  phrasing_intents:
  - id: getUserMentionsUsersByUserID
    intent: List a user's mentions
    question: Which users mentioned a given member in posts?
  - id: postUserMentionsByIdAnonymize
    intent: Anonymize a user's mentions
    question: How do I scrub mentions of a user who left?
  phrasing_ops: 2
  slug: vanilla-forums-user-mentions-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The User Notes API from Vanilla Forums — 7 operation(s) for user notes.
  name: Vanilla Forums User Notes API
  phrasing_intents:
  - id: getUserNotes
    intent: List user notes and warnings
    question: How do I see all notes and warnings on a user?
  - id: getUserNotesNotes
    intent: List user notes
    question: Where can I read the notes I've written on users?
  - id: postUserNotesNotes
    intent: Add a user note
    question: How do I write a note on a user's profile?
  - id: getUserNotesNotesById
    intent: Get a user note by ID
    question: What does a specific user note say?
  - id: patchUserNotesNotesById
    intent: Edit a user note
    question: Can I change the text of a note I already wrote?
  - id: deleteUserNotesNotesById
    intent: Delete a user note
    question: How do I remove a note I wrote on a user?
  - id: getUserNotesWarningform
    intent: Get the warning form schema
    question: What fields does the warning form require?
  - id: getUserNotesWarnings
    intent: List user warnings
    question: Who has been warned in my community?
  phrasing_ops: 12
  slug: vanilla-forums-user-notes-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Users API from Vanilla Forums — 16 operation(s) for users.
  name: Vanilla Forums Users API
  phrasing_intents:
  - id: getUsers
    intent: List users
    question: How do I find users who haven't been active in a while?
  - id: postUsers
    intent: Create a user
    question: How do I add a new member to my community with a password?
  - id: getUsersByNames
    intent: Search users by name
    question: How do I find users whose name starts with a given string?
  - id: getUsersLeaders
    intent: Get the community leaderboard
    question: Who are the top members by reputation points?
  - id: getUsersMe
    intent: Get my own user profile
    question: How do I see my own user profile?
  - id: getUsersMeCounts
    intent: Get my menu counts
    question: How many unread notifications and messages do I have?
  - id: postUsersRegister
    intent: Submit a new user registration
    question: How does a new member sign up for my community?
  - id: postUsersRequestPassword
    intent: Request a password reset
    question: How do I send a user a password reset link?
  phrasing_ops: 21
  slug: vanilla-forums-users-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Widgets API from Vanilla Forums — 2 operation(s) for widgets.
  name: Vanilla Forums Widgets API
  phrasing_intents:
  - id: getWidgets
    intent: List all registered widgets
    question: Which widgets are registered in my community?
  - id: getWidgetsByName
    intent: Look up a widget by name
    question: How do I fetch a widget I registered by its name?
  phrasing_ops: 2
  slug: vanilla-forums-widgets-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The Add Ons API from Vanilla Forums — 2 operation(s) for add ons.
  name: Vanilla Forums Add Ons API
  phrasing_intents:
  - id: getAddons
    intent: List installed add-ons
    question: Which add-ons are installed on my community?
  - id: getAddonsByAddonID
    intent: Get an add-on
    question: How do I check whether a specific add-on is enabled?
  - id: patchAddonsByAddonID
    intent: Enable or disable an add-on
    question: How do I turn an add-on on or off?
  phrasing_ops: 3
  slug: vanilla-forums-add-ons-api
- baseURL: https://open.vanillaforums.com/api/v2
  baseurl_source: declared
  description: The Data Source API from Vanilla Forums — 3 operation(s) for data source.
  name: Vanilla Forums Data Source API
  phrasing_intents:
  - id: getDataSources
    intent: List data sources for widgets
    question: Which data sources are configured for my widgets?
  - id: postDataSources
    intent: Create a data source
    question: How do I add a new data source for my widgets?
  - id: postDataSourcesProxyCall
    intent: Proxy a call through a data source
    question: How do I call an external API through a configured data source?
  - id: getDataSourcesByDataSourceID
    intent: Get a data source
    question: What base URL and authentication does a given data source use?
  - id: deleteDataSourcesByDataSourceID
    intent: Delete a data source
    question: How do I remove a data source I no longer use?
  - id: patchDataSourcesByDataSourceID
    intent: Update a data source
    question: How do I change the base URL of an existing data source?
  phrasing_ops: 6
  slug: vanilla-forums-data-source-api
artifact_total: 126
asyncapis:
- description: ''
  name: Vanilla Forums Webhooks
  slug: vanilla-forums-webhooks
collections:
- collection_type: open
  name: Vanilla Addons API
  slug: open-vanilla-forums-addons-api
- collection_type: open
  name: Vanilla Addons AI Processing Preferences API
  slug: open-vanilla-forums-ai-processing-preferences-api
- collection_type: open
  name: Vanilla Addons AI Settings API
  slug: open-vanilla-forums-ai-settings-api
- collection_type: open
  name: Vanilla Addons Analytics API
  slug: open-vanilla-forums-analytics-api
- collection_type: open
  name: Vanilla Addons Appeals API
  slug: open-vanilla-forums-appeals-api
- collection_type: open
  name: Vanilla Addons Assets API
  slug: open-vanilla-forums-assets-api
- collection_type: open
  name: Vanilla Addons Audit Logs API
  slug: open-vanilla-forums-audit-logs-api
- collection_type: open
  name: Vanilla Addons Authenticators API
  slug: open-vanilla-forums-authenticators-api
- collection_type: open
  name: Vanilla Addons Automation Rules API
  slug: open-vanilla-forums-automation-rules-api
- collection_type: open
  name: Vanilla Addons Calls API
  slug: open-vanilla-forums-calls-api
- collection_type: open
  name: Vanilla Addons Categories API
  slug: open-vanilla-forums-categories-api
- collection_type: open
  name: Vanilla Addons Collections API
  slug: open-vanilla-forums-collections-api
- collection_type: open
  name: Vanilla Addons Comments API
  slug: open-vanilla-forums-comments-api
- collection_type: open
  name: Vanilla Addons Config API
  slug: open-vanilla-forums-config-api
- collection_type: open
  name: Vanilla Addons Conversations API
  slug: open-vanilla-forums-conversations-api
- collection_type: open
  name: Vanilla Addons Dashboard API
  slug: open-vanilla-forums-dashboard-api
- collection_type: open
  name: Vanilla Addons DataSource API
  slug: open-vanilla-forums-datasource-api
- collection_type: open
  name: Vanilla Addons Discussion Statuses API
  slug: open-vanilla-forums-discussion-statuses-api
- collection_type: open
  name: Vanilla Addons Discussions API
  slug: open-vanilla-forums-discussions-api
- collection_type: open
  name: Vanilla Addons Drafts API
  slug: open-vanilla-forums-drafts-api
- collection_type: open
  name: Vanilla Addons email-templates API
  slug: open-vanilla-forums-email-templates-api
- collection_type: open
  name: Vanilla Addons Emails API
  slug: open-vanilla-forums-emails-api
- collection_type: open
  name: Vanilla Addons emailTemplates API
  slug: open-vanilla-forums-emailtemplates-api
- collection_type: open
  name: Vanilla Addons Exports API
  slug: open-vanilla-forums-exports-api
- collection_type: open
  name: Vanilla Addons Features API
  slug: open-vanilla-forums-features-api
- collection_type: open
  name: Vanilla Addons Icons API
  slug: open-vanilla-forums-icons-api
- collection_type: open
  name: Vanilla Addons Job Queue API
  slug: open-vanilla-forums-job-queue-api
- collection_type: open
  name: Vanilla Addons Locales API
  slug: open-vanilla-forums-locales-api
- collection_type: open
  name: Vanilla Addons Media API
  slug: open-vanilla-forums-media-api
- collection_type: open
  name: Vanilla Addons Moderation Messages API
  slug: open-vanilla-forums-moderation-messages-api
- collection_type: open
  name: Vanilla Addons Notification Preferences API
  slug: open-vanilla-forums-notification-preferences-api
- collection_type: open
  name: Vanilla Addons Notifications API
  slug: open-vanilla-forums-notifications-api
- collection_type: open
  name: Vanilla Addons Polls API
  slug: open-vanilla-forums-polls-api
- collection_type: open
  name: Vanilla Addons Posts API
  slug: open-vanilla-forums-posts-api
- collection_type: open
  name: Vanilla Addons Product Messages API
  slug: open-vanilla-forums-product-messages-api
- collection_type: open
  name: Vanilla Addons Profile Fields API
  slug: open-vanilla-forums-profile-fields-api
- collection_type: open
  name: Vanilla Addons Ranks API
  slug: open-vanilla-forums-ranks-api
- collection_type: open
  name: Vanilla Addons Reactions API
  slug: open-vanilla-forums-reactions-api
- collection_type: open
  name: Vanilla Addons Reports & Escalations API
  slug: open-vanilla-forums-reports-escalations-api
- collection_type: open
  name: Vanilla Addons Resources API
  slug: open-vanilla-forums-resources-api
- collection_type: open
  name: Vanilla Addons Rich API
  slug: open-vanilla-forums-rich-api
- collection_type: open
  name: Vanilla Addons Role Requests API
  slug: open-vanilla-forums-role-requests-api
- collection_type: open
  name: Vanilla Addons Roles API
  slug: open-vanilla-forums-roles-api
- collection_type: open
  name: Vanilla Addons Rules API
  slug: open-vanilla-forums-rules-api
- collection_type: open
  name: Vanilla Addons Search API
  slug: open-vanilla-forums-search-api
- collection_type: open
  name: Vanilla Addons Sessions API
  slug: open-vanilla-forums-sessions-api
- collection_type: open
  name: Vanilla Addons Site Totals API
  slug: open-vanilla-forums-site-totals-api
- collection_type: open
  name: Vanilla Addons Statistics API
  slug: open-vanilla-forums-statistics-api
- collection_type: open
  name: Vanilla Addons Statuses (Deprecated) API
  slug: open-vanilla-forums-statuses-deprecated-api
- collection_type: open
  name: Vanilla Addons Tags API
  slug: open-vanilla-forums-tags-api
- collection_type: open
  name: Vanilla Addons Theme Assets API
  slug: open-vanilla-forums-theme-assets-api
- collection_type: open
  name: Vanilla Addons Themes API
  slug: open-vanilla-forums-themes-api
- collection_type: open
  name: Vanilla Addons Tokens API
  slug: open-vanilla-forums-tokens-api
- collection_type: open
  name: Vanilla Addons Translations API
  slug: open-vanilla-forums-translations-api
- collection_type: open
  name: Vanilla Addons User Mentions API
  slug: open-vanilla-forums-user-mentions-api
- collection_type: open
  name: Vanilla Addons User Notes API
  slug: open-vanilla-forums-user-notes-api
- collection_type: open
  name: Vanilla Addons Users API
  slug: open-vanilla-forums-users-api
- collection_type: open
  name: Vanilla Addons Widgets API
  slug: open-vanilla-forums-widgets-api
common:
- group: commercial
  href: https://artifacts.apis.io/vanilla-forums/plans/vanilla-forums-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vanilla-forums-plans-pricing.yml
- group: other
  title: Higher Logic
  type: ParentCompany
  url: https://higherlogic.com/
- group: other
  href: https://artifacts.apis.io/vanilla-forums/capabilities/vanilla-forums-capability-edges.yml
  title: Vanilla Forums Business Capability Map
  type: CapabilityMap
  url: capabilities/vanilla-forums-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/vanilla-forums/overlays/vanilla-forums-vanilla-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vanilla-forums-vanilla-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://vanillaforums.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://success.vanillaforums.com/kb/categories/97-api-and-webhooks
- group: docs
  title: ''
  type: Documentation
  url: https://success.vanillaforums.com/kb
- group: docs
  title: ''
  type: APIReference
  url: https://success.vanillaforums.com/kb/articles/1842-api-v2-endpoints
- group: start
  title: ''
  type: GettingStarted
  url: https://success.vanillaforums.com/kb/articles/40-api-v2-overview
- group: operate
  title: ''
  type: Support
  url: https://success.vanillaforums.com/
- group: company
  title: ''
  type: Blog
  url: https://www.higherlogic.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vanilla
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vanillaforums.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.higherlogic.com/vanilla-packages/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.higherlogic.com/legal/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.higherlogic.com/legal/
- group: start
  title: ''
  type: Login
  url: https://success.vanillaforums.com/entry/signin
- group: operate
  href: https://artifacts.apis.io/vanilla-forums/changelog/vanilla-forums-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vanilla-forums-changelog.yml
- group: build
  href: https://artifacts.apis.io/vanilla-forums/packages/vanilla-forums-packages.yml
  title: ''
  type: Packages
  url: packages/vanilla-forums-packages.yml
- group: build
  href: https://artifacts.apis.io/vanilla-forums/packages/vanilla-forums-packages.yml
  title: ''
  type: SDKs
  url: packages/vanilla-forums-packages.yml
- group: agent
  href: https://artifacts.apis.io/vanilla-forums/well-known/vanilla-forums-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vanilla-forums-well-known.yml
- group: agent
  href: https://artifacts.apis.io/vanilla-forums/mcp/vanilla-forums-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vanilla-forums-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vanilla-forums/llms/vanilla-forums-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vanilla-forums-llms.txt
- group: design
  href: https://artifacts.apis.io/vanilla-forums/conformance/vanilla-forums-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vanilla-forums-conformance.yml
- group: design
  href: https://artifacts.apis.io/vanilla-forums/errors/vanilla-forums-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vanilla-forums-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vanilla-forums/lifecycle/vanilla-forums-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vanilla-forums-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/vanilla-forums/authentication/vanilla-forums-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vanilla-forums-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vanilla-forums/security/vanilla-forums-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vanilla-forums-domain-security.yml
- group: design
  href: https://artifacts.apis.io/vanilla-forums/conventions/vanilla-forums-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vanilla-forums-conventions.yml
- group: operate
  href: https://artifacts.apis.io/vanilla-forums/rate-limits/vanilla-forums-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vanilla-forums-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/vanilla-forums/asyncapi/vanilla-forums-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vanilla-forums-webhooks.yml
- group: design
  href: https://artifacts.apis.io/vanilla-forums/data-model/vanilla-forums-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vanilla-forums-data-model.yml
- group: agent
  href: https://artifacts.apis.io/vanilla-forums/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/vanilla-forums/privacy/vanilla-forums-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vanilla-forums-privacy-policy.yml
created: '2026-07-17'
description: Vanilla Forums is the cloud community-forum platform now sold as Higher Logic Vanilla, powering B2B/B2C customer communities and association member communities. Every Vanilla community serves a REST API (API v2) at /api/v2 with a per-site OpenAPI 3 description, personal-access-token and JWT bearer authentication, short-lived cacheable role tokens, webhooks with HMAC-signed deliveries, CSV export, and an official MCP server (launched May 2026) that connects AI tools like ChatGPT, Claude, and Cursor to live community data. Originally a Techstars-backed open source project, Vanilla was acquired by Higher Logic in 2021.
finops:
- has_sources: true
  method: derived
  name: Vanilla Forums Finops
  primary_unit: ''
  service_category: ''
  slug: vanilla-forums-finops
  template: true
image: https://github.com/vanilla.png
layout: provider
mcp_servers:
- description: Higher Logic Vanilla operates an official MCP server ("Vanilla MCP"), announced May 26, 2026. It gives customers a native Model Context Protocol connection between their Vanilla community and AI tools
  name: Vanilla Forums MCP Server
  slug: vanilla-mcp
modified: '2026-07-21'
name: Vanilla Forums
nav: Providers
network: true
overview: 'Vanilla Forums publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 57 APIs, including AI Processing Preferences API, AI Settings API, Analytics API, and 54 more. Tagged areas include Community, Forums, Community Management, Webhook, and Customer Experience.


  The Vanilla Forums catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Vanilla Forums'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, changelog, and 27 more developer resources.'
plans:
- name: Vanilla Forums Plans Pricing
  plan_count: 3
  slug: vanilla-forums-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 3
  name: Vanilla Forums Rate Limits
  slug: vanilla-forums-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Vanilla Forums API Rules
  rule_count: 42
  severity_counts:
    error: 24
    hint: 0
    info: 3
    warn: 15
  slug: vanilla-forums-rules
score:
  band: strong
  composite: 57.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 55.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.65
  coverage:
    artifact_dirs: 34
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 50.8
    developer_ergonomics: 55.2
    discoverability: 71.7
    operational_transparency: 69.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 57.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 57
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/vanilla-forums/vanilla-forums-2026-08-17T082714.png
security:
- kind: authentication
  name: Vanilla Forums Authentication
  slug: vanilla-forums-authentication
  summary_line: http bearer (personal access token)/http bearer (JWT)/apiKey in query (access_token)/apiKey in query (role-token) · 3 schemes
- kind: domain-security
  name: Vanilla Forums Domain Security
  slug: vanilla-forums-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Post a discussion and reply with a comment
  slug: vanilla-forums-post-discussion-and-comment
  url: https://artifacts.apis.io/vanilla-forums/skills/vanilla-forums-post-discussion-and-comment.md
- name: Pull community activity from a Vanilla community
  slug: vanilla-forums-pull-community-activity
  url: https://artifacts.apis.io/vanilla-forums/skills/vanilla-forums-pull-community-activity.md
- name: Sync community members to an external system
  slug: vanilla-forums-sync-users
  url: https://artifacts.apis.io/vanilla-forums/skills/vanilla-forums-sync-users.md
slug: vanilla-forums
tags:
- Community
- Forums
- Community Management
- Webhook
- Customer Experience
- Knowledge Base
- Software-as-a-Service
website: https://vanillaforums.com/
---
