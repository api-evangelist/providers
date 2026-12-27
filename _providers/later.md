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
    dry_run_mode: true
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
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
  score: 30.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Later's social media scheduling and management platform providing visual content planning, scheduling, analytics, and influencer marketing capabilities across major social platforms.
  name: Later Social Media Platform
  slug: later-social-media-platform
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Action Groups API from Later — 2 operation(s) for action groups.
  name: Later Action Groups API
  phrasing_intents:
  - id: getActionGroupParticipants
    intent: List participants in an action group
    question: Who has participated in an action group?
  - id: Post
    intent: Post an activation for a global user
    question: How do I post an activation for a global user on an action group?
  - id: reOrderActions
    intent: Reorder the actions in an action group
    question: How do I change the order of actions in an action group?
  - id: getActionGroupById
    intent: Get an action group
    question: What are the details of one action group?
  - id: updateActionGroup
    intent: Update an action group
    question: How do I change the status or dates of an action group?
  - id: destroyActionGroup
    intent: Delete an action group
    question: How do I delete an action group?
  - id: unarchive
    intent: Restore an archived action group
    question: How do I restore an archived action group?
  - id: getAllActionGroups
    intent: List action groups
    question: Which action groups exist?
  phrasing_ops: 20
  slug: later-action-groups-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The ActionGroupBrief API from Later — 1 operation(s) for actiongroupbrief.
  name: Later Action Group Brief API
  phrasing_intents:
  - id: postNewVersion
    intent: Post a new action group brief version
    question: How do I publish a new version of an action group brief?
  phrasing_ops: 1
  slug: later-actiongroupbrief-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The ActionGroupBulkScheduledMessages API from Later — 1 operation(s) for actiongroupbulkscheduledmessages.
  name: Later Action Group Bulk Scheduled Messages API
  phrasing_intents:
  - id: createBulkListMemberScheduledMessage
    intent: Schedule a bulk message to list members
    question: How do I send the same message to a whole list of action group members?
  phrasing_ops: 1
  slug: later-actiongroupbulkscheduledmessages-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The ActionGroupConversationTemplates API from Later — 4 operation(s) for actiongroupconversationtemplates.
  name: Later Action Group Conversation Templates API
  phrasing_intents:
  - id: createActionGroupConversationTemplate
    intent: Create a conversation template for an action group
    question: How do I add a new email template to an action group?
  - id: getActionGroupConversationTemplates
    intent: List an action group's conversation templates
    question: What email templates are set up for an action group?
  - id: resetActionGroupConversationTemplates
    intent: Reset an action group's conversation templates
    question: Can I wipe all conversation templates from an action group?
  - id: copyActionGroupConversationTemplate
    intent: Copy a conversation template
    question: How do I duplicate an existing email template?
  - id: deleteActionGroupConversationTemplate
    intent: Delete a conversation template
    question: How do I remove an email template from an action group?
  - id: updateActionGroupConversationTemplate
    intent: Update a conversation template
    question: How do I change the subject of an existing email template?
  - id: reorderActionGroupConversationTemplates
    intent: Reorder an action group's conversation templates
    question: How do I change the order of email templates in an action group?
  phrasing_ops: 7
  slug: later-actiongroupconversationtemplates-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The ActionGroupCustomInfluencerStatuses API from Later — 4 operation(s) for actiongroupcustominfluencerstatuses.
  name: Later Action Group Custom Influencer Statuses API
  phrasing_intents:
  - id: bulkAssignActionGroupCustomInfluencerStatuses
    intent: Assign a custom influencer status to many candidates
    question: How do I mark a batch of users as influencers in an action group?
  - id: assignCustomInfluencerStatus
    intent: Assign a custom influencer status to one candidate
    question: How do I make a single user an influencer in an action group?
  - id: getInfluencerStatuses
    intent: List custom influencer statuses for an action group
    question: Which custom influencer statuses exist for an action group?
  - id: createInfluencerStatus
    intent: Create a custom influencer status
    question: How do I define a new custom influencer status for an action group?
  - id: deleteInfluencerStatus
    intent: Delete a custom influencer status
    question: How do I remove a custom influencer status from an action group?
  - id: updateInfluencerStatus
    intent: Update a custom influencer status
    question: How do I rename or edit an existing custom influencer status?
  phrasing_ops: 6
  slug: later-actiongroupcustominfluencerstatuses-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The ActionGroupCustomStatuses API from Later — 5 operation(s) for actiongroupcustomstatuses.
  name: Later Action Group Custom Statuses API
  phrasing_intents:
  - id: bulkAssignActionGroupCustomStatuses
    intent: Assign a custom status to action group candidates
    question: How do I mark a batch of users as influencers in an action group?
  - id: getTrackingStatuses
    intent: List an action group's custom statuses
    question: What custom statuses are defined for an action group?
  - id: createTrackingStatus
    intent: Create a custom status for an action group
    question: How do I add a new custom status to an action group?
  - id: reorderTrackingStatus
    intent: Reorder a custom status in an action group
    question: How do I change the order of a custom status in an action group?
  - id: updateTrackingStatus
    intent: Update a custom status
    question: How do I rename an existing custom status?
  - id: deleteTrackingStatus
    intent: Delete a custom status
    question: How do I remove a custom status from an action group?
  phrasing_ops: 6
  slug: later-actiongroupcustomstatuses-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The ActionGroupScheduledMessages API from Later — 3 operation(s) for actiongroupscheduledmessages.
  name: Later Action Group Scheduled Messages API
  phrasing_intents:
  - id: createListMemberScheduledMessage
    intent: Schedule a message to a list member
    question: How do I schedule a message to go out to a list member?
  - id: editListMemberScheduledMessage
    intent: Edit a scheduled message
    question: How do I change when a scheduled message goes out?
  - id: replyListMemberScheduledMessage
    intent: Reply to a scheduled message
    question: How do I reply to a scheduled message?
  - id: sendScheduledMessageNow
    intent: Send a scheduled message immediately
    question: How do I send a scheduled message right away?
  phrasing_ops: 4
  slug: later-actiongroupscheduledmessages-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The ActionGroupsStatus API from Later — 1 operation(s) for actiongroupsstatus.
  name: Later Action Groups Status API
  phrasing_intents:
  - id: getActionGroupStatuses
    intent: Get statuses of action groups
    question: Which of my action groups are live and how many actions have they generated?
  phrasing_ops: 1
  slug: later-actiongroupsstatus-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Actions API from Later — 5 operation(s) for actions.
  name: Later Actions API
  phrasing_intents:
  - id: createAction
    intent: Create an action in an action group
    question: How do I add a new action to an action group?
  - id: getActionById
    intent: Get an action
    question: What are the details of a specific action?
  - id: update
    intent: Update an action
    question: How do I edit an action I already created?
  - id: delete
    intent: Delete an action
    question: How do I remove an action from an action group?
  - id: updateReferralAction
    intent: Create a referral action for an activity
    question: How do I add a referral action to an existing activity?
  - id: createReferralAction
    intent: Create a referral action for an activity
    question: How do I add a referral action to an existing action group?
  - id: hideTemplateUpdateCTA
    intent: Hide the template update CTA
    question: How do I hide the template update CTA for an action group?
  - id: getActionTeaserById
    intent: Get an action teaser
    question: What teaser text is shown for an action?
  phrasing_ops: 8
  slug: later-actions-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Activations API from Later — 12 operation(s) for activations.
  name: Later Activations API
  phrasing_intents:
  - id: postActionByActionIdActivation
    intent: Record an activation when a user completes an action
    question: How do I log an activation when a user finishes a branded action?
  - id: getActionActivations
    intent: List activations for one action
    question: Which influencers have activated a particular action?
  - id: getActionGroupActivations
    intent: List activations across an action group
    question: What activations have been posted for an action group?
  - id: getActivations
    intent: List all activations
    question: What activations have been posted across all action groups?
  - id: createActivation
    intent: Create an activation manually
    question: How do I create an activation for a user who posted on Instagram?
  - id: deleteAndExcludeActivation
    intent: Delete an activation and exclude it
    question: How do I delete an activation and stop it from being re-added?
  - id: updateActivation
    intent: Edit an activation
    question: How do I edit an activation's details?
  - id: selfReportActivationNotification
    intent: Report an activation I couldn't log automatically
    question: How do I report an activation that was posted but not logged?
  phrasing_ops: 14
  slug: later-activations-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The ActivationTags API from Later — 2 operation(s) for activationtags.
  name: Later Activation Tags API
  phrasing_intents:
  - id: createTag
    intent: Create an activation tag
    question: How do I create a new activation tag?
  - id: getTags
    intent: List activation tags
    question: Which activation tags exist for my account?
  - id: deleteTag
    intent: Delete an activation tag
    question: How do I remove an activation tag?
  phrasing_ops: 3
  slug: later-activationtags-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The ActivationTagsAssociations API from Later — 2 operation(s) for activationtagsassociations.
  name: Later Activation Tags Associations API
  phrasing_intents:
  - id: associateTagsToActivations
    intent: Tag activations for social proof
    question: How do I tag specific activations so they show up as social proof?
  - id: disassociateTagsFromActivations
    intent: Remove tags from activations
    question: How do I untag activations I already tagged?
  - id: getTagsByActivationId
    intent: Get tags on an activation
    question: Which tags are on a particular activation?
  phrasing_ops: 3
  slug: later-activationtagsassociations-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The ActivityHistory API from Later — 1 operation(s) for activityhistory.
  name: Later Activity History API
  phrasing_intents:
  - id: getHistory
    intent: Get an influencer's activity history
    question: What actions has a particular influencer taken in an action group?
  phrasing_ops: 1
  slug: later-activityhistory-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The AdministrationAccountSlowMigration API from Later — 1 operation(s) for administrationaccountslowmigration.
  name: Later Administration Account Slow Migration API
  phrasing_intents:
  - id: getUser
    intent: Look up a user for slow migration
    question: Can I check whether a user is on the slow migration path?
  - id: validatePassword
    intent: Validate a password for slow migration
    question: How do I check a password for a user on the slow migration path?
  phrasing_ops: 2
  slug: later-administrationaccountslowmigration-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The AdministratorAccounts API from Later — 2 operation(s) for administratoraccounts.
  name: Later Administrator Accounts API
  phrasing_intents:
  - id: getAdministratorAccounts
    intent: List administrator accounts
    question: Which administrator accounts exist in my community?
  - id: getAdministratorAccount
    intent: Get an administrator account
    question: What are the details of one administrator account?
  - id: validateAdministratorAccount
    intent: Log in to an administrator account
    question: How do I sign in to an administrator account?
  phrasing_ops: 3
  slug: later-administratoraccounts-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Analytics API from Later — 10 operation(s) for analytics.
  name: Later Analytics API
  phrasing_intents:
  - id: GetInfluencerIncentiveCosts
    intent: Get influencer incentive costs
    question: How much did I pay influencers across my campaigns?
  - id: GetEnrichCampaignsData
    intent: Get enrich campaign details
    question: What are the details of an enrich campaign?
  - id: GetCreatorsEnrichment
    intent: Get creator enrichment for a user
    question: What are the enriched profile details for a creator?
  - id: GetCreatorDetails
    intent: Get enriched creator details
    question: What are the enriched details of a creator?
  - id: getCreatorDetailsMultiCommunity
    intent: Get enriched creator details across communities
    question: Can I fetch enriched details for several creators at once?
  - id: GetContentEnrichment
    intent: Get enriched content details
    question: What are the enriched details of a piece of content?
  - id: GetContentEnrichmentV2
    intent: Get enriched content details by activation IDs
    question: Can I enrich content for several activations at once?
  - id: backfillAnalyticsServiceData
    intent: Backfill analytics service data
    question: How do I backfill analytics service data for past periods?
  phrasing_ops: 10
  slug: later-analytics-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The AnonymousComments API from Later — 1 operation(s) for anonymouscomments.
  name: Later Anonymous Comments API
  phrasing_intents:
  - id: createAnonymousComment
    intent: Post an anonymous comment
    question: How do I post an anonymous comment from a global user?
  - id: queryAnonymousComments
    intent: List anonymous comments on a global user
    question: What anonymous comments have global users left on my action group?
  phrasing_ops: 2
  slug: later-anonymouscomments-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The AnonymousIncentiveClaim API from Later — 1 operation(s) for anonymousincentiveclaim.
  name: Later Anonymous Incentive Claim API
  phrasing_intents:
  - id: claimIncentiveForAnonymousUser
    intent: Claim an incentive as an anonymous user
    question: How can a visitor claim a referral incentive without logging in?
  phrasing_ops: 1
  slug: later-anonymousincentiveclaim-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Application API from Later — 3 operation(s) for application.
  name: Later Application API
  phrasing_intents:
  - id: getActionGroupApplication
    intent: Get an influencer application
    question: What questions and requirements does an influencer application ask?
  - id: updateActionGroupApplication
    intent: Update an influencer application
    question: How do I change the questions on an influencer application?
  - id: submitApplication
    intent: Submit an application to an action group
    question: How does an influencer apply to an action group?
  - id: getApplicationFlow
    intent: Get the application flow for an action group
    question: What steps does an influencer go through to apply to an action group?
  phrasing_ops: 4
  slug: later-application-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Authentication API from Later — 15 operation(s) for authentication.
  name: Later Authentication API
  phrasing_intents:
  - id: postApiKeyFacebook
    intent: Exchange a Facebook code for a JWT
    question: How do I get a JWT for a Facebook login grant?
  - id: postAutoLogin
    intent: Log in with an encrypted user key
    question: Can I log in using an encrypted user key instead of a password?
  - id: postConnectedAccountInstagramBusiness
    intent: Connect an Instagram business account
    question: How do I connect an Instagram business account to a community?
  - id: postEmailAuthLookup
    intent: Check if an email needs verification
    question: Does a given email need verification or have existing login credentials?
  - id: postEmailAuthSignup
    intent: Sign up with an email verification key
    question: How do I create an account using an email verification key?
  - id: postEmailAuthLogin
    intent: Log in with email and password
    question: How do I log in with my email and password?
  - id: postEmailAuthForgotPassword
    intent: Request a password reset email
    question: How do I request a password reset for an email?
  - id: postEmailAuthResetPassword
    intent: Reset a password with a reset key
    question: How do I set a new password after clicking a reset link?
  phrasing_ops: 17
  slug: later-authentication-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Backfill Analytics API from Later — 2 operation(s) for backfill analytics.
  name: Later Backfill Analytics API
  phrasing_intents:
  - id: backfillFollowersAtPost
    intent: Backfill followers at a post
    question: How do I backfill follower counts for a post on a social network?
  - id: updateContentActivationSummary
    intent: Update a content activation summary
    question: How do I refresh the activation summary for my content?
  phrasing_ops: 2
  slug: later-backfill-analytics-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The BazaarVoice API from Later — 2 operation(s) for bazaarvoice.
  name: Later Bazaar Voice API
  phrasing_intents:
  - id: getBazaarApps
    intent: List Bazaar apps
    question: Which Bazaar apps are set up for my account?
  - id: createBazaarApp
    intent: Create a Bazaar app
    question: How do I create a new Bazaar app for my site?
  - id: getBazaarAppLocales
    intent: List Bazaar app locales
    question: What locales are available for Bazaar apps?
  phrasing_ops: 3
  slug: later-bazaarvoice-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Blogs API from Later — 2 operation(s) for blogs.
  name: Later Blogs API
  phrasing_intents:
  - id: getBlogs
    intent: List a user's blogs
    question: Which blogs has a user posted on their social profiles?
  - id: updateBlogs
    intent: Update the default blog settings
    question: How do I change the default language and platform for all my blogs?
  - id: updateBlogForGlobalUser
    intent: Update a user's blog on a platform
    question: How do I set the blog URL for one global user?
  phrasing_ops: 3
  slug: later-blogs-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The BrandSuitability API from Later — 14 operation(s) for brandsuitability.
  name: Later Brand Suitability API
  phrasing_intents:
  - id: getCreatorsWithReports
    intent: List creators with brand suitability reports
    question: Which creators already have brand suitability reports?
  - id: getReportById
    intent: Get one brand suitability report
    question: What does a specific brand suitability report say about a creator?
  - id: deleteReport
    intent: Delete a brand suitability report
    question: Can I delete a brand suitability report I generated?
  - id: getLatestReport
    intent: Get the latest report for a creator
    question: What is the most recent brand suitability report for a creator?
  - id: getReportsForCreator
    intent: List a creator's reports
    question: What brand suitability reports exist for a creator?
  - id: generateReport
    intent: Generate a brand suitability report
    question: Can I generate a brand suitability report for a creator?
  - id: generateReportSync
    intent: Generate a brand suitability report synchronously
    question: Can I generate a report and wait for it to finish before continuing?
  - id: refreshCreatorResearch
    intent: Refresh a creator's brand suitability research
    question: Can I refresh a creator's brand suitability research?
  phrasing_ops: 17
  slug: later-brandsuitability-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The BrandSuitabilityHarness API from Later — 10 operation(s) for brandsuitabilityharness.
  name: Later Brand Suitability Harness API
  phrasing_intents:
  - id: harnessCreatorContext
    intent: Build a creator profile from platform data
    question: How do I build a structured profile of a creator from their social handles and bio?
  - id: harnessSaveCreatorContext
    intent: Save or accept a creator profile
    question: How do I save a creator profile to DynamoDB?
  - id: harnessGetStoredCreatorContext
    intent: Read a saved creator profile
    question: What is stored in a creator's profile record?
  - id: harnessUpdateCreatorContext
    intent: Partially update a saved creator profile
    question: Can I change just some fields of a saved creator profile?
  - id: harnessDeleteCreatorContext
    intent: Delete a saved creator profile
    question: How do I delete a creator's profile record?
  - id: harnessBrandContext
    intent: Get brand context
    question: What brand context is available for my community?
  - id: harnessSaveBrandContext
    intent: Save brand context
    question: How do I save brand context to DynamoDB?
  - id: harnessGetStoredBrandContext
    intent: Get the stored brand suitability context
    question: What brand context record is stored for my community?
  phrasing_ops: 16
  slug: later-brandsuitabilityharness-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Budgets API from Later — 5 operation(s) for budgets.
  name: Later Budgets API
  phrasing_intents:
  - id: getActionGroupBudgets
    intent: Get budgets for action groups
    question: What budgets are set for each action group?
  - id: getInfluencersBudget
    intent: Get the budget for influencers
    question: How much budget is allocated to influencers?
  - id: getCommunityBudgets
    intent: Get community budgets
    question: What budget is set for the community?
  - id: bulkCreateBudgets
    intent: Create budgets in bulk
    question: Can I create several budgets at once?
  - id: createBudget
    intent: Create a budget for an action group
    question: How do I set a budget for an action group?
  phrasing_ops: 5
  slug: later-budgets-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The BulkAssignCustomStatusesRequirements API from Later — 1 operation(s) for bulkassigncustomstatusesrequirements.
  name: Later Bulk Assign Custom Statuses Requirements API
  phrasing_intents:
  - id: getRequirements
    intent: Check bulk assign custom statuses requirements
    question: What custom statuses are required before bulk assigning influencers to a new status?
  phrasing_ops: 1
  slug: later-bulkassigncustomstatusesrequirements-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The CampaignApplication API from Later — 3 operation(s) for campaignapplication.
  name: Later Campaign Application API
  phrasing_intents:
  - id: submitCampaignApplication
    intent: Apply for a campaign as an influencer
    question: How does an influencer apply to join a campaign?
  - id: linkMavely
    intent: Connect a Mavely profile to an application
    question: How do I link my Mavely profile to a campaign application?
  - id: connectMavelyUrl
    intent: Get the Mavely connection URL
    question: Where do I send an influencer to connect their Mavely profile?
  phrasing_ops: 3
  slug: later-campaignapplication-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The CampaignPerformance API from Later — 5 operation(s) for campaignperformance.
  name: Later Campaign Performance API
  phrasing_intents:
  - id: getAudienceInsights
    intent: Get audience insights for an action group
    question: What are the audience insights for a single action group?
  - id: getAggregatedAudienceInsights
    intent: Aggregate audience insights across campaigns
    question: How do I see audience insights across all my campaigns?
  - id: getPostMetrics
    intent: Get post performance metrics
    question: Which posts in my action group performed best?
  - id: getInfluencersMetrics
    intent: Get influencer performance metrics
    question: How do I see which influencers performed best?
  - id: getInfluencersConversions
    intent: Get influencers' conversions
    question: Which influencers drove the most conversions?
  phrasing_ops: 5
  slug: later-campaignperformance-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The CampaignPlatformCallback API from Later — 1 operation(s) for campaignplatformcallback.
  name: Later Campaign Platform Callback API
  phrasing_intents:
  - id: receiveCampaignPlatformFulfillmentCallback
    intent: Receive a content activation fulfillment callback
    question: How does the campaign platform notify me when a content activation is fulfilled?
  phrasing_ops: 1
  slug: later-campaignplatformcallback-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Campaigns API from Later — 4 operation(s) for campaigns.
  name: Later Campaigns API
  phrasing_intents:
  - id: getAllCampaigns
    intent: List campaigns
    question: Which campaigns are set up in my account?
  - id: createCampaign
    intent: Create a campaign
    question: How do I start a new campaign?
  - id: getCampaignById
    intent: Get a campaign
    question: What are the settings of a specific campaign?
  - id: updateCampaign
    intent: Update a campaign
    question: Can I change the settings of an existing campaign?
  - id: Delete
    intent: Delete a campaign
    question: How do I delete a campaign?
  - id: getActionGroupIdsForReportingGroup
    intent: Get action group IDs for reporting groups
    question: Which action groups belong to a reporting group?
  - id: getPublicCampaignById
    intent: Get a public campaign
    question: Can I look up a campaign by its public ID?
  phrasing_ops: 7
  slug: later-campaigns-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Candidates API from Later — 5 operation(s) for candidates.
  name: Later Candidates API
  phrasing_intents:
  - id: createAssessment
    intent: Assess an influencer candidate
    question: How do I assess an influencer candidate in an action group?
  - id: updateAssessment
    intent: Approve or reject an influencer's assessment
    question: Can I approve an influencer's assessment for an action group?
  - id: deleteAssessment
    intent: Delete an influencer's assessment
    question: Can I remove my own assessment of an influencer?
  - id: getAllActionGroupCandidates
    intent: List influencers in an action group
    question: Which influencers are in an action group?
  - id: updateInfluencersStatuses
    intent: Change an action group's influencer statuses
    question: Can I move several influencers to a new status at once?
  - id: getActionGroupCandidate
    intent: Get one influencer in an action group
    question: What is the status of a specific influencer in an action group?
  - id: bulkOptIn
    intent: Opt in influencers in bulk
    question: How do I opt in several influencers at once?
  - id: confirmActionGroupParticipation
    intent: Confirm participation in an action group
    question: Can I confirm an influencer's participation in an action group?
  phrasing_ops: 8
  slug: later-candidates-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The CashPayments API from Later — 2 operation(s) for cashpayments.
  name: Later Cash Payments API
  phrasing_intents:
  - id: getCashPaymentApps
    intent: List cash payment apps
    question: Which cash payment apps are set up for my account?
  - id: createCashPaymentApp
    intent: Create a cash payment app
    question: How do I set up a new cash payment app for a payment provider?
  - id: getCashPaymentApp
    intent: Get a cash payment app
    question: What are the settings of one cash payment app?
  - id: updateCashPaymentApp
    intent: Update a cash payment app
    question: Can I change the settings of an existing cash payment app?
  phrasing_ops: 4
  slug: later-cashpayments-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Comments API from Later — 3 operation(s) for comments.
  name: Later Comments API
  phrasing_intents:
  - id: getGlobalUserComments
    intent: List a global user's comments
    question: What comments has a particular global user posted?
  - id: createGlobalUserComment
    intent: Post a comment as a global user
    question: How do I post a comment on a resource as a global user?
  - id: updateGlobalUserComment
    intent: Pin or unpin a global user comment
    question: How do I pin a comment a global user posted?
  - id: getNotificationComments
    intent: List comments on notifications
    question: What comments have been left on notifications?
  - id: createNotificationComment
    intent: Comment on a notification
    question: How do I comment on a notification?
  phrasing_ops: 5
  slug: later-comments-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Communities API from Later — 4 operation(s) for communities.
  name: Later Communities API
  phrasing_intents:
  - id: getCommunities
    intent: List communities
    question: Which Mavrck communities can I administer?
  - id: createCommunity
    intent: Create a community
    question: How do I create a community for my beta testers?
  - id: getCommunity
    intent: Get a community
    question: What are the details of one community?
  - id: getUserInCommunity
    intent: Get a user's role in a community
    question: What role does a user hold in a community?
  - id: updateUserRoleInCommunity
    intent: Change a user's role in a community
    question: How do I promote a member to admin in a community?
  - id: removeAccountFromCommunity
    intent: Remove a user from a community
    question: How do I take a member out of a community?
  - id: addAccountToCommunity
    intent: Add a user to a community
    question: How do I invite a member into a community?
  phrasing_ops: 7
  slug: later-communities-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Community API from Later — 3 operation(s) for community.
  name: Later Community API
  phrasing_intents:
  - id: getCommunityInfoWithAffiliates
    intent: Get community info with affiliates
    question: Which affiliates are part of my community?
  - id: updateCommmunityInfo
    intent: Update community settings
    question: How do I change my community's referral settings?
  - id: getCommunityInfo
    intent: Get a community's info
    question: What are the details of a specific community?
  - id: getCommunityNews
    intent: Get a community's news
    question: What news is posted in a community?
  phrasing_ops: 4
  slug: later-community-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The CommunityBenchmarks API from Later — 1 operation(s) for communitybenchmarks.
  name: Later Community Benchmarks API
  phrasing_intents:
  - id: getCommunityBenchmarks
    intent: Get community engagement benchmarks
    question: What are the engagement benchmarks for my community?
  phrasing_ops: 1
  slug: later-communitybenchmarks-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The CommunityMetrics API from Later — 2 operation(s) for communitymetrics.
  name: Later Community Metrics API
  phrasing_intents:
  - id: getCommunityMetrics
    intent: List community metrics
    question: Which community metrics are available for my account?
  - id: enableCommunityMetric
    intent: Enable a community metric
    question: How do I turn on a community metric I disabled?
  - id: disableCommunityMetric
    intent: Disable a community metric
    question: How do I stop a community metric from tracking?
  phrasing_ops: 3
  slug: later-communitymetrics-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Concepts API from Later — 9 operation(s) for concepts.
  name: Later Concepts API
  phrasing_intents:
  - id: createConceptContentComment
    intent: Comment on concept content
    question: How do I leave a comment on a concept post?
  - id: updateConceptContentComment
    intent: Archive or unarchive a concept content comment
    question: Can I hide a comment on a concept post?
  - id: updateConceptContentStatus
    intent: Change a concept post's status
    question: How do I move a concept post to a different status?
  - id: updateConceptContentFeedback
    intent: Update feedback on concept content
    question: Can I edit the feedback people gave on a concept post?
  - id: getConceptContentFeedback
    intent: Get feedback on concept content
    question: What feedback have people given on a concept post?
  - id: archiveConceptContentFeedback
    intent: Archive feedback on concept content
    question: How do I remove a feedback item from a concept post?
  - id: createConceptContent
    intent: Create concept content
    question: How do I create a concept post for a campaign?
  - id: updateConceptContent
    intent: Edit concept content
    question: Can I edit the text or files of a concept post?
  phrasing_ops: 11
  slug: later-concepts-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Content API from Later — 1 operation(s) for content.
  name: Later Content API
  phrasing_intents:
  - id: GetContent
    intent: Get Activate campaign content
    question: What content is available for an Activate campaign?
  phrasing_ops: 1
  slug: later-content-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Conversations API from Later — 17 operation(s) for conversations.
  name: Later Conversations API
  phrasing_intents:
  - id: getGeneralFolders
    intent: Get unread counts for general folders
    question: How many unread messages are in each of my general folders?
  - id: getCampaignFolders
    intent: Get unread counts for campaign folders
    question: How many unread messages are in my campaign folders?
  - id: getMessage
    intent: Get a single message
    question: Can I read one message by its ID?
  - id: createDraft
    intent: Start a new message draft
    question: How do I start a new message draft?
  - id: updateDraft
    intent: Edit a message draft
    question: Can I edit a draft I already started?
  - id: throwOutDraft
    intent: Delete a message draft
    question: How do I throw away a draft I don't want?
  - id: sendMessage
    intent: Send a message
    question: How do I send a message I've drafted?
  - id: replyToMessage
    intent: Reply to a message
    question: Can I reply to a message with a new draft?
  phrasing_ops: 18
  slug: later-conversations-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The ConversationTemplates API from Later — 2 operation(s) for conversationtemplates.
  name: Later Conversation Templates API
  phrasing_intents:
  - id: getConversationTemplates
    intent: List conversation templates
    question: Which conversation templates are available for my account?
  - id: createConversationTemplate
    intent: Create a conversation template
    question: How do I save a reusable email template for outreach?
  - id: getConversationTemplate
    intent: Get a conversation template
    question: What subject and HTML does a specific conversation template contain?
  - id: updateConversationTemplate
    intent: Update a conversation template
    question: How do I change the HTML of an existing conversation template?
  phrasing_ops: 4
  slug: later-conversationtemplates-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Conversions API from Later — 1 operation(s) for conversions.
  name: Later Conversions API
  phrasing_intents:
  - id: createConversion
    intent: Ping a conversion for a community
    question: How do I tell a community that an order converted?
  phrasing_ops: 1
  slug: later-conversions-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The ConversionTags API from Later — 2 operation(s) for conversiontags.
  name: Later Conversion Tags API
  phrasing_intents:
  - id: getAllConversionTags
    intent: List conversion tags
    question: Which conversion tags are set up in my account?
  - id: createConversionTag
    intent: Create a conversion tag
    question: How do I create a new conversion tag for my community?
  - id: getV1ConversionsTagsById
    intent: Get a conversion tag
    question: What is configured on a single conversion tag?
  - id: updateConversionTag
    intent: Rename a conversion tag
    question: How do I rename an existing conversion tag?
  phrasing_ops: 4
  slug: later-conversiontags-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The CreatorProfileUpsert API from Later — 1 operation(s) for creatorprofileupsert.
  name: Later Creator Profile Upsert API
  phrasing_intents:
  - id: handleCreatorProfileUpsert
    intent: Upsert a creator profile
    question: How do I create or update a creator profile for an influencer?
  phrasing_ops: 1
  slug: later-creatorprofileupsert-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The CreatorSummary API from Later — 1 operation(s) for creatorsummary.
  name: Later Creator Summary API
  phrasing_intents:
  - id: getCreatorSummary
    intent: Get a creator's profile summary
    question: What does the lightbox page show for a creator?
  - id: refreshCreatorSummary
    intent: Generate a fresh creator profile summary
    question: How do I regenerate a creator's profile summary?
  phrasing_ops: 2
  slug: later-creatorsummary-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Custom Analytics Admin API from Later — 4 operation(s) for custom analytics admin.
  name: Later Custom Analytics Admin API
  phrasing_intents:
  - id: listCustomAnalyticsConfigs
    intent: List custom analytics configurations
    question: Which custom analytics dashboards are configured for my community?
  - id: createCustomAnalyticsConfig
    intent: Create a custom analytics config
    question: How do I add a custom analytics dashboard for a community?
  - id: getCustomAnalyticsConfigById
    intent: Get a custom analytics config
    question: What filters and theme does a custom analytics config use?
  - id: updateCustomAnalyticsConfig
    intent: Update a custom analytics config
    question: How do I change the filters on an existing custom analytics config?
  - id: deleteCustomAnalyticsConfig
    intent: Delete a custom analytics config
    question: How do I remove a custom analytics config?
  - id: getCustomAnalyticsConfigByCommunityAndType
    intent: Get a custom analytics config for a community
    question: What custom analytics config exists for a community and dashboard type?
  - id: getDefaultCustomAnalyticsConfigByType
    intent: Get the default custom analytics config
    question: What default custom analytics config is used for a dashboard type?
  phrasing_ops: 7
  slug: later-custom-analytics-admin-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Custom Analytics Controller API from Later — 2 operation(s) for custom analytics controller.
  name: Later Custom Analytics Controller API
  phrasing_intents:
  - id: getOmniAnalyticsDashboard
    intent: Get the omni analytics dashboard
    question: How do I embed the omni analytics dashboard on my site?
  - id: getDashboardTypes
    intent: List dashboard types available for custom analytics
    question: Which dashboard types can I use for custom analytics?
  phrasing_ops: 2
  slug: later-custom-analytics-controller-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Datapoints API from Later — 3 operation(s) for datapoints.
  name: Later Datapoints API
  phrasing_intents:
  - id: getDatapoints
    intent: List data point definitions
    question: What data point definitions exist in my community?
  - id: createDataPointDefinition
    intent: Create a data point definition
    question: How do I add a new data point definition to my community?
  - id: getDataPointDefinition
    intent: Get a data point definition
    question: What type and elements does a specific data point definition have?
  - id: updateDataPointDefinition
    intent: Update a data point definition
    question: How do I change the type or elements of an existing data point definition?
  - id: deleteDataPointDefinition
    intent: Delete a data point definition
    question: Can I delete a data point definition I no longer use?
  - id: bulkUpdate
    intent: Archive or update many data point definitions
    question: Can I archive several data point definitions at once?
  phrasing_ops: 6
  slug: later-datapoints-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The DBInfluencerAgreementHistoryFields API from Later — 1 operation(s) for dbinfluenceragreementhistoryfields.
  name: Later DB Influencer Agreement History Fields API
  phrasing_intents:
  - id: updateIfluencerAgreementHistoryFields
    intent: Update an influencer agreement history
    question: How do I record an influencer's agreement history for a community?
  phrasing_ops: 1
  slug: later-dbinfluenceragreementhistoryfields-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The DraftContentViewed API from Later — 1 operation(s) for draftcontentviewed.
  name: Later Draft Content Viewed API
  phrasing_intents:
  - id: createDraftContentViewed
    intent: Record a user viewing draft content
    question: How do I track when a user opens a draft content item?
  phrasing_ops: 1
  slug: later-draftcontentviewed-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Drafts API from Later — 9 operation(s) for drafts.
  name: Later Drafts API
  phrasing_intents:
  - id: createDraftContent
    intent: Create draft content for a campaign
    question: How do I draft a social post for a campaign before it goes live?
  - id: updateDraftContent
    intent: Edit draft content
    question: Can I edit a draft after it's created?
  - id: archiveDraftContent
    intent: Archive draft content
    question: How do I remove a draft from view without deleting it?
  - id: updateDraftContentStatus
    intent: Change a draft's status
    question: Can I mark a draft as approved or rejected?
  - id: updateDraftContentFeedback
    intent: Respond to feedback on draft content
    question: How do I reply to feedback on a draft?
  - id: getDraftContentFeedback
    intent: Get feedback on draft content
    question: What feedback have reviewers given on a draft?
  - id: createDraftContentComment
    intent: Comment on draft content
    question: Can I comment on a draft before it's published?
  - id: updateDraftContentComment
    intent: Edit a draft comment
    question: Can I edit a comment I left on a draft?
  phrasing_ops: 12
  slug: later-drafts-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The EarnedMediaValue API from Later — 2 operation(s) for earnedmediavalue.
  name: Later Earned Media Value API
  phrasing_intents:
  - id: backfillEmv
    intent: Backfill earned media value for a period
    question: How do I calculate earned media value for a date range?
  - id: backfillEmvForListsAndListMembers
    intent: Backfill EMV for lists and list members
    question: Can I backfill earned media value for my subscriber lists?
  phrasing_ops: 2
  slug: later-earnedmediavalue-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Elasticsearch API from Later — 2 operation(s) for elasticsearch.
  name: Later Elasticsearch API
  phrasing_intents:
  - id: retrieveDocuments
    intent: Retrieve Elasticsearch documents
    question: How do I fetch the full Elasticsearch documents for a batch of Facebook profiles?
  - id: getIds
    intent: Look up Elasticsearch document IDs
    question: Can I get the Elasticsearch document IDs for a list of Facebook profiles?
  - id: removeMissingGlobalUsers
    intent: Remove stale global user references
    question: How do I clean up Elasticsearch entries for global users that no longer exist?
  phrasing_ops: 3
  slug: later-elasticsearch-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The ElasticsearchOptions API from Later — 1 operation(s) for elasticsearchoptions.
  name: Later Elasticsearch Options API
  phrasing_intents:
  - id: getOptions
    intent: Get Elasticsearch options for a field
    question: What options does Elasticsearch return for a field like customer_id?
  phrasing_ops: 1
  slug: later-elasticsearchoptions-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Email Suppressions API from Later — 1 operation(s) for email suppressions.
  name: Later Email Suppressions API
  phrasing_intents:
  - id: deleteEmailBlocklist
    intent: Remove an email from all suppression groups
    question: How do I stop suppressing a specific email address across all suppression groups?
  phrasing_ops: 1
  slug: later-email-suppressions-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Entitlements API from Later — 2 operation(s) for entitlements.
  name: Later Entitlements API
  phrasing_intents:
  - id: getEntitlements
    intent: List feature entitlements
    question: Which features are enabled for my communities?
  - id: updateEntitlements
    intent: Enable or disable a feature for a community
    question: How do I turn a feature on or off for one community?
  - id: bulkUpdateEntitlements
    intent: Enable or disable a feature for many communities
    question: Can I flip a feature flag for every community at once?
  phrasing_ops: 3
  slug: later-entitlements-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Exports API from Later — 4 operation(s) for exports.
  name: Later Exports API
  phrasing_intents:
  - id: startAsync
    intent: Start an export of influencers or content
    question: How do I kick off an export of influencers for an action group?
  - id: exportActivationContent
    intent: Export activation content for influencers
    question: How do I export the activation content influencers posted on a network?
  - id: exportContent
    intent: Export influencers' content for an action group
    question: How do I export the content influencers created for an action group?
  - id: downloadExportContent
    intent: Download an export
    question: How do I download the exported influencers or content?
  phrasing_ops: 4
  slug: later-exports-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The FacebookProfile API from Later — 1 operation(s) for facebookprofile.
  name: Later Facebook Profile API
  phrasing_intents:
  - id: updateFacebookProfilePicture
    intent: Update a Facebook profile picture
    question: How do I change the profile picture on a Facebook account?
  phrasing_ops: 1
  slug: later-facebookprofile-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The FacebookProfiles API from Later — 2 operation(s) for facebookprofiles.
  name: Later Facebook Profiles API
  phrasing_intents:
  - id: getFacebookProfiles
    intent: List Facebook profiles
    question: Which Facebook profiles are in my account?
  - id: activateFacebookProfile
    intent: Activate a Facebook profile
    question: How do I make a Facebook profile active so it can drive conversions?
  phrasing_ops: 2
  slug: later-facebookprofiles-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Features API from Later — 2 operation(s) for features.
  name: Later Features API
  phrasing_intents:
  - id: getFeatures
    intent: List features
    question: Which features are available in the product?
  - id: getFeatureById
    intent: Get a feature
    question: How do I read one feature by id?
  - id: updateFeature
    intent: Update a feature
    question: How do I change a feature's label?
  phrasing_ops: 3
  slug: later-features-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The GlobalUser API from Later — 22 operation(s) for globaluser.
  name: Later Global User API
  phrasing_intents:
  - id: retrieveCurrentUser
    intent: Get the current user's global user record
    question: How do I see my own global user profile?
  - id: get
    intent: Get a global user by ID
    question: Can I look up a creator's global user record by ID?
  - id: updateGlobalUserSummary
    intent: Update a creator's contact info
    question: How do I update a creator's contact details in their global user record?
  - id: getGlobalUsers
    intent: List global users
    question: Which creators are in the Influencer Index?
  - id: addNewInfluencer
    intent: Add a new creator to the Influencer Index
    question: How do I add a new creator to the Influencer Index?
  - id: previewAddCreator
    intent: Preview adding a creator without saving
    question: What would happen if I added this creator without actually saving it?
  - id: refreshAudienceDemographics
    intent: Refresh a creator's audience demographics
    question: How do I get the latest audience demographics for a creator?
  - id: getAudienceDemographics
    intent: Get a creator's audience demographics
    question: What are the audience demographics for a creator?
  phrasing_ops: 26
  slug: later-globaluser-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The GlobalUserAudience API from Later — 2 operation(s) for globaluseraudience.
  name: Later Global User Audience API
  phrasing_intents:
  - id: getAudienceCityOptions
    intent: List cities for the global audience search
    question: Which cities can I search for in the global user audience?
  - id: getGlobalUserAudienceCities
    intent: List cities where a global user's audience lives
    question: Which cities are in the audience of a global user?
  phrasing_ops: 2
  slug: later-globaluseraudience-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The GlobalUserLists API from Later — 8 operation(s) for globaluserlists.
  name: Later Global User Lists API
  phrasing_intents:
  - id: createGlobalUserListMemberFromCandidates
    intent: Add an action group's candidates to a global user list
    question: How do I add influencers who are candidates of an action group to a global user list?
  - id: moveGlobalUserListMemberFromCandidates
    intent: Move action group candidates to another global user list
    question: Can I move influencers who are still candidates of an action group to a different global user list?
  - id: deleteGlobalUserListMemberFromCandidates
    intent: Remove an action group's candidates from global user lists
    question: How do I remove influencers who are candidates of an action group from global user lists?
  - id: getGlobalUserLists
    intent: List global user lists
    question: Which global user lists exist?
  - id: createGlobalUserList
    intent: Create a global user list
    question: How do I create a new global user list?
  - id: getGlobalUserListById
    intent: Get a global user list
    question: What are the details of one global user list?
  - id: updateGlobalUserList
    intent: Rename a global user list
    question: How do I rename an existing global user list?
  - id: destroyGlobalUserList
    intent: Delete a global user list
    question: How do I permanently delete a global user list?
  phrasing_ops: 13
  slug: later-globaluserlists-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The GlobalUserMerge API from Later — 2 operation(s) for globalusermerge.
  name: Later Global User Merge API
  phrasing_intents:
  - id: getGlobalUserMerges
    intent: Find global user merge records
    question: Which global user merge records exist for a given user?
  - id: globalUserMerge
    intent: Merge two global users into one
    question: How do I merge two global users into a single user?
  phrasing_ops: 2
  slug: later-globalusermerge-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The GlobalUsers API from Later — 2 operation(s) for globalusers.
  name: Later Global Users API
  phrasing_intents:
  - id: getListsForGlobalUser
    intent: List lists a global user belongs to
    question: Which influence lists is a global user a member of?
  - id: getGlobalUsersSummary
    intent: Summarize global users
    question: What does the global users summary report show?
  phrasing_ops: 2
  slug: later-globalusers-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The GroupHigh API from Later — 1 operation(s) for grouphigh.
  name: Later Group High API
  phrasing_intents:
  - id: getLightboxTikTokGraphs
    intent: Get TikTok graphs for a lightbox user
    question: How do I get TikTok engagement graphs for a lightbox user?
  phrasing_ops: 1
  slug: later-grouphigh-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Images API from Later — 1 operation(s) for images.
  name: Later Images API
  phrasing_intents:
  - id: proxyImage
    intent: Proxy an image from a URL
    question: How do I fetch an image from a URL through the image proxy?
  phrasing_ops: 1
  slug: later-images-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Incentives API from Later — 8 operation(s) for incentives.
  name: Later Incentives API
  phrasing_intents:
  - id: getIncentiveClaims
    intent: List claims for an incentive
    question: Who has claimed a particular incentive?
  - id: getWinners
    intent: List the winners of an incentive
    question: Which influencers won an incentive?
  - id: selectWinnersRandom
    intent: Randomly select winners for an incentive
    question: How do I pick winners at random when there are more claims than winners?
  - id: disqualifyUser
    intent: Disqualify an incentive winner
    question: How do I disqualify an influencer who won an incentive?
  - id: requalifyUser
    intent: Requalify a disqualified incentive winner
    question: Can I undo a disqualification of an incentive winner?
  - id: getTermsAndConditionsTemplate
    intent: Get a terms and conditions template
    question: What terms and conditions template is used for a given incentive type?
  - id: unlockIncentive
    intent: Unlock an incentive for a user
    question: How do I unlock an incentive for a user who has claimed it?
  - id: getAll
    intent: List all incentives
    question: What incentives are set up in my account?
  phrasing_ops: 11
  slug: later-incentives-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Influencer Polling API from Later — 1 operation(s) for influencer polling.
  name: Later Influencer Polling API
  phrasing_intents:
  - id: addInfluencerPollingMessages
    intent: Add messages for influencer polling
    question: How do I start an influencer polling campaign?
  phrasing_ops: 1
  slug: later-influencer-polling-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The InfluencerCampaign API from Later — 2 operation(s) for influencercampaign.
  name: Later Influencer Campaign API
  phrasing_intents:
  - id: getInfluencerCampaignHistory
    intent: Get the influencer campaign history
    question: What has my influencer campaign done over time?
  - id: getInfluencerCampaign
    intent: Get an influencer campaign
    question: What are the details of an influencer campaign?
  phrasing_ops: 2
  slug: later-influencercampaign-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The InfluencerContractCampaignTemplates API from Later — 2 operation(s) for influencercontractcampaigntemplates.
  name: Later Influencer Contract Campaign Templates API
  phrasing_intents:
  - id: getCampaignTemplate
    intent: Get the influencer contract template for an action group
    question: What contract template is set up for an influencer action group?
  - id: createCampaignTemplate
    intent: Create an influencer contract template for an action group
    question: How do I create a contract template for an influencer action group?
  - id: updateCampaignTemplate
    intent: Update an influencer contract template for an action group
    question: How do I edit the contract template on an influencer action group?
  phrasing_ops: 3
  slug: later-influencercontractcampaigntemplates-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The InfluencerContractCommunityTemplates API from Later — 2 operation(s) for influencercontractcommunitytemplates.
  name: Later Influencer Contract Community Templates API
  phrasing_intents:
  - id: getCommunityTemplate
    intent: Get the community's influencer contract template
    question: What influencer contract template does my community use?
  - id: updateCommunityTemplate
    intent: Update an influencer contract template
    question: How do I edit the influencer contract template a community uses?
  phrasing_ops: 2
  slug: later-influencercontractcommunitytemplates-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The InfluencerLinks API from Later — 1 operation(s) for influencerlinks.
  name: Later Influencer Links API
  phrasing_intents:
  - id: getInfluencerLinks
    intent: Get a user's influencer links
    question: What tracking links are set up for a particular user?
  phrasing_ops: 1
  slug: later-influencerlinks-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The InfluencerList API from Later — 1 operation(s) for influencerlist.
  name: Later Influencer List API
  phrasing_intents:
  - id: getInfluencerPerformanceList
    intent: Get influencers ranked by performance
    question: Which influencers are driving the most conversions right now?
  phrasing_ops: 1
  slug: later-influencerlist-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The InfluencerReviewDeliverable API from Later — 2 operation(s) for influencerreviewdeliverable.
  name: Later Influencer Review Deliverable API
  phrasing_intents:
  - id: upsertReviewDeliverable
    intent: Set how many reviews an influencer must deliver
    question: How many reviews should I assign to an influencer?
  - id: deleteReviewDeliverable
    intent: Delete an influencer review deliverable
    question: How do I remove a review deliverable from an influencer list?
  phrasing_ops: 2
  slug: later-influencerreviewdeliverable-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Influencers API from Later — 1 operation(s) for influencers.
  name: Later Influencers API
  phrasing_intents:
  - id: getInfluencers
    intent: Find influencers by name or email
    question: Who are the influencers in my account?
  phrasing_ops: 1
  slug: later-influencers-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The InfluencerTopics API from Later — 1 operation(s) for influencertopics.
  name: Later Influencer Topics API
  phrasing_intents:
  - id: getInfluencerTopics
    intent: List influencer topics
    question: Which topics are set as influencer topics?
  - id: setInfluencerTopics
    intent: Set influencer topics
    question: How do I choose which topics influencers should promote?
  phrasing_ops: 2
  slug: later-influencertopics-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The InstagramAccount API from Later — 2 operation(s) for instagramaccount.
  name: Later Instagram Account API
  phrasing_intents:
  - id: updateInstagramProfilePicture
    intent: Update an Instagram profile picture
    question: How do I change the profile picture on an Instagram account?
  - id: activateInstagramProfile
    intent: Activate an Instagram profile
    question: How do I activate an Instagram profile?
  phrasing_ops: 2
  slug: later-instagramaccount-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Instance User Materialized View API from Later — 1 operation(s) for instance user materialized view.
  name: Later Instance User Materialized View API
  phrasing_intents:
  - id: Put
    intent: Save an instance user materialized view
    question: How do I store a materialized view of my instance users?
  phrasing_ops: 1
  slug: later-instance-user-materialized-view-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The InstanceBrands API from Later — 1 operation(s) for instancebrands.
  name: Later Instance Brands API
  phrasing_intents:
  - id: listInstanceBrands
    intent: List an instance's brands
    question: Which brands are connected to my instance?
  phrasing_ops: 1
  slug: later-instancebrands-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The InstanceDeactivation API from Later — 2 operation(s) for instancedeactivation.
  name: Later Instance Deactivation API
  phrasing_intents:
  - id: deactivateInstance
    intent: Deactivate a community instance
    question: How do I deactivate a community instance?
  - id: reactivateInstance
    intent: Reactivate a community instance
    question: How do I bring a deactivated community instance back?
  phrasing_ops: 2
  slug: later-instancedeactivation-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The InstanceReactivation API from Later — 1 operation(s) for instancereactivation.
  name: Later Instance Reactivation API
  phrasing_intents:
  - id: reactivateInstance
    intent: Reactivate a community instance
    question: How do I bring a deactivated community instance back online?
  phrasing_ops: 1
  slug: later-instancereactivation-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Instances API from Later — 2 operation(s) for instances.
  name: Later Instances API
  phrasing_intents:
  - id: getInstanceBranding
    intent: Get an instance's branding
    question: What title and colors are set on my S4 instance?
  - id: updateInstanceBranding
    intent: Update an instance's branding
    question: How do I change the title and colors of my instance?
  - id: deleteInstanceBranding
    intent: Delete an instance's branding
    question: How do I remove branding from an instance?
  phrasing_ops: 3
  slug: later-instances-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The LaterInfluencer API from Later — 37 operation(s) for laterinfluencer.
  name: Later Influencer API
  phrasing_intents:
  - id: getCampaigns
    intent: List an influencer's campaigns
    question: Which campaigns is an influencer signed up for?
  - id: getCampaign
    intent: Get an influencer campaign
    question: What are the details of one campaign an influencer is in?
  - id: getYtbcCampaignCode
    intent: Get an influencer's YouTube campaign code
    question: Where does an influencer get the YouTube campaign code for a campaign?
  - id: updateCampaignMembership
    intent: Join or leave an influencer campaign
    question: How does an influencer join or leave a campaign?
  - id: declineCampaignInvitation
    intent: Decline an influencer campaign invitation
    question: How does an influencer turn down a campaign invitation?
  - id: getDrafts
    intent: List drafts for an influencer campaign
    question: What drafts has an influencer creator drafted for a campaign?
  - id: submitDraft
    intent: Submit an influencer draft for a campaign
    question: How does an influencer submit a draft for a campaign?
  - id: deleteDraft
    intent: Delete an influencer draft
    question: How does an influencer remove a saved draft?
  phrasing_ops: 45
  slug: later-laterinfluencer-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Links API from Later — 2 operation(s) for links.
  name: Later Links API
  phrasing_intents:
  - id: getLinks
    intent: List links in an action group
    question: Which links are in a given action group?
  - id: postLinks
    intent: Create a link in an action group
    question: How do I add a social link to an action group?
  - id: updateLinks
    intent: Update a link in an action group
    question: Can I change the title of a link in an action group?
  - id: archiveLinks
    intent: Archive a link in an action group
    question: How do I remove a link from an action group?
  phrasing_ops: 4
  slug: later-links-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The ListDeliverables API from Later — 2 operation(s) for listdeliverables.
  name: Later List Deliverables API
  phrasing_intents:
  - id: createListDeliverable
    intent: Add a deliverable to a list
    question: How do I add a deliverable to a list?
  - id: updateListDeliverable
    intent: Update a deliverable on a list
    question: How do I edit a deliverable already on a list?
  - id: deleteListDeliverable
    intent: Remove a deliverable from a list
    question: How do I remove a deliverable from a list?
  phrasing_ops: 3
  slug: later-listdeliverables-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The ListMember API from Later — 2 operation(s) for listmember.
  name: Later List Member API
  phrasing_intents:
  - id: getListMembers
    intent: List the influencers in an action group
    question: Who are the influencers in my action group?
  - id: updateListMembers
    intent: Set due dates for influencers in an action group
    question: How do I set a due date for all influencers in an action group?
  - id: getListMember
    intent: Get one influencer in an action group
    question: What is the status of a specific influencer in my action group?
  - id: updateListMember
    intent: Update one influencer's proposal
    question: How do I update the proposal a single influencer is sent?
  phrasing_ops: 4
  slug: later-listmember-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The ListMemberDeliverables API from Later — 5 operation(s) for listmemberdeliverables.
  name: Later List Member Deliverables API
  phrasing_intents:
  - id: createListMemberDeliverable
    intent: Deliver a message to a list member
    question: Can I send a deliverable to a single list member?
  - id: getListMemberDeliverables
    intent: List deliverables for a list member
    question: How many deliverables has a specific list member earned?
  - id: bulkAssignDeliverables
    intent: Bulk assign deliverables to list members
    question: How do I award deliverables to many list members at once?
  - id: queryBulkAssignSummary
    intent: Summarize a bulk deliverable assignment
    question: How many deliverables were assigned in a bulk operation?
  - id: updateListMemberDeliverable
    intent: Update a list member's deliverable count
    question: How do I change how many deliverables a member has?
  - id: deleteListMemberDeliverable
    intent: Delete a list member deliverable
    question: How do I remove a deliverable from a list member?
  - id: getListMemberDeliverablesSummary
    intent: Summarize deliverables for a list
    question: What is the total deliverable count for a list?
  phrasing_ops: 7
  slug: later-listmemberdeliverables-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The ListMemberMavelyProfiles API from Later — 3 operation(s) for listmembermavelyprofiles.
  name: Later List Member Mavely Profiles API
  phrasing_intents:
  - id: findAllListMemberMavelyProfiles
    intent: Find Mavely profiles for list members
    question: Which influencers have Mavely profiles on my list?
  - id: getListMemberMavelyProfiles
    intent: Get Mavely profiles for several list members
    question: How do I bulk fetch Mavely profiles for a list of influencers?
  - id: deleteListMemberMavelyProfilesByActionGroupId
    intent: Disconnect Mavely profiles from an action group
    question: How do I disconnect all Mavely profiles from an action group?
  phrasing_ops: 3
  slug: later-listmembermavelyprofiles-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The ListMemberRewardWin API from Later — 6 operation(s) for listmemberrewardwin.
  name: Later List Member Reward Win API
  phrasing_intents:
  - id: getListMemberRewardWin
    intent: Get one influencer reward win
    question: How do I look up a single reward win for an influencer?
  - id: updateRewardWin
    intent: Update an influencer reward win
    question: Can I change the reward win details for an influencer?
  - id: getRewardWinsForBulkFulfillment
    intent: Get reward wins for bulk fulfillment
    question: Which reward wins are eligible for bulk fulfillment?
  - id: getBulkFulfillOptions
    intent: Get bulk fulfillment options for influencers
    question: What fulfillment options exist for a set of influencers?
  - id: getAllBulkFulfillOptions
    intent: Get all bulk fulfillment options split by influencer
    question: Can I see every fulfillment option for influencers, split by each one?
  - id: getEnrichedListMemberRewardWins
    intent: Get enriched reward win data by incentive ID
    question: Can I get enriched reward win data for specific incentive IDs?
  - id: getRewardWins
    intent: Get an influencer's reward wins
    question: How do I see all reward wins for one influencer?
  - id: createRewardWin
    intent: Create a reward win for an influencer
    question: How do I record a new reward win for an influencer?
  phrasing_ops: 8
  slug: later-listmemberrewardwin-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The ListMembers API from Later — 1 operation(s) for listmembers.
  name: Later List Members API
  phrasing_intents:
  - id: getListMemberGlobalUserIds
    intent: Get global user IDs for list members
    question: How do I get the global user IDs of the people on a list?
  phrasing_ops: 1
  slug: later-listmembers-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Lists API from Later — 1 operation(s) for lists.
  name: Later Lists API
  phrasing_intents:
  - id: getUserIfListMember
    intent: Check whether a user is on a list
    question: Is a particular user a member of a list?
  phrasing_ops: 1
  slug: later-lists-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The MarketerFilterPreferences API from Later — 1 operation(s) for marketerfilterpreferences.
  name: Later Marketer Filter Preferences API
  phrasing_intents:
  - id: getMarketerFilterPreferences
    intent: Get a marketer's filter preferences
    question: Which influencers does a marketer want to filter by?
  - id: setMarketerFilterPreferences
    intent: Set a marketer's filter preferences
    question: How do I change which influencers a marketer filters?
  phrasing_ops: 2
  slug: later-marketerfilterpreferences-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The MarketerNotifications API from Later — 2 operation(s) for marketernotifications.
  name: Later Marketer Notifications API
  phrasing_intents:
  - id: updateNotificationGroups
    intent: Update notification groups
    question: How do I change the notification groups marketers use?
  - id: setNotificationPreferences
    intent: Set notification preferences for an action group
    question: How do I turn off notifications for a marketer action group?
  phrasing_ops: 2
  slug: later-marketernotifications-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The MavelyTransfers API from Later — 1 operation(s) for mavelytransfers.
  name: Later Mavely Transfers API
  phrasing_intents:
  - id: getMavelyTransfer
    intent: Get a Mavely transfer
    question: How do I look up one Mavely transfer by its reward win ID?
  phrasing_ops: 1
  slug: later-mavelytransfers-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Membership API from Later — 7 operation(s) for membership.
  name: Later Membership API
  phrasing_intents:
  - id: getMembershipContactInfo
    intent: Get my membership contact info
    question: What personal contact details are on file for my membership?
  - id: updateMembershipContactInfo
    intent: Update my membership contact info
    question: How do I change the email on my membership profile?
  - id: updateInfluencerContactInfo
    intent: Update an influencer's contact info
    question: How do I update the contact details of a My Members creator?
  - id: updateSignature
    intent: Sign the membership terms
    question: How do I sign the membership terms and conditions?
  - id: getMembershipSummary
    intent: Get my membership summary
    question: What is my current membership status summary?
  - id: updateMembershipProfileInfo
    intent: Update my membership profile info
    question: How do I update the profile information on my membership?
  - id: getMembership
    intent: Get a membership
    question: How do I look up a membership by its ID?
  - id: updateMembership
    intent: Update a membership
    question: How do I change the status of a membership?
  phrasing_ops: 9
  slug: later-membership-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The MembershipDataPoints API from Later — 2 operation(s) for membershipdatapoints.
  name: Later Membership Data Points API
  phrasing_intents:
  - id: getMembershipDataPoints
    intent: Get a member's membership data points
    question: What data points are tracked for a member's membership?
  - id: updateDataPoint
    intent: Update a membership data point
    question: How do I record a new value for a membership data point?
  phrasing_ops: 2
  slug: later-membershipdatapoints-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The MembershipPurchases API from Later — 1 operation(s) for membershippurchases.
  name: Later Membership Purchases API
  phrasing_intents:
  - id: awardPointsForPurchase
    intent: Award points for a membership purchase
    question: How do I award loyalty points for a membership purchase?
  phrasing_ops: 1
  slug: later-membershippurchases-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The MergeTagsCatalog API from Later — 1 operation(s) for mergetagscatalog.
  name: Later Merge Tags Catalog API
  phrasing_intents:
  - id: getMergeTagsCatalog
    intent: Get the merge tags catalog for a campaign
    question: What merge tags can I use in a campaign?
  phrasing_ops: 1
  slug: later-mergetagscatalog-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Meta Ad Admin API from Later — 5 operation(s) for meta ad admin.
  name: Later Meta Ad Admin API
  phrasing_intents:
  - id: GetSystemUsersAdAccountsInfo
    intent: List ad accounts for system users
    question: Which Meta ad accounts are linked to our system users?
  - id: backfillAdAccountInsightsData
    intent: Backfill ad account insights data
    question: How do I refresh missing Meta ad account insights for a batch of accounts?
  - id: pushAdAccountInsightsData
    intent: Push ad account insights for a date range
    question: How do I push Meta ad account insights for a specific date range?
  - id: backfillAdInformationForAdAccount
    intent: Backfill ad information for ad accounts
    question: How do I backfill ad information for a list of ad accounts?
  - id: backfillLifetimeAdInsights
    intent: Backfill lifetime ad insights
    question: How do I backfill lifetime ad performance insights for ad accounts?
  phrasing_ops: 5
  slug: later-meta-ad-admin-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Meta Business Assets API from Later — 2 operation(s) for meta business assets.
  name: Later Meta Business Assets API
  phrasing_intents:
  - id: getBusinessAssets
    intent: List Meta business assets
    question: Which Meta business assets are available for my marketer?
  - id: updateBusinessAsset
    intent: Select a business asset
    question: How do I choose which business asset a Meta campaign uses?
  phrasing_ops: 2
  slug: later-meta-business-assets-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Meta Business Integrations API from Later — 2 operation(s) for meta business integrations.
  name: Later Meta Business Integrations API
  phrasing_intents:
  - id: disconnectBusinessIntegrations
    intent: Disconnect Meta business integrations
    question: How do I unlink all Meta business integrations at once?
  - id: connectBusinessIntegration
    intent: Connect a Meta business integration
    question: How do I connect a Facebook or Instagram business account to Meta ads?
  - id: getBusinessIntegrations
    intent: List Meta business integrations
    question: Which Meta business integrations are connected to my account?
  - id: enableBusinessIntegration
    intent: Enable a Meta business integration
    question: How do I turn on a Meta business integration?
  phrasing_ops: 4
  slug: later-meta-business-integrations-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Meta Business Portfolios API from Later — 2 operation(s) for meta business portfolios.
  name: Later Meta Business Portfolios API
  phrasing_intents:
  - id: getBusinessPortfolios
    intent: List Meta business portfolios
    question: Which Meta business portfolios exist for my account?
  - id: updateBusinessPortfolio
    intent: Select a Meta business portfolio
    question: How do I choose which Meta business portfolio to target?
  phrasing_ops: 2
  slug: later-meta-business-portfolios-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Meta Post Partnerships API from Later — 1 operation(s) for meta post partnerships.
  name: Later Meta Post Partnerships API
  phrasing_intents:
  - id: createMetaPostPartnershipRequest
    intent: Request a Meta post partnership
    question: How do I ask an influencer to post on Meta for my brand?
  - id: getMetaPostPartnershipRequests
    intent: List Meta post partnership requests
    question: Which Meta post partnership requests have I made?
  phrasing_ops: 2
  slug: later-meta-post-partnerships-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Networks API from Later — 1 operation(s) for networks.
  name: Later Networks API
  phrasing_intents:
  - id: getAllNetworks
    intent: List social networks
    question: Which social networks can I connect to?
  phrasing_ops: 1
  slug: later-networks-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Notifications API from Later — 4 operation(s) for notifications.
  name: Later Notifications API
  phrasing_intents:
  - id: getScheduledNotifications
    intent: List scheduled notifications
    question: Which notifications are scheduled to go out?
  - id: createScheduledNotification
    intent: Schedule a notification
    question: How do I schedule a notification to go out at a set time?
  - id: getScheduledNotification
    intent: Get one scheduled notification
    question: What are the details of a single scheduled notification?
  - id: updateScheduledNotification
    intent: Reschedule or edit a scheduled notification
    question: Can I reschedule a notification that is already scheduled?
  - id: deleteScheduledNotification
    intent: Delete a scheduled notification
    question: How do I cancel a scheduled notification?
  - id: approveScheduledNotification
    intent: Approve a scheduled notification
    question: How do I approve a scheduled notification so it goes out?
  - id: unapproveScheduledNotification
    intent: Unapprove a scheduled notification
    question: Can I unapprove a scheduled notification so it isn't sent?
  phrasing_ops: 7
  slug: later-notifications-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The OpenAISearch API from Later — 1 operation(s) for openaisearch.
  name: Later Open AI Search API
  phrasing_intents:
  - id: search
    intent: Find influencers in a city and state
    question: Which influencers in a given city and state match my query?
  phrasing_ops: 1
  slug: later-openaisearch-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The PaymentAppAdmins API from Later — 1 operation(s) for paymentappadmins.
  name: Later Payment App Admins API
  phrasing_intents:
  - id: getPaymentAppAdmin
    intent: Get the payment app admin
    question: Which admin user is set up for the payment app?
  phrasing_ops: 1
  slug: later-paymentappadmins-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The PaymentProvider API from Later — 2 operation(s) for paymentprovider.
  name: Later Payment Provider API
  phrasing_intents:
  - id: getInstancePaymentProviderApps
    intent: List payment provider apps on the instance
    question: Which payment provider apps are configured on my instance?
  - id: configureMavrckProviderAppToInstance
    intent: Connect a payment provider to the instance
    question: How do I connect a payment provider to my instance?
  phrasing_ops: 2
  slug: later-paymentprovider-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The PaymentRecipient API from Later — 9 operation(s) for paymentrecipient.
  name: Later Payment Recipient API
  phrasing_intents:
  - id: createPaymentRecipient
    intent: Add a payment recipient
    question: How do I add a new person to receive payments?
  - id: sendPaymentRecipientOnboardingReminder
    intent: Remind a payment recipient to onboard
    question: How do I nudge a payment recipient who hasn't onboarded yet?
  - id: getPaymentRecipient
    intent: Get a payment recipient
    question: What details are stored for a payment recipient?
  - id: getTipaltiPayeeIframeUrl
    intent: Get the Tipalti onboarding iframe URL
    question: Where does a payment recipient fill in their bank details?
  - id: requestPaymentRecipientVerification
    intent: Request verification for a payment recipient
    question: How do I ask a payment recipient to verify their details?
  - id: confirmPaymentRecipientVerification
    intent: Confirm a payment recipient verification
    question: How do I confirm a payment recipient's verification code?
  - id: getPaymentRecipientByListMemberId
    intent: Get a payment recipient by list member ID
    question: Can I find a payment recipient from a list member ID?
  - id: clearPaymentRecipientLinks
    intent: Disconnect Later Pay from creators' campaigns
    question: How do I disconnect Later Pay from every active campaign of some creators?
  phrasing_ops: 9
  slug: later-paymentrecipient-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The PaymentsLedger API from Later — 3 operation(s) for paymentsledger.
  name: Later Payments Ledger API
  phrasing_intents:
  - id: getPaymentsLedgerV2
    intent: Get the payments ledger for a date range
    question: How do I pull the payments ledger for a set of reward wins over a date range?
  - id: getMostRecentLedgerRecordForRewardWin
    intent: Get the latest ledger entry for a reward win
    question: What is the most recent ledger record for a single reward win?
  - id: getMostRecentLedgerRecordForStripeRewardWin
    intent: Get the latest ledger entry for a Stripe reward win
    question: How do I get the most recent ledger record for a Stripe reward win?
  phrasing_ops: 3
  slug: later-paymentsledger-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The PayPalAccount API from Later — 1 operation(s) for paypalaccount.
  name: Later Pay Pal Account API
  phrasing_intents:
  - id: getMemberPayPalAccount
    intent: Get a member's PayPal account
    question: Which PayPal email is linked to a member?
  - id: upsertMemberPayPalAccount
    intent: Link or update a member's PayPal account
    question: How do I link a PayPal email to a member?
  phrasing_ops: 2
  slug: later-paypalaccount-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The PendingBatchJobs API from Later — 1 operation(s) for pendingbatchjobs.
  name: Later Pending Batch Jobs API
  phrasing_intents:
  - id: getPendingBatchJobs
    intent: List pending batch jobs for an action group
    question: Which batch jobs are waiting to run for an action group?
  phrasing_ops: 1
  slug: later-pendingbatchjobs-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The PinterestAuth API from Later — 2 operation(s) for pinterestauth.
  name: Later Pinterest Auth API
  phrasing_intents:
  - id: authenticatePinterest
    intent: Exchange a Pinterest auth code for a token
    question: How do I turn a Pinterest OAuth code into an access token?
  - id: authenticatePinterestRedirect
    intent: Complete the Pinterest OAuth redirect
    question: What happens after a user grants Pinterest access?
  phrasing_ops: 2
  slug: later-pinterestauth-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Points API from Later — 1 operation(s) for points.
  name: Later Points API
  phrasing_intents:
  - id: getInfluencerPointsHistory
    intent: Get an influencer's points history
    question: How has a particular influencer's points changed over time?
  - id: grantPointToInfluencer
    intent: Grant points to an influencer
    question: Can I manually add points to an influencer?
  phrasing_ops: 2
  slug: later-points-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The PointsAdmin API from Later — 2 operation(s) for pointsadmin.
  name: Later Points Admin API
  phrasing_intents:
  - id: getCommunityActionObjectiveDefinitions
    intent: Get community action objective definitions
    question: What community action objectives are defined for points?
  - id: setCommunityActionObjectiveDefinition
    intent: Set a community action objective definition
    question: How do I change the points awarded for a community action objective?
  - id: getEngagementPointMapping
    intent: Get the engagement point mapping
    question: How many points does each engagement type earn?
  - id: setEngagementPointMapping
    intent: Set the engagement point mapping
    question: Can I cap the maximum points per engagement step?
  phrasing_ops: 4
  slug: later-pointsadmin-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Polling Queue Management API from Later — 3 operation(s) for polling queue management.
  name: Later Polling Queue Management API
  phrasing_intents:
  - id: purgePollingQueue
    intent: Purge a polling queue
    question: How do I clear all messages from an Instagram polling queue?
  - id: getAllPollingQueueStats
    intent: Get polling queue statistics
    question: How many messages are waiting in each polling queue?
  - id: getSinglePollingQueueStats
    intent: Get one polling queue's statistics
    question: How many messages are in the Instagram Story queue?
  phrasing_ops: 3
  slug: later-polling-queue-management-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The PowerReviewsApp API from Later — 1 operation(s) for powerreviewsapp.
  name: Later Power Reviews App API
  phrasing_intents:
  - id: createPowerReviewsApp
    intent: Create a Power Reviews app account
    question: How do I set up a Power Reviews app for my store?
  - id: getPowerReviewsAppAccount
    intent: Get the Power Reviews app account
    question: Which customers are set up as Power Review ambassadors?
  phrasing_ops: 2
  slug: later-powerreviewsapp-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The PreviewPosts API from Later — 1 operation(s) for previewposts.
  name: Later Preview Posts API
  phrasing_intents:
  - id: getPreviewPosts
    intent: Get preview posts for a user
    question: How do I get the preview posts a user has created?
  phrasing_ops: 1
  slug: later-previewposts-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Product API from Later — 1 operation(s) for product.
  name: Later Product API
  phrasing_intents:
  - id: createPowerReviewsProduct
    intent: Add a product to power reviews
    question: How do I add a new product to a power reviews app?
  - id: editPowerReviewsProduct
    intent: Edit a power reviews product
    question: How do I change the image or description of a product in a power reviews app?
  phrasing_ops: 2
  slug: later-product-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Products API from Later — 2 operation(s) for products.
  name: Later Products API
  phrasing_intents:
  - id: getProducts
    intent: List products
    question: What products are available for Power Reviews?
  - id: getProductsUsingToken
    intent: List products for an action group report
    question: Which products does an action group report cover?
  phrasing_ops: 2
  slug: later-products-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Program API from Later — 1 operation(s) for program.
  name: Later Program API
  phrasing_intents:
  - id: getReferralProgram
    intent: Get the referral program
    question: What incentives does our referral program offer?
  phrasing_ops: 1
  slug: later-program-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Programs API from Later — 1 operation(s) for programs.
  name: Later Programs API
  phrasing_intents:
  - id: getReferralProgramIncentiveForReferee
    intent: Get the incentive a referee unlocks
    question: What does a referee get for joining a referral program?
  phrasing_ops: 1
  slug: later-programs-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The public API from Later — 1 operation(s) for public.
  name: Later Public API
  phrasing_intents:
  - id: getPublicCampaignById
    intent: Get a public campaign
    question: What are the details of a public campaign?
  phrasing_ops: 1
  slug: later-public-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Reports API from Later — 1 operation(s) for reports.
  name: Later Reports API
  phrasing_intents:
  - id: getReport
    intent: Get a report for a campaign
    question: How do I get a report for a campaign?
  phrasing_ops: 1
  slug: later-reports-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The ReviewForm API from Later — 1 operation(s) for reviewform.
  name: Later Review Form API
  phrasing_intents:
  - id: upsertReviewForm
    intent: Create or update a review form
    question: How do I add a review form to an action group?
  phrasing_ops: 1
  slug: later-reviewform-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The ReviewFormResponse API from Later — 1 operation(s) for reviewformresponse.
  name: Later Review Form Response API
  phrasing_intents:
  - id: ExportByCommunityIdAndCampaignId
    intent: Export review form responses
    question: Can I export review form responses for a campaign?
  phrasing_ops: 1
  slug: later-reviewformresponse-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The ReviewFormResponses API from Later — 2 operation(s) for reviewformresponses.
  name: Later Review Form Responses API
  phrasing_intents:
  - id: getReviewFormResponses
    intent: List review responses for an action group
    question: What review responses have customers left for a specific action group?
  - id: getInstanceLevelReviews
    intent: List review responses across the instance
    question: Which review responses have customers left across my whole account?
  phrasing_ops: 2
  slug: later-reviewformresponses-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Reviews API from Later — 1 operation(s) for reviews.
  name: Later Reviews API
  phrasing_intents:
  - id: getReviewFormByActionId
    intent: Get the review form for a review action
    question: What does the review form look like for a review action?
  phrasing_ops: 1
  slug: later-reviews-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The RewardWins API from Later — 16 operation(s) for rewardwins.
  name: Later Reward Wins API
  phrasing_intents:
  - id: getAllInfluencerRewardWins
    intent: List an influencer's reward wins
    question: Which reward wins has a particular influencer earned?
  - id: bulkFulfillRewardWinsObjects
    intent: Fulfill many reward wins at once
    question: Can I mark a batch of reward wins as fulfilled in one call?
  - id: bulkFulfillRewardWinsObjectsWithParams
    intent: Fulfill many reward wins with parameters
    question: Can I fulfill reward wins with specific parameters in bulk?
  - id: bulkUnfulfillRewardWinsObjects
    intent: Unfulfill many reward wins at once
    question: Can I undo the fulfillment of several reward wins in one call?
  - id: bulkUpdateRewardWinsObjects
    intent: Update many reward wins at once
    question: Can I update a batch of reward wins in one request?
  - id: bulkUnarchiveRewardWinsObjects
    intent: Unarchive many reward wins at once
    question: Can I restore a batch of archived reward wins in one call?
  - id: bulkUpdateRewardWinsFilterValue
    intent: Update reward wins matching a filter
    question: Can I update reward wins that match a filter?
  - id: bulkUnarchiveRewardWinsFilterValue
    intent: Unarchive reward wins matching a filter
    question: Can I unarchive reward wins that match a filter?
  phrasing_ops: 16
  slug: later-rewardwins-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The ShareableLinksVisitors API from Later — 1 operation(s) for shareablelinksvisitors.
  name: Later Shareable Links Visitors API
  phrasing_intents:
  - id: createShareableLinksVisitor
    intent: Record a shareable link visit
    question: How do I record that someone visited a shareable link?
  - id: getShareableLinksVisitors
    intent: List visitors of shareable links
    question: Who has visited a shareable link I sent out?
  phrasing_ops: 2
  slug: later-shareablelinksvisitors-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The SharedCipher API from Later — 3 operation(s) for sharedcipher.
  name: Later Shared Cipher API
  phrasing_intents:
  - id: encodeCipher
    intent: Create a shared cipher
    question: How do I generate a cipher that shares a link with a customer?
  - id: queryCiphers
    intent: List shared ciphers
    question: Which shared ciphers exist for an action group?
  - id: decodeCipher
    intent: Open a shared cipher
    question: What does a customer see when they open a shared cipher?
  - id: updateOptions
    intent: Change a shared cipher's options
    question: Can I change the options on a shared cipher after it's created?
  phrasing_ops: 4
  slug: later-sharedcipher-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The ShopifyAccount API from Later — 9 operation(s) for shopifyaccount.
  name: Later Shopify Account API
  phrasing_intents:
  - id: getInstanceShopifyAccount
    intent: Get the connected Shopify account
    question: Which Shopify store is connected to my community?
  - id: createShopifyAccount
    intent: Connect a Shopify store
    question: How do I connect my Shopify store to a community?
  - id: uninstallShopifyAccount
    intent: Disconnect a Shopify store
    question: How do I disconnect a Shopify store from my community?
  - id: shopifyInstall
    intent: Start installing the Shopify app
    question: Where do I begin installing the Shopify app?
  - id: shopifyAuth
    intent: Get the Shopify auth URL
    question: How do I get the authorization URL for a Shopify app?
  - id: connectShopifyApp
    intent: Connect the installed Shopify app
    question: How do I connect the installed app to a shop?
  - id: uninstallShopifyApp
    intent: Uninstall the Shopify app
    question: How do I uninstall the Shopify app?
  - id: shopRedact
    intent: Redact a store's data
    question: How do I erase all data a store sent to me?
  phrasing_ops: 10
  slug: later-shopifyaccount-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The ShopifyAdminApi API from Later — 2 operation(s) for shopifyadminapi.
  name: Later Shopify Admin API
  phrasing_intents:
  - id: getOrderDetailsByDiscountCode
    intent: Get the order that used a discount code
    question: Which order was placed by the customer who redeemed a specific discount code?
  - id: getDiscount
    intent: Get a discount code
    question: What are the details of a Shopify discount code?
  phrasing_ops: 2
  slug: later-shopifyadminapi-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The SnapchatContent API from Later — 2 operation(s) for snapchatcontent.
  name: Later Snapchat Content API
  phrasing_intents:
  - id: triggerSnapchatContentRefreshJob
    intent: Refresh Snapchat content for all creators
    question: How do I refresh Snapchat content for every creator profile at once?
  - id: refreshContentForProfile
    intent: Refresh Snapchat content for one creator
    question: How do I refresh Snapchat content for a single creator profile?
  phrasing_ops: 2
  slug: later-snapchatcontent-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Social Account Ingestion API from Later — 1 operation(s) for social account ingestion.
  name: Later Social Account Ingestion API
  phrasing_intents:
  - id: Post
    intent: Ingest social accounts for influencer tracking
    question: How do I send a customer's social accounts so I can track their influence?
  - id: Patch
    intent: Update social account ingestion
    question: Can I update social account data after it's been ingested?
  phrasing_ops: 2
  slug: later-social-account-ingestion-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The SocialPresenceCreate API from Later — 1 operation(s) for socialpresencecreate.
  name: Later Social Presence Create API
  phrasing_intents:
  - id: handleSocialPresenceCreate
    intent: Create a social presence for an Influencer
    question: How do I create a social presence on a platform for an Influencer?
  phrasing_ops: 1
  slug: later-socialpresencecreate-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The SocialProfileUpdates API from Later — 1 operation(s) for socialprofileupdates.
  name: Later Social Profile Updates API
  phrasing_intents:
  - id: handleSocialProfileUpdate
    intent: Handle a social profile update
    question: How do I process a social profile update from a user?
  phrasing_ops: 1
  slug: later-socialprofileupdates-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Specs API from Later — 3 operation(s) for specs.
  name: Later Specs API
  phrasing_intents:
  - id: getSpecs
    intent: Get specs for an action group
    question: What specs are set up for an action group?
  - id: postSpecs
    intent: Create specs for an action group
    question: How do I set up specs for an action group?
  - id: updateSpecs
    intent: Update specs for an action group
    question: Can I rename the specs of an action group?
  - id: archiveSpec
    intent: Archive specs for an action group
    question: How do I archive specs from an action group?
  - id: getBrandDetails
    intent: Get brand details for an action group
    question: What brand details are configured for an action group?
  phrasing_ops: 5
  slug: later-specs-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Subscribers API from Later — 3 operation(s) for subscribers.
  name: Later Subscribers API
  phrasing_intents:
  - id: getSubscribers
    intent: List subscribers
    question: Who are my subscribers?
  - id: createSubscriber
    intent: Add a subscriber
    question: How do I add a new subscriber?
  - id: updateSubscriber
    intent: Enable or disable a subscriber
    question: How do I turn a subscriber on or off?
  - id: pingSubscriber
    intent: Ping a subscriber
    question: How do I ping a subscriber?
  phrasing_ops: 4
  slug: later-subscribers-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The SurveyResponse API from Later — 2 operation(s) for surveyresponse.
  name: Later Survey Response API
  phrasing_intents:
  - id: getSurveySummaries
    intent: Get a survey response summary
    question: What did my customers say in the latest survey?
  - id: getSurveyResponses
    intent: List survey responses
    question: What are the individual survey responses from my customers?
  phrasing_ops: 2
  slug: later-surveyresponse-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Surveys API from Later — 1 operation(s) for surveys.
  name: Later Surveys API
  phrasing_intents:
  - id: getSurveyByActionId
    intent: Get the survey for an action
    question: What survey is attached to a particular action?
  phrasing_ops: 1
  slug: later-surveys-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Tiktok Activations API from Later — 1 operation(s) for tiktok activations.
  name: Later Tiktok Activations API
  phrasing_intents:
  - id: Put
    intent: Report TikTok activation results
    question: How do I report the likes, shares and comments a TikTok activation got?
  phrasing_ops: 1
  slug: later-tiktok-activations-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The TikTok TTCM API from Later — 2 operation(s) for tiktok ttcm.
  name: Later TikTok TTCM API
  phrasing_intents:
  - id: purgeTikTokQueue
    intent: Purge the TikTok queue
    question: How do I clear the TikTok queue of pending tasks?
  - id: getTikTokQueueStats
    intent: Get TikTok queue statistics
    question: How many items are in the TikTok queue?
  phrasing_ops: 2
  slug: later-tiktok-ttcm-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The TikTokCampaignFields API from Later — 1 operation(s) for tiktokcampaignfields.
  name: Later Tik Tok Campaign Fields API
  phrasing_intents:
  - id: getTikTokCampaignFields
    intent: Get TikTok campaign fields for an action group
    question: What TikTok campaign fields are set on an action group?
  - id: upsertTikTokCampaignFields
    intent: Set TikTok campaign fields for an action group
    question: How do I set the brand name and description on a TikTok campaign?
  phrasing_ops: 2
  slug: later-tiktokcampaignfields-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The TipaltiPayee API from Later — 1 operation(s) for tipaltipayee.
  name: Later Tipalti Payee API
  phrasing_intents:
  - id: getTipaltiPayeeByRefCode
    intent: Look up a Tipalti payee by reference code
    question: How do I find a Tipalti payee when I only have its reference code?
  phrasing_ops: 1
  slug: later-tipaltipayee-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The TipaltiTransfers API from Later — 1 operation(s) for tipaltitransfers.
  name: Later Tipalti Transfers API
  phrasing_intents:
  - id: getTipaltiTransfer
    intent: Get a Tipalti transfer
    question: How do I look up a Tipalti transfer by reward win ID?
  phrasing_ops: 1
  slug: later-tipaltitransfers-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Topics API from Later — 1 operation(s) for topics.
  name: Later Topics API
  phrasing_intents:
  - id: getTopics
    intent: List social topics for influencers
    question: Which social topics are trending for my influencers?
  phrasing_ops: 1
  slug: later-topics-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Tracking Link API from Later — 1 operation(s) for tracking link.
  name: Later Tracking Link API
  phrasing_intents:
  - id: getActionTrackingLink
    intent: Get a tracking link for an action
    question: How do I get a shareable link for a tracked action?
  phrasing_ops: 1
  slug: later-tracking-link-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Translations API from Later — 1 operation(s) for translations.
  name: Later Translations API
  phrasing_intents:
  - id: fetchAvailableLocales
    intent: List locales available for translation
    question: Which locales can I translate my content into?
  phrasing_ops: 1
  slug: later-translations-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The uploadPolicy API from Later — 1 operation(s) for uploadpolicy.
  name: Later Upload Policy API
  phrasing_intents:
  - id: uploadPolicy
    intent: Upload a file upload policy
    question: How do I upload a policy for file uploads?
  phrasing_ops: 1
  slug: later-uploadpolicy-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The URLMetadata API from Later — 1 operation(s) for urlmetadata.
  name: Later URL Metadata API
  phrasing_intents:
  - id: getURLMetadata
    intent: Get metadata for a URL
    question: What title, description and image does a link show when shared?
  phrasing_ops: 1
  slug: later-urlmetadata-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Webhooks API from Later — 1 operation(s) for webhooks.
  name: Later Webhooks API
  phrasing_intents:
  - id: sendgridWebhookEvents
    intent: Receive SendGrid email events
    question: How do I get delivery and bounce events from SendGrid into my system?
  phrasing_ops: 1
  slug: later-webhooks-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The WebPluginWidgets API from Later — 1 operation(s) for webpluginwidgets.
  name: Later Web Plugin Widgets API
  phrasing_intents:
  - id: getWebPluginWidgets
    intent: List web plugin widgets
    question: Which widgets are available for my community?
  phrasing_ops: 1
  slug: later-webpluginwidgets-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Workflow API from Later — 8 operation(s) for workflow.
  name: Later Workflow API
  phrasing_intents:
  - id: getWorkflowActionGroupPerformanceForecast
    intent: Forecast performance of an action group
    question: How likely is an action group to convert influencers?
  - id: promoteToInitialWorkflowStage
    intent: Promote users into the initial workflow stage
    question: How do I kick off a workflow by promoting users into the first stage?
  - id: promoteListMember
    intent: Promote a list member to the next status
    question: How do I advance one influencer to their next workflow status?
  - id: getInitialWorkflowStatusAutomationRules
    intent: Get automation rules for the initial status
    question: What automation rules apply when a user enters the initial workflow status?
  - id: bulkPromote
    intent: Promote many list members to the next status
    question: How do I advance a batch of influencers to their next status?
  - id: dropListMember
    intent: Drop a list member
    question: How do I remove one influencer from the workflow?
  - id: bulkDrop
    intent: Drop many list members
    question: How do I remove a batch of influencers from the workflow?
  - id: getWorkflowStatusSummary
    intent: Summarize a workflow's status
    question: What is the overall status of a workflow or influencer list?
  phrasing_ops: 8
  slug: later-workflow-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Yotpo API from Later — 1 operation(s) for yotpo.
  name: Later Yotpo API
  phrasing_intents:
  - id: getYotpoApps
    intent: List Yotpo apps
    question: Which Yotpo apps are connected to my account?
  - id: createYotpoApp
    intent: Create a Yotpo app
    question: How do I add a new Yotpo app to my account?
  phrasing_ops: 2
  slug: later-yotpo-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The YtbcActionGroupChannels API from Later — 2 operation(s) for ytbcactiongroupchannels.
  name: Later Ytbc Action Group Channels API
  phrasing_intents:
  - id: getActionGroupCampaignCode
    intent: Get an action group's campaign code
    question: What campaign code is set on an action group?
  - id: getActionGroupYoutubeChannel
    intent: Get an action group's YouTube channel
    question: Which YouTube channel is linked to an action group?
  - id: setActionGroupYoutubeChannel
    intent: Link a YouTube channel to an action group
    question: How do I link a YouTube channel to an action group?
  - id: clearActionGroupYoutubeChannel
    intent: Unlink the YouTube channel from an action group
    question: How do I unlink the YouTube channel from an action group?
  phrasing_ops: 4
  slug: later-ytbcactiongroupchannels-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The YtbcBrandChannels API from Later — 2 operation(s) for ytbcbrandchannels.
  name: Later Ytbc Brand Channels API
  phrasing_intents:
  - id: validateBrandYoutubeChannel
    intent: Validate a brand's YouTube channel
    question: Is a given YouTube channel actually the brand's channel?
  - id: getBrandYoutubeChannel
    intent: Get a brand's YouTube channel
    question: Which YouTube channel is linked to a brand?
  - id: setBrandYoutubeChannel
    intent: Link a YouTube channel to a brand
    question: How do I link a YouTube channel to a brand?
  - id: clearBrandYoutubeChannel
    intent: Remove the YouTube channel from a brand
    question: How do I remove the YouTube channel attached to a brand?
  phrasing_ops: 4
  slug: later-ytbcbrandchannels-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Account Invitations API from Later — 5 operation(s) for account invitations.
  name: Later Account Invitations API
  phrasing_intents:
  - id: getAccountInvitations
    intent: List account invitations
    question: Which account invitations have been sent to a community?
  - id: postAccountInvitation
    intent: Invite a user to a community
    question: How do I invite a teammate to join my community?
  - id: putAccountInvitation
    intent: Update an account invitation
    question: Can I resend an invitation to a different email?
  - id: deleteAccountInvitation
    intent: Revoke an account invitation
    question: How do I withdraw an invitation I sent by mistake?
  - id: refreshAccountInvitation
    intent: Resend an account invitation
    question: Can I send an invitation again to someone who never opened it?
  - id: acceptAccountInvitation
    intent: Accept an account invitation
    question: How do I accept an invitation to join a community?
  - id: postRegistration
    intent: Complete registration after accepting an invitation
    question: What happens after I accept an invitation to a community?
  phrasing_ops: 7
  slug: later-account-invitations-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Batch Jobs API from Later — 2 operation(s) for batch jobs.
  name: Later Batch Jobs API
  phrasing_intents:
  - id: getProgressForBatchJobsWithListId
    intent: Get progress of batch jobs for a list
    question: How far along are the batch jobs for a particular list?
  - id: getBatchJobsSummary
    intent: Summarize batch jobs for a community
    question: What is the overall summary of batch jobs for a community?
  phrasing_ops: 2
  slug: later-batch-jobs-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Data Subject Request API from Later — 1 operation(s) for data subject request.
  name: Later Data Subject Request API
  phrasing_intents:
  - id: create
    intent: Create or update a data subject request
    question: How do I file a data subject request for a customer?
  phrasing_ops: 1
  slug: later-data-subject-request-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Email Settings API from Later — 3 operation(s) for email settings.
  name: Later Email Settings API
  phrasing_intents:
  - id: getCurrentEmailSettings
    intent: Get the current email settings
    question: What from name and email address is my account sending mail from?
  - id: updateEmailSettings
    intent: Update the from name and email address
    question: How do I change the from name and email address on my account?
  - id: get
    intent: Get email settings by ID
    question: Can I fetch one email settings record by its ID?
  - id: post
    intent: Create email settings
    question: How do I create email settings for a new user?
  phrasing_ops: 4
  slug: later-email-settings-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Event Logs API from Later — 1 operation(s) for event logs.
  name: Later Event Logs API
  phrasing_intents:
  - id: getEventLogs
    intent: List event logs
    question: What events has a given resource triggered?
  - id: postEventLog
    intent: Record an event log
    question: How do I log an event for a resource?
  phrasing_ops: 2
  slug: later-event-logs-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Exchange Rates API from Later — 1 operation(s) for exchange rates.
  name: Later Exchange Rates API
  phrasing_intents:
  - id: getExchangeRates
    intent: Get exchange rates for a currency
    question: What is the current exchange rate for US dollars?
  phrasing_ops: 1
  slug: later-exchange-rates-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Expiring Access Tokens API from Later — 1 operation(s) for expiring access tokens.
  name: Later Expiring Access Tokens API
  phrasing_intents:
  - id: handleExpiringAccessToken
    intent: Handle an expiring access token
    question: How do I tell Later when an app access token is about to expire?
  phrasing_ops: 1
  slug: later-expiring-access-tokens-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The External Clients API from Later — 5 operation(s) for external clients.
  name: Later External Clients API
  phrasing_intents:
  - id: createExternalClient
    intent: Create an external client
    question: How do I register a new external client?
  - id: getAllExternalClients
    intent: List external clients and their instances
    question: Which external clients have instances associated with them?
  - id: regenerateExternalClientSecret
    intent: Regenerate an external client's secret
    question: How do I rotate the client secret for an external client?
  - id: deleteExternalClient
    intent: Delete an external client and its instances
    question: How do I remove an external client and all its instances?
  - id: associateExternalClientInstances
    intent: Associate instances with an external client
    question: How do I link existing instances to an external client?
  - id: deleteExternalClientInstance
    intent: Remove an instance from an external client
    question: How do I unlink an instance from an external client?
  phrasing_ops: 6
  slug: later-external-clients-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Gift Cards API from Later — 3 operation(s) for gift cards.
  name: Later Gift Cards API
  phrasing_intents:
  - id: getEmailTemplates
    intent: List gift card email templates
    question: Which email templates can I use for gift cards?
  - id: getGiftCardBalance
    intent: Check a gift card balance
    question: How much is left on a gift card?
  - id: getGiftCardOptions
    intent: List gift card options
    question: What denominations and options are available for gift cards?
  phrasing_ops: 3
  slug: later-gift-cards-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Opt In API from Later — 3 operation(s) for opt in.
  name: Later Opt In API
  phrasing_intents:
  - id: optIn
    intent: Opt a creator in to Later
    question: How do I opt a creator into Later so they can share my product?
  - id: optInUpdate
    intent: Update a Later opt-in
    question: Can I change the influencer details on a Later opt-in?
  - id: optInOptOut
    intent: Opt a creator out of Later
    question: How do I opt a creator out of Later?
  phrasing_ops: 3
  slug: later-opt-in-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Payment Account API from Later — 9 operation(s) for payment account.
  name: Later Payment Account API
  phrasing_intents:
  - id: getInstancePaymentAccounts
    intent: List payment accounts
    question: Which payment accounts exist for my instance?
  - id: createPaymentAccount
    intent: Create a payment account
    question: How do I create a payment account for a community?
  - id: getNetDepositsForPaymentAccounts
    intent: Get net deposits for payment accounts
    question: What is the net deposit balance of my payment accounts?
  - id: getPaymentAccountById
    intent: Get a payment account
    question: How do I look up one payment account by id?
  - id: recordAccountingTransaction
    intent: Record an accounting transaction
    question: How do I record a payment transaction between two payment accounts?
  - id: getStripeSupportedCurrencies
    intent: List currencies supported by Stripe
    question: Which currencies does Stripe support for payment accounts?
  - id: getInstanceInternationalCurrencies
    intent: List instance international currencies
    question: Which international currencies does my instance support?
  - id: getPaymentAccountByInstanceId
    intent: Get a payment account for an instance
    question: How do I find the payment account set up for an instance?
  phrasing_ops: 11
  slug: later-payment-account-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Referral Program API from Later — 1 operation(s) for referral program.
  name: Later Referral Program API
  phrasing_intents:
  - id: getPrimaryReferralActivity
    intent: Get a community's referral program activity
    question: How many referrals has my community's program generated?
  - id: updateReferralProgram
    intent: Change a community's referral program incentives
    question: Can I change the incentives offered to referrers?
  phrasing_ops: 2
  slug: later-referral-program-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Stripe Payments API from Later — 9 operation(s) for stripe payments.
  name: Later Stripe Payments API
  phrasing_intents:
  - id: configureStripeProviderAppToInstances
    intent: Enable Stripe for connected accounts
    question: How do I turn on Stripe for a batch of connected accounts?
  - id: createStripeConnectedAccount
    intent: Create a Stripe connected account
    question: How do I create a Stripe connected account for a user?
  - id: sendStripeOnboardingReminder
    intent: Remind a user to finish Stripe onboarding
    question: How do I send an onboarding reminder to a user who hasn't finished Stripe setup?
  - id: getStripeAccountsByGlobalUserIds
    intent: List Stripe accounts for several users
    question: Which Stripe accounts belong to a list of users?
  - id: getStripeAccountByGlobalUserId
    intent: Get one user's Stripe account
    question: What is the Stripe account status of a specific user?
  - id: disconnectStripeAccountByGlobalUserId
    intent: Disconnect a user's Stripe account
    question: How do I disconnect a user's Stripe account without deleting it?
  - id: deleteStripeAccountByGlobalUserId
    intent: Delete a user's Stripe account
    question: How do I permanently delete a user's Stripe account?
  - id: getStripeExchangeRates
    intent: Get Stripe exchange rates
    question: What are the current Stripe exchange rates?
  phrasing_ops: 9
  slug: later-stripe-payments-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Tracking Links API from Later — 2 operation(s) for tracking links.
  name: Later Tracking Links API
  phrasing_intents:
  - id: getTrackingLinks
    intent: List tracking links for an action group
    question: Which tracking links are set up for a particular action group?
  - id: updateTrackingLink
    intent: Update a tracking link
    question: How do I change the destination URL of a tracking link?
  - id: deleteTrackingLink
    intent: Delete a tracking link
    question: Can I remove a tracking link from an action group?
  phrasing_ops: 3
  slug: later-tracking-links-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The User Account API from Later — 3 operation(s) for user account.
  name: Later User Account API
  phrasing_intents:
  - id: getCurrentAccount
    intent: Get my own account
    question: What are the details of the account I'm signed in with?
  - id: updateCurrentAccount
    intent: Update my own account
    question: How do I change the password on my own account?
  - id: createUserAccount
    intent: Create a user account
    question: How do I create a new user account with an email and password?
  - id: getInfluencerSocialAccounts
    intent: List social accounts of an influencer
    question: Which social media accounts does a given influencer have connected?
  phrasing_ops: 4
  slug: later-user-account-api
- baseURL: https://api.mavrck.co
  baseurl_source: declared
  description: The Campaign Level API from Later — 1 operation(s) for campaign level.
  name: Later Campaign Level API
  phrasing_intents:
  - id: getCampaignPerformance
    intent: Get performance for campaigns
    question: How are my campaigns performing across engagements and impressions?
  phrasing_ops: 1
  slug: later-campaign-level-api
- baseURL: https://api.mavrck.co
  baseurl_source: declared
  description: The Influencer Level API from Later — 1 operation(s) for influencer level.
  name: Later Influencer Level API
  phrasing_intents:
  - id: getInfluencerPerformance
    intent: Get influencer performance
    question: How are my influencers performing across campaigns?
  phrasing_ops: 1
  slug: later-influencer-level-api
- baseURL: https://api.mavrck.co
  baseurl_source: declared
  description: The Instance Level API from Later — 5 operation(s) for instance level.
  name: Later Instance Level API
  phrasing_intents:
  - id: getAllowedInstances
    intent: List instances I can report on
    question: Which Later instances can my API key access?
  - id: getInfoAboutInstanceAndCampaigns
    intent: Get details of my first instance
    question: What instance and campaigns does my API key have access to?
  - id: getInfoAboutMultipleInstancesAndCampaigns
    intent: Get details for all my instances
    question: Can I get details for every instance my credentials can reach?
  - id: getInstancePerformance
    intent: Get instance performance for a date range
    question: How are my instances performing between two dates?
  - id: getPerformanceOverTime
    intent: Report performance over time
    question: How has my instance performance trended over time?
  phrasing_ops: 5
  slug: later-instance-level-api
- baseURL: https://app.later.com/
  baseurl_source: declared
  description: The Path API from Later — 1 operation(s) for path.
  name: Later Path API
  phrasing_intents:
  - id: postExamplePath
    intent: Notify a subscriber of a workflow stage change
    question: How do I notify a subscriber when an influencer is moved between workflow stages?
  phrasing_ops: 1
  slug: later-path-api
- baseURL: https://api.mavrck.co
  baseurl_source: declared
  description: The Post Level API from Later — 1 operation(s) for post level.
  name: Later Post Level API
  phrasing_intents:
  - id: getPostPerformance
    intent: Get post performance over a date range
    question: How did each post perform in a campaign over a date range?
  phrasing_ops: 1
  slug: later-post-level-api
- baseURL: https://api.mavrck.co
  baseurl_source: declared
  description: The Social Network Level API from Later — 2 operation(s) for social network level.
  name: Later Social Network Level API
  phrasing_intents:
  - id: getNetworkPerformance
    intent: Get social network performance
    question: How did each social network perform across my campaigns?
  - id: findReturnOfInvestments
    intent: Get social network return on investment
    question: What was the return on investment for my social campaigns?
  phrasing_ops: 2
  slug: later-social-network-level-api
artifact_total: 197
asyncapis:
- description: ''
  name: Later Influence Webhooks
  slug: later-influence-webhooks
collections:
- collection_type: open
  name: MAVRCK.IO
  slug: open-later-influence-api
common:
- group: other
  href: https://artifacts.apis.io/later/capabilities/later-capability-edges.yml
  title: Later Business Capability Map
  type: CapabilityMap
  url: capabilities/later-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/later/security/later-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/later-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/later/security/later-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/later-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://later.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.later.com/hc/en-us
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/latermedia
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/latergram-me
- group: company
  title: ''
  type: Blog
  url: https://later.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://later.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.later.com/
- group: other
  title: ''
  type: X
  url: https://x.com/latermedia
- group: commercial
  href: https://artifacts.apis.io/later/plans/later-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/later-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/later/rate-limits/later-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/later-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/later/finops/later-finops.yml
  title: ''
  type: FinOps
  url: finops/later-finops.yml
- group: docs
  href: https://artifacts.apis.io/later/openapi/_original/later-influence-api-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/later-influence-api-openapi.json
- group: docs
  title: ''
  type: APIReference
  url: https://api.mavrck.co/api-docs
- group: auth
  href: https://artifacts.apis.io/later/authentication/later-authentication.yml
  title: ''
  type: Authentication
  url: authentication/later-authentication.yml
- group: design
  href: https://artifacts.apis.io/later/conventions/later-conventions.yml
  title: ''
  type: Conventions
  url: conventions/later-conventions.yml
- group: design
  href: https://artifacts.apis.io/later/errors/later-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/later-problem-types.yml
- group: design
  href: https://artifacts.apis.io/later/data-model/later-data-model.yml
  title: ''
  type: DataModel
  url: data-model/later-data-model.yml
- group: design
  href: https://artifacts.apis.io/later/conformance/later-conformance.yml
  title: ''
  type: Conformance
  url: conformance/later-conformance.yml
- group: auth
  href: https://artifacts.apis.io/later/security/later-trust-center.yml
  title: ''
  type: Compliance
  url: security/later-trust-center.yml
- group: design
  href: https://artifacts.apis.io/later/lifecycle/later-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/later-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/later/asyncapi/later-influence-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/later-influence-webhooks.yml
- group: other
  href: https://artifacts.apis.io/later/overlays/later-influence-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/later-influence-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/later/mcp/later-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/later-mcp.yml
- group: agent
  href: https://artifacts.apis.io/later/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/later/llms/later-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/later-llms.txt
- group: build
  href: https://artifacts.apis.io/later/packages/later-packages.yml
  title: ''
  type: Packages
  url: packages/later-packages.yml
- group: agent
  href: https://artifacts.apis.io/later/well-known/later-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/later-well-known.yml
- group: auth
  href: https://artifacts.apis.io/later/well-known/later-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/later-security.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://later.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://later.com/terms/
- group: start
  title: ''
  type: SignUp
  url: https://later.com/r/signup
- group: operate
  title: ''
  type: Support
  url: https://help.later.com/hc/en-us
- group: company
  title: ''
  type: Partners
  url: https://later.com/partners/
- group: company
  title: ''
  type: About
  url: https://later.com/about/
- group: docs
  title: ''
  type: Documentation
  url: https://help-influence.later.com/hc/en-us
- group: commercial
  href: https://artifacts.apis.io/later/terms/later-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/later-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/later/privacy/later-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/later-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/later/eligibility/later-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/later-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/later/ai-preferences/later-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/later-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/later/data-license/later-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/later-data-license.yml
created: '2026-06-13'
description: Later is a visual social media scheduling and influencer marketing platform that enables brands, agencies, and creators to plan, schedule, and publish content across Instagram, TikTok, Facebook, Pinterest, LinkedIn, Threads, and YouTube. The platform offers a media library, analytics, Link in Bio tools, social inbox, content approval workflows, and AI-powered scheduling optimization. Later also provides enterprise influencer marketing campaign management and creator network services.
finops:
- has_sources: true
  method: derived
  name: Later Finops
  primary_unit: account
  service_category: ''
  slug: later-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/later.png
layout: provider
modified: '2026-09-16'
name: Later
nav: Providers
network: true
overview: 'Later publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 181 APIs, including Action Groups API, Action Group Brief API, Action Group Bulk Scheduled Messages API, and 178 more. Tagged areas include Social Media, Scheduling, Instagram, TikTok, and Influencer Marketing.


  The Later catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Later''s developer surface includes documentation, engineering blog, pricing, API reference, authentication, signup flow, support, and 36 more developer resources.'
plans:
- name: Later Plans Pricing
  plan_count: 3
  slug: later-plans-pricing
- name: Later Price Estimates
  plan_count: 0
  slug: later-price-estimates
random_paper: 16
rate_limits:
- limit_count: 0
  name: Later Rate Limits
  slug: later-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Later API Rules
  rule_count: 61
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 25
  slug: later-rules
score:
  band: strong
  composite: 55.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 19.5
      score: 27.5
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 52.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.26
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 18.2
    contract_quality: 53.3
    developer_ergonomics: 29.7
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 55.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 180
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/later/later-2026-06-20T184327.png
security:
- kind: authentication
  name: Later Authentication
  slug: later-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Later Domain Security
  slug: later-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Later Vulnerability Disclosure
  slug: later-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Later Trust Center
  slug: later-trust-center
  summary_line: SOC 2 Type 2, SOC 2 Type 1, ISO/IEC 27001
skill_count: 5
skills:
- name: Fulfill creator rewards and payments
  slug: later-fulfill-creator-rewards
  url: https://artifacts.apis.io/later/skills/later-fulfill-creator-rewards.md
- name: Launch an influencer campaign
  slug: later-launch-influencer-campaign
  url: https://artifacts.apis.io/later/skills/later-launch-influencer-campaign.md
- name: Report on campaign performance
  slug: later-report-campaign-performance
  url: https://artifacts.apis.io/later/skills/later-report-campaign-performance.md
- name: Review and approve creator content
  slug: later-review-creator-content
  url: https://artifacts.apis.io/later/skills/later-review-creator-content.md
- name: Source and vet creators
  slug: later-source-and-vet-creators
  url: https://artifacts.apis.io/later/skills/later-source-and-vet-creators.md
slug: later
tags:
- Social Media
- Scheduling
- Instagram
- TikTok
- Influencer Marketing
- Content Management
- Analytics
- Social Commerce
- Creator Economy
- Marketing
- Advertising
- Creators
- Campaigns
- Campaign Performance
- Reporting
- Social Analytics
- Advocacy Marketing
- Payments
- Webhook
- Software-as-a-Service
website: https://later.com/
---
