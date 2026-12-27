---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Metricool API for social media management and analytics.
  name: Metricool API
  slug: metricool-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Addons Api Service API from Metricool — 1 operation(s) for addons api service.
  name: Metricool Addons Api Service API
  phrasing_intents:
  - id: getAdvancedAnalyticsAddonDiscoveryEligibility
    intent: Check eligibility for Advanced Analytics reminders
    question: Am I eligible to see in-app reminders for the Advanced Analytics add-on?
  phrasing_ops: 1
  slug: metricool-addons-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Adgroups Api Service API from Metricool — 1 operation(s) for adgroups api service.
  name: Metricool Adgroups Api Service API
  phrasing_intents:
  - id: getAdgroups
    intent: List ad groups
    question: Which ad groups ran between two dates?
  phrasing_ops: 1
  slug: metricool-adgroups-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Admin API from Metricool — 1 operation(s) for admin.
  name: Metricool Admin API
  phrasing_intents:
  - id: searchDeletedProfiles
    intent: Search deleted brands by user
    question: Which deleted brands belong to a given user?
  phrasing_ops: 1
  slug: metricool-admin-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Admin Service API from Metricool — 23 operation(s) for admin service.
  name: Metricool Admin Service API
  phrasing_intents:
  - id: addProfile
    intent: Create a brand profile (deprecated)
    question: Is there still a deprecated endpoint to create a brand profile?
  - id: getBlogProfiles
    intent: Get the brand picture of my account
    question: What brand picture does my Metricool account have?
  - id: deleteProfile
    intent: Remove my current brand (deprecated)
    question: Is there a deprecated way to remove my current brand?
  - id: detectWebsite
    intent: Detect the website for my account
    question: How do I detect the website for my account?
  - id: getInstagramProfile
    intent: Get the Instagram profile of my account (deprecated)
    question: Is there a deprecated way to get my Instagram profile?
  - id: getMaxProfiles
    intent: Get my account's brand limit
    question: How many brands can my account have?
  - id: deleteOtherFreeConnections
    intent: Delete other free connections
    question: Can I remove other free connections for a given provider?
  - id: getBlog
    intent: Get my brand profile (deprecated)
    question: Is there a deprecated way to get my brand profile?
  phrasing_ops: 23
  slug: metricool-admin-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Ads Api Service API from Metricool — 1 operation(s) for ads api service.
  name: Metricool Ads Api Service API
  phrasing_intents:
  - id: getAds
    intent: List advertising ads
    question: Which ads ran between two dates?
  phrasing_ops: 1
  slug: metricool-ads-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Ads Previews Api Service API from Metricool — 1 operation(s) for ads previews api service.
  name: Metricool Ads Previews Api Service API
  phrasing_intents:
  - id: generatePreviews
    intent: Generate ad previews for a position
    question: Can I generate a preview of how an ad will look in a specific ad position?
  phrasing_ops: 1
  slug: metricool-ads-previews-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Affiliations API from Metricool — 12 operation(s) for affiliations.
  name: Metricool Affiliations API
  phrasing_intents:
  - id: findLink
    intent: Check if an affiliate link name or destination is taken
    question: Is a particular affiliate link name already in use?
  - id: get
    intent: Get an affiliate user's affiliation properties
    question: What are the affiliation properties for a given affiliate user?
  - id: getAffiliateLinkVisitsPerCoutry
    intent: Show where an affiliate's link visitors come from
    question: Which countries send the most visitors to my affiliate link?
  - id: getAffiliateLinkVisitReferers
    intent: Show which sources send visitors to an affiliate link
    question: Which websites are sending traffic to my affiliate link?
  - id: getAffiliateLinks
    intent: List an affiliate user's links
    question: What affiliate links does a user have set up?
  - id: createAffiliateLink
    intent: Create a new affiliate link
    question: How do I create a new affiliate link for a user?
  - id: updateLink
    intent: Update legacy affiliation link properties
    question: Can I update an affiliate link's hash or destination through the legacy update?
  - id: updateAffiliateLink
    intent: Update an affiliate link
    question: How do I change the destination of an existing affiliate link?
  phrasing_ops: 16
  slug: metricool-affiliations-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Agency Customization Kit Api Service API from Metricool — 6 operation(s) for agency customization kit api service.
  name: Metricool Agency Customization Kit Api Service API
  phrasing_intents:
  - id: getAgencyDetails
    intent: Get the agency customization kit
    question: What colors and logo does my agency customization kit use?
  - id: get_1
    intent: Get an agency customization kit by ID
    question: How do I fetch one agency's customization kit by its ID?
  - id: update
    intent: Edit an agency customization kit
    question: How do I change my agency's logo or color palette?
  - id: get_3
    intent: Get an agency's SMTP configuration
    question: What SMTP settings does my agency use?
  - id: save
    intent: Save an agency's SMTP configuration
    question: How do I save my agency's SMTP settings?
  - id: test
    intent: Send a test email with SMTP settings
    question: Can I send a test email with the SMTP settings I'm typing?
  - id: sendTestMail
    intent: Send a test email with saved mail settings
    question: How do I send a test email using my agency's saved mail configuration?
  phrasing_ops: 7
  slug: metricool-agency-customization-kit-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Agency end-clients Api Service API from Metricool — 4 operation(s) for agency end-clients api service.
  name: Metricool Agency end-clients Api Service API
  phrasing_intents:
  - id: get_2
    intent: List end-clients of an agency customization kit
    question: Which end-clients are assigned to my agency customization kit?
  - id: create
    intent: Add an end-client to an agency customization kit
    question: How do I add a new end-client to an agency customization kit?
  - id: delete
    intent: Remove an end-client from an agency customization kit
    question: How do I remove an end-client from an agency customization kit?
  - id: resendActivationLink
    intent: Resend an end-client invitation link
    question: How do I resend the activation link to an end-client?
  - id: updateBrandAssignments
    intent: Assign or reassign brands for an end-client
    question: How do I assign brands to an end-client in an agency customization kit?
  phrasing_ops: 5
  slug: metricool-agency-end-clients-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Agency team members Api Service API from Metricool — 4 operation(s) for agency team members api service.
  name: Metricool Agency team members Api Service API
  phrasing_intents:
  - id: getTeamMembers
    intent: List enabled team members of an agency
    question: Who are the enabled team members of my agency?
  - id: create_1
    intent: Invite new team members to an agency
    question: How do I add new users to an agency customization kit?
  - id: getRoles
    intent: List roles available to agency team members
    question: What roles can I assign to team members of an agency?
  - id: deleteTeamMember
    intent: Remove a team member from an agency
    question: How do I remove a user from an agency customization kit?
  - id: editTeamMember
    intent: Change a team member's role
    question: Can I change a team member's role in an agency?
  - id: resendInvitationEmail
    intent: Resend an agency team member invitation
    question: How do I resend the invitation email to a new team member?
  phrasing_ops: 6
  slug: metricool-agency-team-members-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Agency Users Api Service API from Metricool — 1 operation(s) for agency users api service.
  name: Metricool Agency Users Api Service API
  phrasing_intents:
  - id: setProfilePicture
    intent: Set an end-client's profile picture
    question: How do I upload a profile picture for an end-client?
  - id: deleteProfilePicture
    intent: Remove an end-client's profile picture
    question: Can I remove an end-client's profile picture?
  phrasing_ops: 2
  slug: metricool-agency-users-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Ai Api Service API from Metricool — 8 operation(s) for ai api service.
  name: Metricool Ai Api Service API
  phrasing_intents:
  - id: getAvailableAILanguages
    intent: List AI languages available for posts
    question: Which AI languages can I write social media posts in?
  - id: generateAnotherAIPostCopy_1
    intent: Generate a follow-up AI post copy
    question: Can I get another AI-generated post for a thread without the original?
  - id: createAIPostCopy
    intent: Generate a new AI post copy
    question: Can AI write a new social media post from a prompt?
  - id: generateAnotherAIPostCopy
    intent: Write another AI post replying to a thread
    question: Can I get an AI rewrite of a social media post I'm composing?
  - id: getQuickActionResponse
    intent: Run an AI quick action
    question: Can I generate an AI post with a quick action shortcut?
  - id: getTextCompletion
    intent: 'Deprecated: Get AI text completion'
    question: Is the text completion endpoint still supported?
  - id: getSocialMediaSystemPrompts
    intent: List a blog's social media system prompts
    question: What system prompts are saved for my blog?
  - id: deleteSystemPromptsForBlog
    intent: Delete a blog's system prompts
    question: Can I remove the saved system prompts from a blog?
  phrasing_ops: 11
  slug: metricool-ai-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Ai Natural Language Scheduling Api Service API from Metricool — 4 operation(s) for ai natural language scheduling api service.
  name: Metricool Ai Natural Language Scheduling Api Service API
  phrasing_intents:
  - id: processNaturalLanguageJob
    intent: Schedule social media posts from natural language
    question: How do I turn a social media post draft into scheduled posts?
  - id: getListOfNaturalLanguageJobs
    intent: List natural language scheduling jobs
    question: Which natural language scheduling jobs have I run in the last 30 days?
  - id: getNaturalLanguageJobInfo
    intent: Get a natural language scheduling job's status and results
    question: Has my natural language scheduling job finished and what did it produce?
  - id: cancelledJobStatus
    intent: Cancel a natural language scheduling job
    question: How do I cancel a language scheduling job I started by mistake?
  - id: getListOfNaturalLanguagePosts
    intent: List posts a natural language job scheduled
    question: Which social media posts did a language scheduling job create?
  phrasing_ops: 5
  slug: metricool-ai-natural-language-scheduling-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Analytics Api Service API from Metricool — 6 operation(s) for analytics api service.
  name: Metricool Analytics Api Service API
  phrasing_intents:
  - id: aggregation
    intent: Aggregate a metric over a date range
    question: How do I get the total impressions for a network over a period?
  - id: getBrandSummaryPosts
    intent: Summarize a brand's posts over a period
    question: How was my brand's content performance over a date range?
  - id: getTiktokAdsCampaigns
    intent: Get TikTok Ads campaigns
    question: Which TikTok Ads campaigns ran between two dates?
  - id: distribution
    intent: Get a metric distribution over a date range
    question: How is a metric distributed across a network over time?
  - id: getPopularHashtags_1
    intent: Find popular hashtags
    question: What hashtags are trending on a network right now?
  - id: timeline_2
    intent: Get a time series for a metric
    question: How has a metric trended over time on a network?
  phrasing_ops: 6
  slug: metricool-analytics-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Analytics Catalogs ApiService API from Metricool — 3 operation(s) for analytics catalogs apiservice.
  name: Metricool Analytics Catalogs ApiService API
  phrasing_intents:
  - id: getBlueskyAccountsByHandle
    intent: Look up a Bluesky account by handle
    question: How do I find a Bluesky account from its handle?
  - id: getYoutubeAccountsByHandle
    intent: Look up a YouTube account by handle
    question: How do I find a YouTube channel from its handle?
  - id: verifyScopes
    intent: Check which scopes a social network account has
    question: Which scopes does my Instagram account have?
  phrasing_ops: 3
  slug: metricool-analytics-catalogs-apiservice-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Approval Task Api Service API from Metricool — 4 operation(s) for approval task api service.
  name: Metricool Approval Task Api Service API
  phrasing_intents:
  - id: getReviewerApprovalTaskCount
    intent: Count a reviewer's pending approval tasks
    question: How many posts are waiting for a particular reviewer to approve?
  - id: getApprovalTask
    intent: Get a user's pending approval tasks
    question: What posts are waiting for a user to approve or reject?
  - id: decideOnApprovalTasks
    intent: Approve or reject posts on a reviewer's task list
    question: How does a reviewer approve or reject several posts at once?
  - id: getUserOpenedTasksCount
    intent: Count a user's opened approval tasks
    question: How many approval tasks has a user opened?
  phrasing_ops: 4
  slug: metricool-approval-task-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Authorization Api Service API from Metricool — 1 operation(s) for authorization api service.
  name: Metricool Authorization Api Service API
  phrasing_intents:
  - id: getAuthoritiesFromToken
    intent: List the authorities of the authenticated user
    question: Which authorities does the user I'm authenticated as have?
  phrasing_ops: 1
  slug: metricool-authorization-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Backoffice - Affiliate Consolidation API from Metricool — 1 operation(s) for backoffice - affiliate consolidation.
  name: Metricool Backoffice - Affiliate Consolidation API
  phrasing_intents:
  - id: consolidate
    intent: Consolidate affiliate payments
    question: How do I roll up affiliate commissions into a single payout?
  phrasing_ops: 1
  slug: metricool-backoffice-affiliate-consolidation-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Best Times Api Service API from Metricool — 1 operation(s) for best times api service.
  name: Metricool Best Times Api Service API
  phrasing_intents:
  - id: getBestTimes_1
    intent: Get best posting times for a social platform
    question: When is the best time to post on Instagram for my audience?
  phrasing_ops: 1
  slug: metricool-best-times-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Bluesky Analytics Api Service API from Metricool — 2 operation(s) for bluesky analytics api service.
  name: Metricool Bluesky Analytics Api Service API
  phrasing_intents:
  - id: getBlueskyEvents
    intent: List Bluesky follows and unfollows
    question: Who followed or unfollowed my Bluesky account?
  - id: downloadFacebookPostsCSV
    intent: Download Bluesky posts as CSV
    question: Can I export Bluesky posts created in a date range as CSV?
  phrasing_ops: 2
  slug: metricool-bluesky-analytics-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Boards Api Service API from Metricool — 1 operation(s) for boards api service.
  name: Metricool Boards Api Service API
  phrasing_intents:
  - id: getPinterestBoards
    intent: List Pinterest boards
    question: Which Pinterest boards exist for my brand?
  - id: createPinterestBoard
    intent: Create a Pinterest board
    question: How do I create a new Pinterest board?
  phrasing_ops: 2
  slug: metricool-boards-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Braintreewebhook API from Metricool — 1 operation(s) for braintreewebhook.
  name: Metricool Braintreewebhook API
  phrasing_intents:
  - id: verify
    intent: Verify a BrainTree webhook challenge
    question: How do I confirm a BrainTree webhook challenge?
  - id: hook
    intent: Receive a BrainTree webhook notification
    question: How do I receive payment notifications from BrainTree?
  phrasing_ops: 2
  slug: metricool-braintreewebhook-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Brand review portal API from Metricool — 7 operation(s) for brand review portal.
  name: Metricool Brand review portal API
  phrasing_intents:
  - id: getPortalBranding
    intent: Get a review portal's branding
    question: What logo does a brand review portal show?
  - id: requestAccess
    intent: Request a review portal link
    question: How does a reviewer get a link to a brand review portal?
  - id: internalResend
    intent: Resend a reviewer's portal link
    question: Can an internal user resend a reviewer's portal link?
  - id: updateLanguage
    intent: Change the reviewer's portal language
    question: Can a reviewer switch the language of their review portal?
  - id: listPostsToReview
    intent: List posts a reviewer must review
    question: Which scheduled posts does a brand reviewer still need to approve?
  - id: decideOnPosts
    intent: Approve or reject review portal posts
    question: How do I approve or reject several posts in a review portal?
  - id: previewPost
    intent: Preview a review portal post
    question: Can I see the full details of one post a reviewer must review?
  - id: listNotes
    intent: List the note thread on a review portal post
    question: What notes have been left on a post in a review portal?
  phrasing_ops: 9
  slug: metricool-brand-review-portal-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Brand Role Collaborators Api Service API from Metricool — 5 operation(s) for brand role collaborators api service.
  name: Metricool Brand Role Collaborators Api Service API
  phrasing_intents:
  - id: deleteBrandRoleAssignment
    intent: Revoke a brand role assignment
    question: How do I take away a brand role from a user?
  - id: getBrandRoleCollaborators
    intent: List a user's brand role collaborators
    question: Who are the collaborators on a brand role for a user?
  - id: updateBrandRoleAssignmentsByCollaboratorId
    intent: Update a collaborator's brand role assignments
    question: How do I change the roles a collaborator has on a brand?
  - id: deleteBrandRoleCollaborator
    intent: Remove a brand role collaborator
    question: How do I remove a collaborator from a brand role?
  - id: resendActivationLink_1
    intent: Resend a brand role activation link
    question: How do I resend the activation email to a brand role collaborator?
  - id: insertBrandRoleCollaborator
    intent: Invite a brand role collaborator
    question: How do I invite someone to a brand role?
  phrasing_ops: 6
  slug: metricool-brand-role-collaborators-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Brand Roles Api Service API from Metricool — 2 operation(s) for brand roles api service.
  name: Metricool Brand Roles Api Service API
  phrasing_intents:
  - id: getRoles_1
    intent: List a user's brand roles
    question: Which brand roles does a user have?
  - id: createBrandRole
    intent: Create a brand role
    question: How do I create a role that grants brand-level permissions?
  - id: deleteRole
    intent: Delete a brand role
    question: How do I revoke a brand role from a user?
  - id: updateRole
    intent: Update a brand role
    question: How do I change the actions on an existing brand role?
  phrasing_ops: 4
  slug: metricool-brand-roles-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Brands Api Service API from Metricool — 8 operation(s) for brands api service.
  name: Metricool Brands Api Service API
  phrasing_intents:
  - id: getBrands_1
    intent: List my brands
    question: Which brands do I have access to?
  - id: createBrandWithImage
    intent: Create a brand with an optional name and image
    question: How do I create a new brand that already has its own picture?
  - id: saveEngagementRatioInAllMyManagedBrands
    intent: Set the engagement ratio across all my brands
    question: How do I set the same engagement ratio for every brand I manage?
  - id: getIpFilters
    intent: Get IP filters for my brands
    question: Which IP addresses are allowed or blocked for my brands?
  - id: postIpFilters
    intent: Set IP filters for my brands
    question: How do I allow or block IP addresses for my brands?
  - id: deleteIpFilters
    intent: Remove IP filters from my brands
    question: How do I clear the IP filters on my brands?
  - id: getBrand
    intent: Get one brand
    question: What are the details of a specific brand?
  - id: deleteBrand
    intent: Delete a brand
    question: How do I delete a brand I no longer need?
  phrasing_ops: 16
  slug: metricool-brands-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Campaign Analytics Service API from Metricool — 3 operation(s) for campaign analytics service.
  name: Metricool Campaign Analytics Service API
  phrasing_intents:
  - id: getAvailableDashboardsForCampaign
    intent: List dashboards available for campaigns
    question: Which campaign dashboards can I pull data from for Facebook Ads campaigns?
  - id: aggregation_1
    intent: Get one aggregated metric for a campaign
    question: How do I get a single total for a campaign metric over a date range?
  - id: timeline
    intent: Get a time series for a campaign metric
    question: Can I chart a campaign metric over time?
  phrasing_ops: 3
  slug: metricool-campaign-analytics-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Campaigns Service API from Metricool — 1 operation(s) for campaigns service.
  name: Metricool Campaigns Service API
  phrasing_intents:
  - id: getCampaigns
    intent: Get advertising campaigns
    question: How do I pull advertising campaigns for a date range?
  phrasing_ops: 1
  slug: metricool-campaigns-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Canva integration service API from Metricool — 7 operation(s) for canva integration service.
  name: Metricool Canva integration service API
  phrasing_intents:
  - id: designs
    intent: Search Canva designs
    question: How do I find Canva designs I've shared with Metricool?
  - id: disconnect_1
    intent: Disconnect Canva integration
    question: How do I unlink my Canva account from Metricool?
  - id: startExportJob
    intent: Export a Canva design
    question: How do I export a Canva design to my computer?
  - id: canvaExportJobStatus
    intent: Check a Canva export job
    question: Has my Canva export finished?
  - id: folder
    intent: List items in a Canva folder
    question: What designs are in a particular Canva folder?
  - id: me
    intent: Get my Canva integration user
    question: Which user is my Canva integration connected to?
  - id: profile
    intent: Get my Canva integration profile
    question: What profile details are stored for my Canva integration?
  phrasing_ops: 7
  slug: metricool-canva-integration-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Catalogs Api Service API from Metricool — 16 operation(s) for catalogs api service.
  name: Metricool Catalogs Api Service API
  phrasing_intents:
  - id: getFacebookAudioRecommendations
    intent: Get Facebook audio recommendations
    question: What audio tracks are recommended for Facebook posts?
  - id: getInstagramCatalogs
    intent: List Instagram catalogs
    question: Which Instagram catalogs can I schedule posts to?
  - id: getInstagramAudio
    intent: Search Instagram audio
    question: What music and original sounds are available on Instagram?
  - id: getInstagramAudioById
    intent: Get Instagram audio metadata by ID
    question: What metadata is available for a specific Instagram audio track?
  - id: getInstagramShopProductTagEligibility
    intent: Check Instagram shop product tagging eligibility
    question: Am I eligible to tag products in Instagram shop posts?
  - id: verifyScopes_3
    intent: Verify Instagram scopes for scheduling
    question: Do I have the right scopes to schedule Instagram posts?
  - id: getLinkedinMentionSuggestions
    intent: Suggest people and organizations to mention on LinkedIn
    question: Who can I mention in a LinkedIn post?
  - id: getInstagramCatalogProducts
    intent: List products in an Instagram catalog
    question: Which products are in my Instagram catalog?
  phrasing_ops: 16
  slug: metricool-catalogs-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Chat Api Service API from Metricool — 2 operation(s) for chat api service.
  name: Metricool Chat Api Service API
  phrasing_intents:
  - id: chat
    intent: Send a prompt to the chatbot
    question: How do I ask the chatbot a question?
  - id: continueChat
    intent: Continue an existing chat session
    question: Can I keep a chat going in a session I already started?
  phrasing_ops: 2
  slug: metricool-chat-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Competitors Api Service API from Metricool — 4 operation(s) for competitors api service.
  name: Metricool Competitors Api Service API
  phrasing_intents:
  - id: aggregation_2
    intent: Get one aggregated value for a competitor metric
    question: What was a competitor's total engagement on a network over a date range?
  - id: timeline_1
    intent: Get a time series for a competitor metric
    question: How did a competitor's engagement trend over a period?
  - id: getCompetitors
    intent: List competitors on a network
    question: Which competitors are tracked for a network over a date range?
  - id: addCompetitor
    intent: Add a competitor to a network
    question: How do I add a new competitor account to a network?
  - id: removeCompetitor
    intent: Remove a competitor from a network
    question: How do I stop tracking a competitor on a network?
  - id: setFavorite
    intent: Mark a competitor as a favorite
    question: How do I mark a competitor as a favorite?
  phrasing_ops: 6
  slug: metricool-competitors-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Competitors Posts Api Service API from Metricool — 14 operation(s) for competitors posts api service.
  name: Metricool Competitors Posts Api Service API
  phrasing_intents:
  - id: downloadBlueskyCompetitorsPosts
    intent: Download all Bluesky competitor posts as CSV
    question: How do I export every post from all of my brand's Bluesky competitors?
  - id: downloadBlueskyCompetitorsPostsByCompetitorId
    intent: Download competitor Bluesky posts as CSV
    question: How do I export a competitor's Bluesky posts as a CSV file?
  - id: downloadBrandFacebookCompetitorPosts
    intent: Download all Facebook competitor posts as CSV
    question: How do I export every post from all of my brand's Facebook competitors?
  - id: downloadFacebookCompetitorPosts
    intent: Download competitor Facebook posts as CSV
    question: How do I export a competitor's Facebook posts as a CSV file?
  - id: downloadBrandInstagramCompetitorsPublications
    intent: Download all Instagram competitor posts and reels as CSV
    question: How do I export every post and reel from all of my brand's Instagram competitors?
  - id: downloadInstagramCompetitorPosts
    intent: Download one Instagram competitor's posts as CSV
    question: Can I get a single competitor's Instagram posts in a CSV file?
  - id: getInstagramCompetitorReels_1
    intent: Download one Instagram competitor's reels as CSV
    question: Can I get a single competitor's Instagram reels in a CSV file?
  - id: downloadBrandTwitchCompetitorsPosts
    intent: Download all Twitch competitor videos as CSV
    question: How do I export every video from all of my brand's Twitch competitors?
  phrasing_ops: 14
  slug: metricool-competitors-posts-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Connections API from Metricool — 1 operation(s) for connections.
  name: Metricool Connections API
  phrasing_intents:
  - id: disconnect
    intent: Disconnect a connected account (deprecated)
    question: Is there still a deprecated way to disconnect a connected account?
  phrasing_ops: 1
  slug: metricool-connections-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Connections V2 Api Service API from Metricool — 7 operation(s) for connections v2 api service.
  name: Metricool Connections V2 Api Service API
  phrasing_intents:
  - id: getAnonymousConnectorLink
    intent: Get the brand connections share link
    question: What shareable link lets people connect social accounts to my brand?
  - id: createAnonymousConnectorLink
    intent: Create a shareable link for social connections
    question: How do I generate a link so anyone can connect social accounts to my brand?
  - id: deleteAnonymousConnectorLink
    intent: Invalidate the brand connections link
    question: How do I revoke the connections link so no one can use it?
  - id: processDuplicate
    intent: Resolve a duplicate social connection
    question: Can I remove the earlier connection when a blog's social account turns out to be a duplicate?
  - id: createFacebookConnection
    intent: Connect a Facebook page to the brand
    question: How do I connect a Facebook page to my brand?
  - id: getInstagramMedia
    intent: List Instagram posts from the connected account
    question: What Instagram posts has my connected account posted?
  - id: createTiktokConnection
    intent: Connect a TikTok account to the brand
    question: How do I connect a TikTok account to my brand?
  - id: getYouTubeMediaFeed
    intent: Fetch the YouTube channel or playlist feed
    question: What are the latest videos from my connected YouTube channel?
  phrasing_ops: 9
  slug: metricool-connections-v2-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Conversations Api Service API from Metricool — 4 operation(s) for conversations api service.
  name: Metricool Conversations Api Service API
  phrasing_intents:
  - id: getConversations
    intent: List conversations for a provider
    question: How do I see all conversations from one social provider?
  - id: postMessage
    intent: Send a message to a conversation
    question: How do I reply to a customer conversation?
  - id: verifyAuthorizationsConversations
    intent: Check inbox authorizations for a provider
    question: Which social accounts are authorized for the inbox?
  - id: fetchImage
    intent: Fetch an image from a conversation
    question: How do I download an image from a conversation?
  - id: verifyScopes_1
    intent: Check deprecated conversation scopes
    question: Is the old conversation scopes endpoint still supported?
  phrasing_ops: 5
  slug: metricool-conversations-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Counters Api Service API from Metricool — 1 operation(s) for counters api service.
  name: Metricool Counters Api Service API
  phrasing_intents:
  - id: getCounters
    intent: List counters
    question: Which counters are configured in Metricool?
  phrasing_ops: 1
  slug: metricool-counters-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Countries Api Service API from Metricool — 2 operation(s) for countries api service.
  name: Metricool Countries Api Service API
  phrasing_intents:
  - id: getCountries
    intent: List countries
    question: Which countries are available in Metricool?
  - id: getStates_1
    intent: List states in a region
    question: What states are in a given region?
  phrasing_ops: 2
  slug: metricool-countries-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Coupon Partner Api Service API from Metricool — 1 operation(s) for coupon partner api service.
  name: Metricool Coupon Partner Api Service API
  phrasing_intents:
  - id: addNewCoupon
    intent: Add a new coupon for partners
    question: How do I add a new coupon that partners can redeem?
  phrasing_ops: 1
  slug: metricool-coupon-partner-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Coupons API API from Metricool — 3 operation(s) for coupons api.
  name: Metricool Coupons API
  phrasing_intents:
  - id: list_1
    intent: List coupons
    question: Which coupons are available for customers?
  - id: create_2
    intent: Create a coupon
    question: How do I create a new discount code for a campaign?
  - id: getUniqueCouponCodes
    intent: List unique coupon codes
    question: What unique codes have been issued so far?
  - id: get_4
    intent: Get a coupon
    question: How do I look up one coupon by ID?
  - id: update_1
    intent: Update a coupon
    question: Can I change the amount or expiry of an existing coupon?
  phrasing_ops: 5
  slug: metricool-coupons-api-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Customize Report Api Service API from Metricool — 2 operation(s) for customize report api service.
  name: Metricool Customize Report Api Service API
  phrasing_intents:
  - id: getReportConfigurations
    intent: Get a report's configuration
    question: What settings does a particular report type use?
  - id: updateReportConfigurations
    intent: Update a report's configuration
    question: How do I change the logo or emails on a report?
  - id: sendTestReport
    intent: Send a test monthly report by email
    question: How do I send a test monthly report to my email?
  phrasing_ops: 3
  slug: metricool-customize-report-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Customize Report Service API from Metricool — 8 operation(s) for customize report service.
  name: Metricool Customize Report Service API
  phrasing_intents:
  - id: deleteReportPicture
    intent: Remove the logo from report pictures
    question: How do I clear the logo that appears on report pictures?
  - id: deleteTemplateUser
    intent: Delete a report template
    question: How do I delete a report template I no longer use?
  - id: duplicateTemplateUser
    intent: Duplicate a report template
    question: Can I make a copy of a report template with a new name?
  - id: getReportTemplateUser
    intent: List a user's report templates
    question: What report templates do I have saved?
  - id: getReportTemplateParam
    intent: Get the parameters of a report template
    question: What parameters does a particular report template use?
  - id: saveReportTemplateParam
    intent: Save a report template
    question: How do I save a report template with its parameters?
  - id: getDefaultTemplateResources
    intent: Get default resources for report templates
    question: What default resources come with new report templates?
  - id: saveReportLogo
    intent: Save a logo for reports
    question: How do I add a logo to reports when no template is selected?
  phrasing_ops: 8
  slug: metricool-customize-report-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Data Studio Service API from Metricool — 2 operation(s) for data studio service.
  name: Metricool Data Studio Service API
  phrasing_intents:
  - id: getFacebookAds
    intent: Get Facebook ads for a date range
    question: How do I pull Facebook ad performance data for a specific period?
  - id: getTikTokAds
    intent: Get TikTok ads for a date range
    question: How do I fetch TikTok ad results for a date range?
  phrasing_ops: 2
  slug: metricool-data-studio-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Drive integration service API from Metricool — 5 operation(s) for drive integration service.
  name: Metricool Drive integration service API
  phrasing_intents:
  - id: disconnect_2
    intent: Disconnect Google Drive integration
    question: How do I unlink my Google Drive account from Metricool?
  - id: getDrivesList
    intent: List Google Drive accounts
    question: Which Google Drive accounts can I access?
  - id: getUserFiles
    intent: Search files across drives
    question: How do I find files across all my drives?
  - id: getFileByFileId
    intent: Get a file by ID
    question: How do I fetch a single file by its ID?
  - id: me_1
    intent: Get my Google Drive user
    question: Which Google Drive user is connected to my account?
  phrasing_ops: 5
  slug: metricool-drive-integration-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Explore API from Metricool — 3 operation(s) for explore.
  name: Metricool Explore API
  phrasing_intents:
  - id: getBlogFollowers
    intent: List followers of a blog
    question: Who is following a blog on Metricool?
  - id: getBlogPosts
    intent: List a blog's posts (deprecated)
    question: Can I still fetch a blog's posts with the older explore endpoint?
  - id: getTrending
    intent: Get trending blogs (deprecated)
    question: Can I still get trending blogs with the older explore endpoint?
  phrasing_ops: 3
  slug: metricool-explore-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Facebook Ads Account Api Service API from Metricool — 1 operation(s) for facebook ads account api service.
  name: Metricool Facebook Ads Account Api Service API
  phrasing_intents:
  - id: getFbAdsAccountData
    intent: Get a Facebook Ads account
    question: How do I pull the account data for one Facebook Ads account?
  phrasing_ops: 1
  slug: metricool-facebook-ads-account-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Facebook Analytics Service API from Metricool — 3 operation(s) for facebook analytics service.
  name: Metricool Facebook Analytics Service API
  phrasing_intents:
  - id: downloadFacebookPostsCSV_1
    intent: Download Facebook posts created in a date range
    question: How do I export the Facebook posts my account created last month?
  - id: downloadFacebookReelsCSV
    intent: Download Facebook reels created in a date range
    question: Can I export the reels my Facebook account posted last month?
  - id: downloadFacebookStoriesCSV
    intent: Download Facebook stories created in a date range
    question: How do I get a CSV of Facebook stories posted during a period?
  phrasing_ops: 3
  slug: metricool-facebook-analytics-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Feature Toggle Service API from Metricool — 5 operation(s) for feature toggle service.
  name: Metricool Feature Toggle Service API
  phrasing_intents:
  - id: getAllFeatures
    intent: List all feature toggles
    question: Which feature toggles are defined in my project?
  - id: createFeature
    intent: Create a feature toggle
    question: How do I add a new feature toggle with a rollout strategy?
  - id: checkFeature
    intent: Check if a feature is enabled for me
    question: Is a particular feature toggle on for the user I'm logged in as?
  - id: getEnabledFeatures
    intent: List features enabled for me
    question: Which features are currently enabled for my user?
  - id: getStrategies
    intent: List feature toggle strategies
    question: What strategies can I use to roll out a feature toggle?
  - id: getFeatureById
    intent: Get a feature toggle by ID
    question: How do I look up one feature toggle by its ID?
  - id: updateFeature
    intent: Update a feature toggle
    question: How do I change the strategy of an existing feature toggle?
  - id: deleteFeature
    intent: Delete a feature toggle
    question: How do I remove a feature toggle I no longer need?
  phrasing_ops: 8
  slug: metricool-feature-toggle-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Flow Content Api Service API from Metricool — 3 operation(s) for flow content api service.
  name: Metricool Flow Content Api Service API
  phrasing_intents:
  - id: getPublishedPosts
    intent: List published content for a flow type
    question: Which Instagram posts or reels can I use as a COMMENT_WITH_KEYWORD trigger?
  - id: getLatestPublishedPosts
    intent: List latest published content (live + analytics)
    question: Can I see content that was published recently but not yet in analytics?
  - id: getScheduledPosts
    intent: List scheduled content for a flow type
    question: Which Instagram posts are scheduled for a COMMENT_WITH_KEYWORD flow?
  phrasing_ops: 3
  slug: metricool-flow-content-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Flows Api Service API from Metricool — 6 operation(s) for flows api service.
  name: Metricool Flows Api Service API
  phrasing_intents:
  - id: list_3
    intent: List all flows for a brand
    question: Which automation flows are set up for my brand?
  - id: create_3
    intent: Create a new flow
    question: How do I create a new automation flow?
  - id: templates
    intent: List available flow templates
    question: What flow templates can I use for my brand?
  - id: getById
    intent: Get a flow's details
    question: What trigger and actions does a specific flow have?
  - id: update_2
    intent: Update a flow
    question: How do I change the trigger or actions of an existing flow?
  - id: delete_2
    intent: Delete a flow
    question: How do I delete an automation flow?
  - id: executions
    intent: List a flow's executions
    question: Which executions has a flow run?
  - id: executionsTimeline
    intent: Get a flow's execution timeline
    question: How has a flow performed over time?
  phrasing_ops: 9
  slug: metricool-flows-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Gbp Analytics Service API from Metricool — 4 operation(s) for gbp analytics service.
  name: Metricool Gbp Analytics Service API
  phrasing_intents:
  - id: getGbpKeywords
    intent: Get Google Business Profile keywords
    question: Which keywords are showing up on my Google Business Profile listings?
  - id: getGbpMedia
    intent: List Google Business Profile photos and posts
    question: What photos and posts have been uploaded to my Google Business Profile?
  - id: getGbpReviews
    intent: Get Google Business Profile reviews
    question: What reviews have customers left on my Google Business Profile?
  - id: getGbpReviewReply
    intent: Get a Google Business Profile review reply
    question: Has my business replied to a particular Google review?
  - id: replyGbpReview
    intent: Reply to a Google Business Profile review
    question: How do I reply to a customer review on Google Business Profile?
  - id: deleteGbpReviewReply
    intent: Delete a Google Business Profile review reply
    question: Can I remove my reply to a Google review?
  phrasing_ops: 6
  slug: metricool-gbp-analytics-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Gif Explorer Service API from Metricool — 1 operation(s) for gif explorer service.
  name: Metricool Gif Explorer Service API
  phrasing_intents:
  - id: search
    intent: Search or browse trending gifs
    question: How do I search the GIF library for a term?
  phrasing_ops: 1
  slug: metricool-gif-explorer-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Google ads Analytics Service API from Metricool — 2 operation(s) for google ads analytics service.
  name: Metricool Google ads Analytics Service API
  phrasing_intents:
  - id: getAdwordsCampaings
    intent: Get Google Ads campaigns with metrics
    question: How do I pull Google Ads campaign performance for a date range?
  - id: getAdwordsKeywords
    intent: Get Google Ads keywords with metrics
    question: How do I get keyword performance for a Google Ads campaign?
  phrasing_ops: 2
  slug: metricool-google-ads-analytics-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Hashtags API from Metricool — 29 operation(s) for hashtags.
  name: Metricool Hashtags API
  phrasing_intents:
  - id: getHashtag
    intent: Look up a hashtag by ID
    question: How do I get the details of one hashtag by its ID?
  - id: getConsolidatedIGTimeline
    intent: Get the Instagram timeline for a hashtag
    question: How many Instagram posts have been posted under a hashtag over a date range?
  - id: getConsolidatedIgPosts
    intent: Get Instagram posts for a hashtag
    question: Can I pull Instagram posts that use a particular hashtag?
  - id: getLocationPoints
    intent: Get location points for a hashtag
    question: Which locations are associated with a hashtag?
  - id: getConsolidatedParticipants
    intent: Get participants for a hashtag
    question: Who are the participants using a hashtag over a date range?
  - id: getParticipantsCount
    intent: Count participants for a hashtag
    question: How many people have used a hashtag in a date range?
  - id: getConsolidatedPictures
    intent: Get pictures for a hashtag
    question: Can I get the pictures posted under a hashtag?
  - id: searchTweetsCount
    intent: Count tweets for a hashtag
    question: How many tweets mention a hashtag in a date range?
  phrasing_ops: 29
  slug: metricool-hashtags-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Hashtags Tracker Api Service API from Metricool — 4 operation(s) for hashtags tracker api service.
  name: Metricool Hashtags Tracker Api Service API
  phrasing_intents:
  - id: purchaseDays
    intent: Buy more hashtag tracking days
    question: How do I buy more days of hashtag tracking?
  - id: getHashtagSessions
    intent: List hashtag tracking sessions
    question: What hashtag tracking sessions have I run?
  - id: createSession
    intent: Start a hashtag tracking session
    question: How do I start tracking a hashtag for a set duration?
  - id: executeManualSync
    intent: Run a manual consolidation of a session
    question: How do I manually consolidate the results of a hashtag session?
  - id: distributionHashtagsTracker
    intent: Get hashtag distribution over time
    question: How did a hashtag perform across networks over a date range?
  phrasing_ops: 5
  slug: metricool-hashtags-tracker-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Health Check API API from Metricool — 4 operation(s) for health check api.
  name: Metricool Health Check API
  phrasing_intents:
  - id: health
    intent: Check the service is up
    question: Is the Metricool service up and responding?
  - id: live
    intent: Check liveness with memory monitoring
    question: Is the service up and how much memory is it using?
  - id: metrics
    intent: Get detailed JVM metrics
    question: What JVM metrics are available for the service?
  - id: ready
    intent: Check readiness with dependency verification
    question: Is the service ready to accept traffic?
  phrasing_ops: 4
  slug: metricool-health-check-api-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The ICS Calendar Rest Services for Metricool calendar (scheduler) API from Metricool — 7 operation(s) for ics calendar rest services for metricool calendar (scheduler).
  name: Metricool ICS Calendar Rest Services for Metricool calendar (scheduler) API
  phrasing_intents:
  - id: findCalendars
    intent: List public calendars
    question: Which public calendars are stored in the scheduler database?
  - id: getSelectCalendars
    intent: Search assigned calendars
    question: Which calendars are assigned to a particular user or mark?
  - id: getCalendarFromURL
    intent: Fetch calendar metadata from an ICS URL
    question: Can I read calendar metadata from an ICS file URL without storing it?
  - id: addCalendar
    intent: Assign a calendar to a user or blog
    question: How do I assign a system calendar to a user or blog?
  - id: removeCalendar
    intent: Unassign a calendar from a user or blog
    question: How do I stop a user or blog from seeing a calendar?
  - id: refreshCalendarCache
    intent: Refresh a calendar's cache
    question: Can I force the scheduler to reload a calendar's events?
  - id: getCalendarEvents
    intent: Get a calendar's events in a time period
    question: What events are on a calendar between two dates?
  - id: addTypeCalendar
    intent: Create a calendar of a given type
    question: How do I create a user calendar and assign it to a user?
  phrasing_ops: 8
  slug: metricool-ics-calendar-rest-services-for-metricool-calendar-scheduler-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Inbox Notes Api Service API from Metricool — 3 operation(s) for inbox notes api service.
  name: Metricool Inbox Notes Api Service API
  phrasing_intents:
  - id: getNotes
    intent: List notes on inbox conversations
    question: Which notes have been left on conversations with a given participant?
  - id: createNote
    intent: Add a note to an inbox conversation
    question: How do I leave a note on a conversation in the inbox?
  - id: getMentionableUsers
    intent: List users who can be mentioned in inbox notes
    question: Who can I mention in a note on a brand's inbox?
  - id: updateNote
    intent: Edit an inbox note
    question: How do I edit a note I already left on a conversation?
  - id: deleteNote
    intent: Delete an inbox note
    question: How do I remove a note from a brand's inbox?
  phrasing_ops: 5
  slug: metricool-inbox-notes-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Inbox Status Change Api Service API from Metricool — 1 operation(s) for inbox status change api service.
  name: Metricool Inbox Status Change Api Service API
  phrasing_intents:
  - id: changeStatus_1
    intent: Change a conversation's status
    question: How do I mark a conversation as resolved or unread?
  phrasing_ops: 1
  slug: metricool-inbox-status-change-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Instagram Analytics Service API from Metricool — 6 operation(s) for instagram analytics service.
  name: Metricool Instagram Analytics Service API
  phrasing_intents:
  - id: getInstagramCollabs
    intent: List Instagram collaborative posts
    question: Which Instagram posts were published as collaborations over a date range?
  - id: getInstagramCollabsTimeline
    intent: Get the Instagram collabs timeline
    question: How has my Instagram collaboration activity trended over time?
  - id: getInstagramPosts
    intent: List Instagram posts
    question: Which Instagram posts did I publish over a date range?
  - id: getInstagramPostsHashtags_1
    intent: List hashtags used in Instagram posts
    question: What hashtags did I use in my Instagram posts over a date range?
  - id: getInstagramReels
    intent: List Instagram reels
    question: Which Instagram reels did I publish over a date range?
  - id: getInstagramStories
    intent: List Instagram stories
    question: Which Instagram stories did I publish over a date range?
  phrasing_ops: 6
  slug: metricool-instagram-analytics-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Integrations API from Metricool — 1 operation(s) for integrations.
  name: Metricool Integrations API
  phrasing_intents:
  - id: authorize
    intent: Authorize the TikTok App Center integration
    question: How do I connect my TikTok App Center account to Metricool?
  phrasing_ops: 1
  slug: metricool-integrations-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Keywords Api Service API from Metricool — 1 operation(s) for keywords api service.
  name: Metricool Keywords Api Service API
  phrasing_intents:
  - id: getKeywords
    intent: Get advertising keywords
    question: What keywords were used in my campaigns between two dates?
  phrasing_ops: 1
  slug: metricool-keywords-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Legal terms api API from Metricool — 1 operation(s) for legal terms api.
  name: Metricool Legal terms API
  phrasing_intents:
  - id: getLegalTerms
    intent: Check a user's pending legal terms
    question: Has a user signed the latest terms and conditions?
  phrasing_ops: 1
  slug: metricool-legal-terms-api-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Library Posts Assignee Api Service API from Metricool — 2 operation(s) for library posts assignee api service.
  name: Metricool Library Posts Assignee Api Service API
  phrasing_intents:
  - id: getAssignableUsers
    intent: List users who can be assigned to library posts
    question: Which team members can be assigned to library posts?
  - id: updateAssignee
    intent: Assign or unassign a responsible user for a library post
    question: How do I assign a team member to a library post?
  phrasing_ops: 2
  slug: metricool-library-posts-assignee-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Library Posts State Api Service API from Metricool — 5 operation(s) for library posts state api service.
  name: Metricool Library Posts State Api Service API
  phrasing_intents:
  - id: updateStatesInBulk
    intent: Set or clear states of several library posts
    question: How do I move many library posts to a different workflow state at once?
  - id: updateState
    intent: Set or clear a library post's workflow state
    question: How do I move a single library post to a different workflow state?
  - id: getStates
    intent: List a brand's library workflow states
    question: What workflow states are defined for my brand's library?
  - id: createState
    intent: Create a library workflow state
    question: How do I add a new state to my library workflow?
  - id: modifyState
    intent: Rename or recolor a library workflow state
    question: How do I rename an existing library state?
  - id: deleteState
    intent: Delete a library workflow state
    question: How do I remove a library state?
  - id: moveState
    intent: Reorder a library workflow state
    question: How do I change the order of states in my library workflow?
  phrasing_ops: 7
  slug: metricool-library-posts-state-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Linkedin Analytics Service API from Metricool — 2 operation(s) for linkedin analytics service.
  name: Metricool Linkedin Analytics Service API
  phrasing_intents:
  - id: downloadNewsLettersCSV
    intent: Download LinkedIn newsletters created in a period
    question: How do I get a CSV of LinkedIn newsletters created between two dates?
  - id: downloadPostsCSV
    intent: Download LinkedIn posts created in a period
    question: How do I export LinkedIn posts created between two dates?
  phrasing_ops: 2
  slug: metricool-linkedin-analytics-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Linkin Bio Service API from Metricool — 10 operation(s) for linkin bio service.
  name: Metricool Linkin Bio Service API
  phrasing_intents:
  - id: addCatalogButton
    intent: Add a shop button to an Instagram bio link
    question: How do I add a shop button to my Instagram bio link?
  - id: addCatalogItems
    intent: Add pictures to an Instagram bio link
    question: How do I add product pictures to my Instagram bio link?
  - id: deleteCatalogImage
    intent: Delete a photo from an Instagram bio link
    question: How do I remove a photo from my Instagram bio link?
  - id: deleteCatalogItem
    intent: Delete an item from an Instagram bio link
    question: How do I delete an item from my Instagram bio link?
  - id: editCatalogButton
    intent: Edit a button on an Instagram bio link
    question: How do I change the text or link of a button on my Instagram bio link?
  - id: editCatalogItem
    intent: Edit an item on an Instagram bio link
    question: How do I change the link of an item on my Instagram bio link?
  - id: getInstagramButtonsBioCatalog
    intent: List the buttons on an Instagram bio link
    question: What buttons are on my Instagram bio link?
  - id: getInstagramBioCatalog
    intent: Get the contents of an Instagram bio link
    question: What does my Instagram bio link contain?
  phrasing_ops: 10
  slug: metricool-linkin-bio-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Lists API from Metricool — 25 operation(s) for lists.
  name: Metricool Lists API
  phrasing_intents:
  - id: getLists
    intent: List my content lists
    question: What content lists have I created?
  - id: createList
    intent: Create a content list
    question: How do I create a new content list?
  - id: deleteList
    intent: Delete a content list
    question: How do I delete a content list?
  - id: enableList
    intent: Enable or disable a content list
    question: How do I turn a content list on or off?
  - id: getList
    intent: Get a content list
    question: What are the details of one content list?
  - id: getListPosts
    intent: List posts in a content list
    question: What posts are in a content list?
  - id: addListPostsFromCSV
    intent: Add posts to a list from CSV (deprecated)
    question: Can I still add posts to a list from a CSV file?
  - id: createListPost
    intent: Add a post to a content list
    question: How do I add a single post to a content list?
  phrasing_ops: 25
  slug: metricool-lists-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Looker studio connector Api Service API from Metricool — 2 operation(s) for looker studio connector api service.
  name: Metricool Looker studio connector Api Service API
  phrasing_intents:
  - id: getTable
    intent: Get Looker Studio field values
    question: How do I pull specific field values from Looker Studio into Metricool?
  - id: getTableWithPOST
    intent: Get Looker Studio field values with a POST
    question: Can I fetch Looker Studio field values with a POST request?
  - id: getFields
    intent: List dynamic fields for Looker Studio
    question: What dynamic fields are available for Looker Studio?
  phrasing_ops: 3
  slug: metricool-looker-studio-connector-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Media Api Service API from Metricool — 4 operation(s) for media api service.
  name: Metricool Media Api Service API
  phrasing_intents:
  - id: mergeUploadedChunks
    intent: Merge uploaded video chunks into a file
    question: How do I stitch together the chunks of a video I uploaded?
  - id: searchPhotos
    intent: Search photos
    question: Can I find photos by keyword?
  - id: publicThumbnail
    intent: Get a thumbnail of a video at a second
    question: How do I get a still frame from a video at a specific second?
  - id: searchVideos
    intent: Search videos
    question: Can I find videos by keyword and minimum duration?
  phrasing_ops: 4
  slug: metricool-media-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: Operations for direct S3 uploads using presigned URLs
  name: Metricool Media - S3 Direct Upload API
  phrasing_intents:
  - id: getUploadTransactionInfo
    intent: Get S3 upload transaction info
    question: What metadata is stored for a file I uploaded to S3?
  - id: createUploadTransaction
    intent: Start an S3 upload transaction
    question: How do I upload a large file to S3 through Metricool?
  - id: abortUploadTransaction
    intent: Abort an S3 upload transaction
    question: How do I cancel an upload that's still in progress?
  - id: completeUploadTransaction
    intent: Complete an S3 upload transaction
    question: How do I finish a multipart upload to S3?
  phrasing_ops: 4
  slug: metricool-media-s3-direct-upload-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Meta Ads Analytics Service API from Metricool — 1 operation(s) for meta ads analytics service.
  name: Metricool Meta Ads Analytics Service API
  phrasing_intents:
  - id: downloadCampaignsCSV
    intent: Download Facebook Ads campaigns as CSV
    question: How do I export the Facebook Ads campaigns updated in a date range?
  phrasing_ops: 1
  slug: metricool-meta-ads-analytics-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Notification Preferences Api Service API from Metricool — 2 operation(s) for notification preferences api service.
  name: Metricool Notification Preferences Api Service API
  phrasing_intents:
  - id: get_5
    intent: Get a user's notification preferences
    question: What notification preferences does a user have set?
  - id: update_5
    intent: Update a user's notification preferences
    question: Can I turn off a single notification type for a user?
  - id: updateEmailGloballyOff
    intent: Turn off all email notifications for a user
    question: Can I stop all email notifications for a user at once?
  phrasing_ops: 3
  slug: metricool-notification-preferences-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Notifications Feed Api Service API from Metricool — 4 operation(s) for notifications feed api service.
  name: Metricool Notifications Feed Api Service API
  phrasing_intents:
  - id: getFeed
    intent: Read the in-app notification feed
    question: What notifications have I received in Metricool, newest first?
  - id: markAllNotificationsAsRead
    intent: Mark all notifications as read
    question: How do I clear my entire notification feed at once?
  - id: getUnreadCount
    intent: Count unread notifications
    question: How many unread notifications do I have?
  - id: markNotificationAsRead
    intent: Mark one notification as read or unread
    question: How do I mark a single notification as read?
  phrasing_ops: 4
  slug: metricool-notifications-feed-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Offline Report Service API from Metricool — 1 operation(s) for offline report service.
  name: Metricool Offline Report Service API
  phrasing_intents:
  - id: list
    intent: List offline report templates (deprecated)
    question: Is there still a deprecated endpoint for listing offline report templates?
  phrasing_ops: 1
  slug: metricool-offline-report-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Organization Api Service API from Metricool — 2 operation(s) for organization api service.
  name: Metricool Organization Api Service API
  phrasing_intents:
  - id: getAccessibleOrganizations
    intent: List organizations I can act on
    question: Which organizations can I manage or collaborate on?
  - id: getOrganization
    intent: Get my own organization's settings
    question: What is the display name and owner of my own organization?
  - id: renameOrganization
    intent: Rename my own organization
    question: How do I change the display name of my own organization?
  phrasing_ops: 3
  slug: metricool-organization-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Organization Brands Api Service API from Metricool — 1 operation(s) for organization brands api service.
  name: Metricool Organization Brands Api Service API
  phrasing_intents:
  - id: getBrands
    intent: List brands available to assign to collaborators
    question: Which brands can I assign to a collaborator in my organization?
  phrasing_ops: 1
  slug: metricool-organization-brands-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Organization Collaborators Api Service API from Metricool — 4 operation(s) for organization collaborators api service.
  name: Metricool Organization Collaborators Api Service API
  phrasing_intents:
  - id: getCollaborators
    intent: List an organization's collaborators
    question: Who are the people with access to my organization?
  - id: updateCollaboratorAssignments
    intent: Assign brands to a collaborator
    question: How do I give a team member access to certain brands?
  - id: deleteCollaborator
    intent: Remove a collaborator from an organization
    question: How do I remove someone from my organization?
  - id: resendActivationLink_2
    intent: Resend a collaborator's invitation
    question: How do I resend an invitation to a collaborator who hasn't accepted?
  - id: addCollaborator
    intent: Invite a new collaborator to an organization
    question: How do I invite a new person to my organization?
  phrasing_ops: 5
  slug: metricool-organization-collaborators-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Organization Roles Api Service API from Metricool — 2 operation(s) for organization roles api service.
  name: Metricool Organization Roles Api Service API
  phrasing_intents:
  - id: getRoles_2
    intent: List an organization's roles
    question: What roles exist in my organization?
  - id: createRole
    intent: Create a role in an organization
    question: How do I define a new role with specific actions?
  - id: deleteRole_1
    intent: Delete an organization role
    question: How do I remove a role from my organization?
  - id: updateRole_1
    intent: Update an organization role
    question: How do I change the actions on an existing role?
  phrasing_ops: 4
  slug: metricool-organization-roles-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Organization Team Members Api Service API from Metricool — 3 operation(s) for organization team members api service.
  name: Metricool Organization Team Members Api Service API
  phrasing_intents:
  - id: getTeamMembers_1
    intent: List an organization's team members
    question: Who are the members of my organization?
  - id: addTeamMember
    intent: Invite a new team member
    question: How do I add a new person to my organization?
  - id: removeTeamMember
    intent: Remove a team member
    question: How do I remove someone from my organization?
  - id: updateTeamMemberRole
    intent: Change a team member's role
    question: How do I change a team member's role?
  - id: resendInvitation
    intent: Resend a team member's invitation
    question: How do I resend an invitation to a team member?
  phrasing_ops: 5
  slug: metricool-organization-team-members-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Payment Methods Api Service API from Metricool — 2 operation(s) for payment methods api service.
  name: Metricool Payment Methods Api Service API
  phrasing_intents:
  - id: getUserPaymentMethods
    intent: List my saved payment methods
    question: Which credit cards or bank accounts have I saved for payments?
  - id: deletePaymentMethod
    intent: Remove a saved payment method
    question: How do I remove a card I no longer use?
  phrasing_ops: 2
  slug: metricool-payment-methods-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Performance Dashboard Anonymous Link Api Service API from Metricool — 1 operation(s) for performance dashboard anonymous link api service.
  name: Metricool Performance Dashboard Anonymous Link Api Service API
  phrasing_intents:
  - id: getAnonymousLink
    intent: Get a campaign dashboard's anonymous link
    question: Is there an anonymous link for a campaign dashboard?
  - id: createAnonymousLink
    intent: Generate an anonymous link for a campaign dashboard
    question: How do I create a new anonymous link for a campaign dashboard?
  - id: revokeAnonymousLink
    intent: Revoke a campaign dashboard's anonymous link
    question: How do I revoke the anonymous link for a campaign dashboard?
  phrasing_ops: 3
  slug: metricool-performance-dashboard-anonymous-link-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Performance Dashboard Categorization Progress API from Metricool — 1 operation(s) for performance dashboard categorization progress.
  name: Metricool Performance Dashboard Categorization Progress API
  phrasing_intents:
  - id: getProgress
    intent: Get auto-categorization progress for a dashboard
    question: How far along is auto-categorization on my performance dashboard?
  phrasing_ops: 1
  slug: metricool-performance-dashboard-categorization-progress-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Performance Dashboard Insights API from Metricool — 2 operation(s) for performance dashboard insights.
  name: Metricool Performance Dashboard Insights API
  phrasing_intents:
  - id: getDashboardInsights
    intent: Get AI insights for a campaign dashboard
    question: What does the AI say about my campaign dashboard?
  - id: editInsightSection
    intent: Edit one section of a campaign dashboard
    question: How do I overwrite the Instagram insights section on a dashboard?
  - id: regenerateInsightSection
    intent: Regenerate one section of a campaign dashboard
    question: Can I ask the AI to rewrite one dashboard section?
  phrasing_ops: 3
  slug: metricool-performance-dashboard-insights-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Performance Dashboards Api Service API from Metricool — 10 operation(s) for performance dashboards api service.
  name: Metricool Performance Dashboards Api Service API
  phrasing_intents:
  - id: getDashboards
    intent: List active performance dashboards
    question: Which performance dashboards exist for my brand?
  - id: create_4
    intent: Create a performance dashboard
    question: How do I create a new performance dashboard for a campaign?
  - id: getDashboard
    intent: Get a performance dashboard
    question: What are the settings of one performance dashboard?
  - id: delete_3
    intent: Delete a performance dashboard
    question: How do I delete a performance dashboard?
  - id: updateDashboard
    intent: Update a performance dashboard
    question: Can I change the title or description of a performance dashboard?
  - id: getDashboardAnalytics
    intent: Get a dashboard's performance metrics
    question: How are the posts on my performance dashboard performing?
  - id: getDashboardSocialContent
    intent: List content available for a dashboard
    question: What content is available to add to my performance dashboard?
  - id: getBestPosts
    intent: Get a dashboard's best posts
    question: Which posts on my dashboard performed best by impressions or interactions?
  phrasing_ops: 15
  slug: metricool-performance-dashboards-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Ping Service API from Metricool — 1 operation(s) for ping service.
  name: Metricool Ping Service API
  phrasing_intents:
  - id: pong
    intent: Ping the Metricool service
    question: Is the Metricool service up right now?
  phrasing_ops: 1
  slug: metricool-ping-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Pinterest Analytics Api Service API from Metricool — 1 operation(s) for pinterest analytics api service.
  name: Metricool Pinterest Analytics Api Service API
  phrasing_intents:
  - id: getPins
    intent: Get Pinterest analytics for a date range
    question: How do I pull Pinterest analytics for a date range?
  phrasing_ops: 1
  slug: metricool-pinterest-analytics-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Planner Notes Mentions Api Service API from Metricool — 1 operation(s) for planner notes mentions api service.
  name: Metricool Planner Notes Mentions Api Service API
  phrasing_intents:
  - id: getMentionableUsers_1
    intent: List users who can be mentioned in planner notes
    question: Who can I mention in a brand's planner note?
  phrasing_ops: 1
  slug: metricool-planner-notes-mentions-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Planner Notifications ApiService API from Metricool — 1 operation(s) for planner notifications apiservice.
  name: Metricool Planner Notifications ApiService API
  phrasing_intents:
  - id: getConfiguration
    intent: Get the scheduler notification configuration
    question: What email and device list is the scheduler notifications config set to?
  - id: updateConfiguration
    intent: Update the scheduler notification configuration
    question: How do I change which emails and devices receive scheduler notifications?
  phrasing_ops: 2
  slug: metricool-planner-notifications-apiservice-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Planner Service API from Metricool — 11 operation(s) for planner service.
  name: Metricool Planner Service API
  phrasing_intents:
  - id: getBlueskySuggestions
    intent: Suggest Bluesky accounts
    question: Which Bluesky accounts are suggested for my posts?
  - id: getLocations
    intent: Search Facebook locations
    question: How do I find a Facebook location for a post?
  - id: getFacebookSuggestions
    intent: Suggest Facebook accounts
    question: Which Facebook accounts are suggested for my posts?
  - id: getCandidatePostCountForAutomation
    intent: Count Instagram posts candidates for automation
    question: How many Instagram posts are candidates for automation?
  - id: requiredInstagramScopesToPublish
    intent: List Instagram scopes needed to publish
    question: Which Instagram scopes are required to publish posts?
  - id: getInstagramHashtagsSuggestions
    intent: Suggest Instagram hashtags
    question: Which hashtags are suggested for my Instagram posts?
  - id: getLinkedInSuggestionsV1
    intent: Suggest LinkedIn companies (legacy)
    question: Which LinkedIn companies are suggested for my posts?
  - id: getNormalizedImageUrl
    intent: Normalize an image URL
    question: How do I normalize an image URL for my posts?
  phrasing_ops: 11
  slug: metricool-planner-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Post Comments Api Service API from Metricool — 3 operation(s) for post comments api service.
  name: Metricool Post Comments Api Service API
  phrasing_intents:
  - id: getComments
    intent: List comments on a post
    question: What comments have been left on a post in my inbox?
  - id: postComment
    intent: Comment on a post
    question: How do I comment on a post in my inbox?
  - id: deleteComment
    intent: Delete a post comment
    question: How do I delete a comment from a post?
  - id: verifyAuthorizationsComments
    intent: Check comment authorizations
    question: Which social accounts am I authorized to comment on?
  - id: verifyScopes_2
    intent: Check comment scopes (deprecated)
    question: Is the old comment scopes endpoint still supported?
  phrasing_ops: 5
  slug: metricool-post-comments-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Posts Api Service API from Metricool — 11 operation(s) for posts api service.
  name: Metricool Posts Api Service API
  phrasing_intents:
  - id: retrievePosts
    intent: List a brand's library posts
    question: What posts are saved in my brand's library?
  - id: create_6
    intent: Create a library post from media
    question: How do I save a reusable post with images that I can schedule later?
  - id: retrievePost
    intent: Get a library post
    question: What text and media are in one library post?
  - id: update_3
    intent: Update a library post
    question: How do I change the text of a library post?
  - id: delete_5
    intent: Delete a library post
    question: How do I remove a saved post from the library?
  - id: retrieveEvents
    intent: List events for a library post
    question: What actions have been taken on a library post?
  - id: retrievePosts_1
    intent: List scheduled posts
    question: Which posts are scheduled between two dates?
  - id: updatePosts
    intent: Send scheduled posts to review
    question: How do I send several scheduled posts to review at once?
  phrasing_ops: 19
  slug: metricool-posts-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Profile Settings Service API from Metricool — 4 operation(s) for profile settings service.
  name: Metricool Profile Settings Service API
  phrasing_intents:
  - id: getLastSyncs
    intent: Get the last syncs for my profile
    question: When did my profile last sync?
  - id: getUserReportSections
    intent: Get my report sections
    question: Which report sections are available to me?
  - id: getUserSubscription
    intent: Get my subscription details
    question: What subscription is my account on?
  - id: setBrandTimezone
    intent: Set my brand's timezone
    question: How do I change the timezone my brand uses?
  phrasing_ops: 4
  slug: metricool-profile-settings-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Recommendations Api Service API from Metricool — 2 operation(s) for recommendations api service.
  name: Metricool Recommendations Api Service API
  phrasing_intents:
  - id: getRecommendations
    intent: Get advertising recommendations
    question: What recommendations does Metricool have for my advertising?
  - id: applyRecommendations
    intent: Apply several advertising recommendations
    question: Can I apply multiple recommendations in one request?
  - id: applyRecommendation
    intent: Apply one advertising recommendation
    question: Can I accept a single ad recommendation?
  phrasing_ops: 3
  slug: metricool-recommendations-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Report Api Service API from Metricool — 3 operation(s) for report api service.
  name: Metricool Report Api Service API
  phrasing_intents:
  - id: list_2
    intent: List report history (deprecated)
    question: How do I see the report history for a blog with the older capped endpoint?
  - id: listPaged
    intent: List report history with paging
    question: Can I page through a blog's report history?
  - id: getReportStatusInfo
    intent: Check a report's status
    question: Has a report finished running yet?
  - id: delete_1
    intent: Soft-delete a report
    question: How do I delete a report without removing it permanently?
  - id: changeStatusNewReport
    intent: Record a report's execution result
    question: How do I mark a report as finished and attach its file path?
  phrasing_ops: 5
  slug: metricool-report-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Reviews Api Service API from Metricool — 2 operation(s) for reviews api service.
  name: Metricool Reviews Api Service API
  phrasing_intents:
  - id: getReviews
    intent: List reviews from the inbox
    question: What reviews have come in on my inbox?
  - id: postReply
    intent: Reply to a review
    question: How do I reply to a customer review?
  - id: deleteReply
    intent: Delete a review reply
    question: Can I delete a reply I already posted to a review?
  phrasing_ops: 3
  slug: metricool-reviews-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Scheduled Post Events Api Service API from Metricool — 1 operation(s) for scheduled post events api service.
  name: Metricool Scheduled Post Events Api Service API
  phrasing_intents:
  - id: getPostEvents
    intent: List events for a scheduled post
    question: What happened when a scheduled post was published?
  phrasing_ops: 1
  slug: metricool-scheduled-post-events-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Scheduled Post Notes Api Service API from Metricool — 3 operation(s) for scheduled post notes api service.
  name: Metricool Scheduled Post Notes Api Service API
  phrasing_intents:
  - id: getScheduledPostNote
    intent: Get notes on a scheduled post
    question: What notes have been added to a scheduled social media post?
  - id: createScheduledPostNote
    intent: Add a note to a scheduled post
    question: How do I add a note to a scheduled social media post?
  - id: setScheduledPostNotesStatus
    intent: Set the status of scheduled post notes
    question: How do I change the status of notes on a scheduled post?
  - id: updateScheduledPostNote
    intent: Edit a note on a scheduled post
    question: How do I edit an existing note on a scheduled post?
  - id: deleteScheduledPostNoteScheduler
    intent: Delete a note from a scheduled post
    question: How do I remove a note from a scheduled social media post?
  phrasing_ops: 5
  slug: metricool-scheduled-post-notes-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Settings API from Metricool — 5 operation(s) for settings.
  name: Metricool Settings API
  phrasing_intents:
  - id: getUser
    intent: Get an agency client's settings
    question: How do I see the settings of an agency client?
  - id: updateUser
    intent: Update an agency client's settings
    question: How do I change an agency client's language or timezone?
  - id: sendTestMail_1
    intent: Activate an agency client
    question: How do I activate an agency client with a token and password?
  - id: updateUserCredentials
    intent: Change an agency client's password
    question: How do I reset an agency client's password?
  - id: findAllPayments
    intent: List all agency payments
    question: What payments have been made to the agency?
  - id: resendEmailVerificationCode
    intent: Resend an email verification code
    question: How do I resend the email verification code for a user?
  phrasing_ops: 6
  slug: metricool-settings-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Settings - User Devices API from Metricool — 2 operation(s) for settings - user devices.
  name: Metricool Settings - User Devices API
  phrasing_intents:
  - id: getDevices
    intent: List a user's known devices
    question: Which devices has a user signed in from?
  - id: revokeDevice
    intent: Revoke a known device
    question: How do I revoke a suspicious device from a user's account?
  phrasing_ops: 2
  slug: metricool-settings-user-devices-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Smart Links Api Service API from Metricool — 7 operation(s) for smart links api service.
  name: Metricool Smart Links Api Service API
  phrasing_intents:
  - id: find
    intent: Find smart links by slug
    question: How do I look up a smart link by its slug?
  - id: createSM
    intent: Create a smart link
    question: How do I create a smart link with a slug and content?
  - id: getLite
    intent: Get a lightweight smart link summary
    question: Can I get a minimal summary of my smart links?
  - id: isSlugAvailable
    intent: Check if a smart link slug is free
    question: Is a particular slug still available for a smart link?
  - id: getInfo
    intent: Get a smart link's details
    question: How do I see the content and settings of one smart link?
  - id: updateInfo
    intent: Update a smart link's content
    question: How do I change the content of an existing smart link?
  - id: delete_7
    intent: Delete a smart link
    question: How do I delete a smart link I no longer need?
  - id: getButtons
    intent: Get button analytics for a smart link
    question: How many times were the buttons on a smart link clicked?
  phrasing_ops: 10
  slug: metricool-smart-links-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Stats Service API from Metricool — 79 operation(s) for stats service.
  name: Metricool Stats Service API
  phrasing_intents:
  - id: deleteAccountPicture
    intent: Delete a profile picture (deprecated)
    question: Is there an older endpoint for removing a user's profile picture?
  - id: getAdwordsAds
    intent: List Google Ads campaigns
    question: Which Google Ads campaigns are tracked for my account?
  - id: getAdwordsCampaingsOld
    intent: List Google Ads campaigns (legacy)
    question: Is there an older endpoint for Google Ads campaigns?
  - id: getAdwordsKeywordsV1
    intent: List Google Ads keywords (legacy)
    question: Is there an older endpoint for Google Ads keywords?
  - id: getComunityAgeDistribution
    intent: Get followers' age distribution
    question: What age groups make up my followers?
  - id: getAggregation
    intent: Get one aggregated metric value
    question: What is the aggregated value of one metric for a period?
  - id: getAggregations
    intent: Get aggregated metrics by category
    question: Which metrics are aggregated for a category over the period?
  - id: getBestTimes
    intent: Get best posting times (deprecated)
    question: Is there an older endpoint for best posting times?
  phrasing_ops: 79
  slug: metricool-stats-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Stripewebhook API from Metricool — 1 operation(s) for stripewebhook.
  name: Metricool Stripewebhook API
  phrasing_intents:
  - id: stripeWebhookEndpoint
    intent: Receive Stripe webhook events
    question: How does Metricool receive Stripe payment events?
  phrasing_ops: 1
  slug: metricool-stripewebhook-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Studio Api Service API from Metricool — 8 operation(s) for studio api service.
  name: Metricool Studio Api Service API
  phrasing_intents:
  - id: getReportList
    intent: List Studio reports
    question: Which Studio reports have I created?
  - id: createReport
    intent: Generate a Studio report from a prompt
    question: How do I generate a new Studio report from a prompt?
  - id: createShortcut
    intent: Create a Studio report from a shortcut
    question: How do I create a Studio report from a shortcut template?
  - id: deleteReport
    intent: Delete a Studio report
    question: How do I delete a Studio report?
  - id: getAnonymousReportLink
    intent: Get a Studio report's anonymous link
    question: Is there a public link to share a Studio report without logging in?
  - id: createAnonymousReportLink
    intent: Generate a new anonymous link for a Studio report
    question: How do I generate a fresh public link for a Studio report?
  - id: revokeAnonymousReportLink
    intent: Revoke a Studio report's anonymous link
    question: How do I revoke the public link to a Studio report?
  - id: getReportVersions
    intent: List versions of a Studio report
    question: What versions exist for a Studio report?
  phrasing_ops: 12
  slug: metricool-studio-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Subscriptions Api Service API from Metricool — 6 operation(s) for subscriptions api service.
  name: Metricool Subscriptions Api Service API
  phrasing_intents:
  - id: getSubscriptionPlans
    intent: List subscription plans
    question: What plans can I subscribe to?
  - id: applyCoupon
    intent: Apply a coupon to a plan
    question: How do I see what a coupon would cost on a plan?
  - id: getUserSubscriptions
    intent: List my subscriptions (deprecated)
    question: What subscriptions do I have, using the old endpoint?
  - id: updateSubscription
    intent: Change my subscription plan
    question: How do I switch my plan?
  - id: createSubscription
    intent: Subscribe to a plan
    question: How do I sign up for a plan?
  - id: cancelSubscription
    intent: Cancel my subscription
    question: How do I cancel my subscription?
  - id: getBrandsComparisonOnDowngrade
    intent: Compare brands kept and lost on downgrade
    question: Which brands do I keep versus lose when downgrading?
  - id: getCurrentSubscription
    intent: Get my current subscription
    question: What plan am I on right now?
  phrasing_ops: 9
  slug: metricool-subscriptions-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Suggestions Service API from Metricool — 10 operation(s) for suggestions service.
  name: Metricool Suggestions Service API
  phrasing_intents:
  - id: getAge
    intent: Suggest age targeting for ads
    question: Which age groups perform best for my ad campaign?
  - id: getAudienceForecast
    intent: Forecast audience size for ads
    question: How many people will my audience reach?
  - id: getAudiencesAndInterests
    intent: Suggest audiences and interests for ads
    question: What audiences and interests match my ad?
  - id: getConversionEvents
    intent: Suggest conversion events for ads
    question: Which conversion events should I track for my ad?
  - id: getCurrencies
    intent: List currencies for ad targeting
    question: Which currencies can I target in my ads?
  - id: getGender
    intent: Suggest gender targeting for ads
    question: Which gender groups perform best for my ad?
  - id: getSuggestionsKeywords
    intent: Suggest keywords for ads
    question: What keywords should I target in my ads?
  - id: getLanguages
    intent: Suggest languages for ads
    question: Which languages should I target in my ads?
  phrasing_ops: 10
  slug: metricool-suggestions-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Third Party Apps Api Service API from Metricool — 2 operation(s) for third party apps api service.
  name: Metricool Third Party Apps Api Service API
  phrasing_intents:
  - id: connectedApplications
    intent: List connected third-party apps
    question: Which third-party apps have OAuth access to my account?
  - id: revokeConnection
    intent: Revoke a third-party app connection
    question: How do I disconnect an app that has access to my account?
  phrasing_ops: 2
  slug: metricool-third-party-apps-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The This endpoint returns the required configuration to embed Metricool in our partners' sites API from Metricool — 1 operation(s) for this endpoint returns the required configuration to embed metrico
  name: Metricool This endpoint returns the required configuration to embed Metricool in our partners' sites API
  phrasing_intents:
  - id: configuration
    intent: Get the embed configuration for a partner
    question: What do I need to embed Metricool on a partner's site?
  phrasing_ops: 1
  slug: metricool-this-endpoint-returns-the-required-configuration-to-embed-metricool-in-our-partners-sites-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Threads Analytics Api Service API from Metricool — 1 operation(s) for threads analytics api service.
  name: Metricool Threads Analytics Api Service API
  phrasing_intents:
  - id: downloadFacebookPostsCSV_2
    intent: Download Facebook Threads posts as CSV
    question: How do I export the Threads posts my account created over a date range?
  phrasing_ops: 1
  slug: metricool-threads-analytics-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The TikTok Analytics Service API from Metricool — 1 operation(s) for tiktok analytics service.
  name: Metricool TikTok Analytics Service API
  phrasing_intents:
  - id: downloadTikTokPostsCSV
    intent: Export TikTok posts created in a date range
    question: Can I get a CSV of TikTok posts published between two dates?
  phrasing_ops: 1
  slug: metricool-tiktok-analytics-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: Admin endpoints for managing TikTok webhook subscriptions
  name: Metricool TikTok Webhook Admin API
  phrasing_intents:
  - id: showComment
    intent: Un-hide a hidden TikTok comment
    question: How do I reverse a comment hidden by a keyword flow?
  - id: getCommentWebhookStatus
    intent: Check the comment webhook subscription
    question: Is the TikTok comment webhook currently subscribed?
  - id: subscribeToCommentWebhook
    intent: Subscribe to TikTok comment events
    question: How do I start receiving comment events from TikTok?
  phrasing_ops: 3
  slug: metricool-tiktok-webhook-admin-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The TikTok WH Service API from Metricool — 1 operation(s) for tiktok wh service.
  name: Metricool TikTok WH Service API
  phrasing_intents:
  - id: event
    intent: Send a deprecated TikTok webhook
    question: Is there still a deprecated endpoint for TikTok webhooks?
  phrasing_ops: 1
  slug: metricool-tiktok-wh-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Timezones Api Service API from Metricool — 1 operation(s) for timezones api service.
  name: Metricool Timezones Api Service API
  phrasing_intents:
  - id: getTimezones_1
    intent: List timezones
    question: Which timezones are available for my account?
  phrasing_ops: 1
  slug: metricool-timezones-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Titkok API from Metricool — 3 operation(s) for titkok.
  name: Metricool Titkok API
  phrasing_intents:
  - id: downloadHashtagsInMentionedVideos
    intent: Download hashtags from videos that mention an account
    question: Which hashtags appear in videos that mention my account?
  - id: downloadKeywordsInMentionedVideos
    intent: Download keywords from videos that mention an account
    question: Which keywords are in videos that mention my account?
  - id: downloadMentionedVideos
    intent: Download mentioned videos of a brand as CSV
    question: Can I download the videos that mention my brand as a CSV?
  phrasing_ops: 3
  slug: metricool-titkok-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Twitch Analytics Service API from Metricool — 4 operation(s) for twitch analytics service.
  name: Metricool Twitch Analytics Service API
  phrasing_intents:
  - id: getTwitchClips_1
    intent: List Twitch clips created in a date range
    question: How many Twitch clips did my streamer create between two dates?
  - id: getTwitchSubscriptions_1
    intent: List Twitch subscriptions active in a date range
    question: Which Twitch subscriptions were active between two dates?
  - id: getTwitchSubscriptionsDistribution
    intent: Break down Twitch subscribers by type
    question: What share of my Twitch subscribers are subbed at tier 1 versus tier 2?
  - id: getTwitchVideos_1
    intent: List Twitch videos created in a date range
    question: How many Twitch videos did my streamer upload between two dates?
  phrasing_ops: 4
  slug: metricool-twitch-analytics-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Twitter Analytics Api Service API from Metricool — 3 operation(s) for twitter analytics api service.
  name: Metricool Twitter Analytics Api Service API
  phrasing_intents:
  - id: downloadTwitterPostsCSV
    intent: Download a CSV of tweets posted
    question: Can I export the tweets I posted as a CSV for a date range?
  - id: getFollowsUnfollowsPerPostTimeline
    intent: Get follows and unfollows per post
    question: How did my followers change after each tweet?
  - id: getTwitterEvents_1
    intent: List accounts that followed or unfollowed
    question: Which accounts followed or unfollowed me on Twitter?
  phrasing_ops: 3
  slug: metricool-twitter-analytics-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The User contract events api service API from Metricool — 1 operation(s) for user contract events api service.
  name: Metricool User contract events api service API
  phrasing_intents:
  - id: registerContractEvent
    intent: Record a user's acceptance of legal changes
    question: How do I log that a user accepted new terms of service?
  phrasing_ops: 1
  slug: metricool-user-contract-events-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The User Settings Service API from Metricool — 2 operation(s) for user settings service.
  name: Metricool User Settings Service API
  phrasing_intents:
  - id: getUserSettings
    intent: Get my user settings
    question: What are my current user settings?
  - id: unlockUser
    intent: Unlock my user account
    question: How do I unlock my locked user account?
  phrasing_ops: 2
  slug: metricool-user-settings-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Users Api Service API from Metricool — 10 operation(s) for users api service.
  name: Metricool Users Api Service API
  phrasing_intents:
  - id: getUserInfo
    intent: Get my own user profile
    question: What are my own user settings and preferences?
  - id: existsUserWithEmail
    intent: Check if an email has a user
    question: Is there already a user with this email address?
  - id: updateRecoveryCredentials
    intent: Update account recovery settings
    question: Can I turn on account recovery credentials for my user?
  - id: getSavedTexts
    intent: List my saved texts
    question: What saved texts do I have?
  - id: createSavedText
    intent: Save a text snippet
    question: How do I save a reusable text like a bio or disclaimer?
  - id: getTagsFromSavedTexts
    intent: List tags used on saved texts
    question: Which tags have I used on my saved texts?
  - id: updateSavedText
    intent: Edit a saved text
    question: How do I change the text of a saved snippet?
  - id: deleteScheduledPostNote
    intent: Delete a saved text
    question: How do I delete a saved text snippet?
  phrasing_ops: 17
  slug: metricool-users-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Vendasta Rest Service API from Metricool — 2 operation(s) for vendasta rest service.
  name: Metricool Vendasta Rest Service API
  phrasing_intents:
  - id: purchaseGET
    intent: Get a purchase
    question: How do I look up a purchase by its ID?
  - id: purchasePOST
    intent: Create a purchase
    question: How do I create a new purchase?
  - id: session
    intent: Start a marketplace session
    question: How do I start a session to buy or sell on the marketplace?
  phrasing_ops: 3
  slug: metricool-vendasta-rest-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Webhook Base Api Service API from Metricool — 1 operation(s) for webhook base api service.
  name: Metricool Webhook Base Api Service API
  phrasing_intents:
  - id: verifyWebhookSubscription
    intent: Verify a webhook subscription
    question: How do I confirm my webhook subscription is still active?
  - id: catchAllEvents
    intent: Catch all events for a provider
    question: How do I receive every event from a provider through one catch-all endpoint?
  phrasing_ops: 2
  slug: metricool-webhook-base-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The Whitelabel Settings Api Service API from Metricool — 2 operation(s) for whitelabel settings api service.
  name: Metricool Whitelabel Settings Api Service API
  phrasing_intents:
  - id: getCustomization
    intent: Get the white label theme and chart colors
    question: What colors are set for my white label theme?
  - id: updateCustomization
    intent: Update the white label theme and chart colors
    question: How do I change the theme colors of my white label dashboard?
  - id: getToken
    intent: Get a white label login token
    question: How do I get a login token for a white label blog?
  phrasing_ops: 3
  slug: metricool-whitelabel-settings-api-service-api
- baseURL: https://app.metricool.com/api
  baseurl_source: declared
  description: The X Activity API Webhook API from Metricool — 1 operation(s) for x activity api webhook.
  name: Metricool X Activity API Webhook API
  phrasing_intents:
  - id: catchAll
    intent: Catch all activity webhook calls
    question: How do I receive all activity events from Metricool in one webhook?
  phrasing_ops: 1
  slug: metricool-x-activity-api-webhook-api
artifact_total: 196
common:
- group: other
  href: https://artifacts.apis.io/metricool/capabilities/metricool-capability-edges.yml
  title: Metricool Business Capability Map
  type: CapabilityMap
  url: capabilities/metricool-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/metricool/rules/metricool-rules.yml
  title: ''
  type: Spectral
  url: rules/metricool-rules.yml
- group: design
  href: https://artifacts.apis.io/metricool/json-ld/metricool-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/metricool-context.jsonld
- group: design
  href: https://artifacts.apis.io/metricool/vocabulary/metricool-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/metricool-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/metricool/conformance/metricool-conformance.yml
  title: ''
  type: Conformance
  url: conformance/metricool-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/metricool/plans/metricool-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/metricool-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/metricool/data-model/metricool-data-model.yml
  title: ''
  type: DataModel
  url: data-model/metricool-data-model.yml
- group: design
  href: https://artifacts.apis.io/metricool/errors/metricool-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/metricool-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/metricool/llms/metricool-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/metricool-llms.txt
- group: agent
  href: https://artifacts.apis.io/metricool/well-known/metricool-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/metricool-well-known.yml
- group: other
  href: https://artifacts.apis.io/metricool/hosts/metricool-hosts.yml
  title: ''
  type: Hosts
  url: hosts/metricool-hosts.yml
- group: other
  href: https://artifacts.apis.io/metricool/vendors/metricool-vendors.yml
  title: ''
  type: Vendors
  url: vendors/metricool-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://metricool.com/legal-notice/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.metricool.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://metricool.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://metricool.com/newsroom/
- group: start
  title: ''
  type: Login
  url: https://app.metricool.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://metricool.com/whats-new/
- group: docs
  title: ''
  type: Documentation
  url: https://help.metricool.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/metricool
- group: auth
  href: https://artifacts.apis.io/metricool/security/metricool-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metricool-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://metricool.com
- group: company
  title: ''
  type: Blog
  url: https://metricool.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://metricool.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://metricool.com/support
- group: commercial
  href: https://artifacts.apis.io/metricool/terms/metricool-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/metricool-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/metricool/privacy/metricool-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/metricool-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/metricool/eligibility/metricool-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/metricool-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/metricool/ai-preferences/metricool-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/metricool-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/metricool/data-license/metricool-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/metricool-data-license.yml
created: '2026-10-14'
description: Metricool is a social media management platform that helps creators, marketers, and agencies plan, schedule, and analyze content across multiple networks. It offers tools for content calendar, performance analytics, social ads reporting, and AI‑assisted post generation. Users can integrate Instagram, TikTok, YouTube, Threads, Twitter, and more, with features like hashtag tracking, competitor analysis, and campaign dashboards. Metricool also provides a certification program and educational resources for social media professionals.
finops:
- has_sources: true
  method: derived
  name: Metricool Finops
  primary_unit: subscription
  service_category: ''
  slug: metricool-finops
  template: false
image: https://metricool.com/wp-content/uploads/home-image-1.png
json_schemas:
- name: AdCampaign
  property_count: 52
  slug: metricool-ad-campaign
- name: AgencyEndClientBrandDto
  property_count: 9
  slug: metricool-agency-end-client-brand-dto
- name: AgencyEndClientCreationRequest
  property_count: 2
  slug: metricool-agency-end-client-creation-request
- name: AgencyPropertiesForUpdateDto
  property_count: 11
  slug: metricool-agency-properties-for-update-dto
- name: AgencySmtpConfigurationUpdateDto
  property_count: 3
  slug: metricool-agency-smtp-configuration-update-dto
- name: AgencySmtpTestRequestDto
  property_count: 2
  slug: metricool-agency-smtp-test-request-dto
- name: AgencyTeamMembersCreationRequest
  property_count: 2
  slug: metricool-agency-team-members-creation-request
- name: ApprovalTasksDecisionRequest
  property_count: 3
  slug: metricool-approval-tasks-decision-request
- name: AssistantMessageRequest
  property_count: 6
  slug: metricool-assistant-message-request
- name: BlueskyEvent
  property_count: 9
  slug: metricool-bluesky-event
- name: Board
  property_count: 5
  slug: metricool-board
- name: BrandRoleAssignment
  property_count: 8
  slug: metricool-brand-role-assignment
- name: CampaignCreationState
  property_count: 17
  slug: metricool-campaign-creation-state
- name: ConnectedApplicationDto
  property_count: 9
  slug: metricool-connected-application-dto
- name: JobInfoRequest
  property_count: 2
  slug: metricool-job-info-request
- name: JsonOkListResponseAd
  property_count: 3
  slug: metricool-json-ok-list-response-ad
- name: JsonOkListResponseAdgroup
  property_count: 3
  slug: metricool-json-ok-list-response-adgroup
- name: JsonOkListResponseAffiliateCoupon
  property_count: 3
  slug: metricool-json-ok-list-response-affiliate-coupon
- name: JsonOkListResponseAffiliateLinkDto
  property_count: 3
  slug: metricool-json-ok-list-response-affiliate-link-dto
- name: JsonOkListResponseAffiliationPaymentDto
  property_count: 3
  slug: metricool-json-ok-list-response-affiliation-payment-dto
- name: JsonOkListResponseAgencyEndClientBrandDto
  property_count: 3
  slug: metricool-json-ok-list-response-agency-end-client-brand-dto
- name: JsonOkListResponseAgencyEndClientDto
  property_count: 3
  slug: metricool-json-ok-list-response-agency-end-client-dto
- name: JsonOkListResponseAgencyTeamMemberCreationResult
  property_count: 3
  slug: metricool-json-ok-list-response-agency-team-member-creation-result
- name: JsonOkListResponseApprovalTask
  property_count: 3
  slug: metricool-json-ok-list-response-approval-task
- name: JsonOkListResponseBestTimes
  property_count: 3
  slug: metricool-json-ok-list-response-best-times
- name: JsonOkListResponseBlueskyCompetitor
  property_count: 3
  slug: metricool-json-ok-list-response-bluesky-competitor
- name: JsonOkListResponseBoard
  property_count: 3
  slug: metricool-json-ok-list-response-board
- name: JsonOkListResponseBrandSummaryPost
  property_count: 3
  slug: metricool-json-ok-list-response-brand-summary-post
- name: JsonOkListResponseCampaign
  property_count: 3
  slug: metricool-json-ok-list-response-campaign
- name: JsonOkListResponseDistributionItem
  property_count: 3
  slug: metricool-json-ok-list-response-distribution-item
- name: JsonOkListResponseHashtag
  property_count: 3
  slug: metricool-json-ok-list-response-hashtag
- name: JsonOkListResponseJobInfoResponse
  property_count: 3
  slug: metricool-json-ok-list-response-job-info-response
- name: JsonOkListResponseLanguageInfo
  property_count: 3
  slug: metricool-json-ok-list-response-language-info
- name: JsonOkListResponseString
  property_count: 3
  slug: metricool-json-ok-list-response-string
- name: JsonOkListResponseTeamMemberDto
  property_count: 3
  slug: metricool-json-ok-list-response-team-member-dto
- name: JsonOkListResponseTeamMemberRoleDto
  property_count: 3
  slug: metricool-json-ok-list-response-team-member-role-dto
- name: JsonOkListResponseTimelineSeries
  property_count: 3
  slug: metricool-json-ok-list-response-timeline-series
- name: JsonOkListResponseYoutubeCompetitor
  property_count: 3
  slug: metricool-json-ok-list-response-youtube-competitor
- name: JsonOkResponseAdPreview
  property_count: 3
  slug: metricool-json-ok-response-ad-preview
- name: JsonOkResponseAdvancedAnalyticsAddonDiscoveryEligibilityResponse
  property_count: 3
  slug: metricool-json-ok-response-advanced-analytics-addon-discovery-eligibility-response
- name: JsonOkResponseAgencyEndClientDto
  property_count: 3
  slug: metricool-json-ok-response-agency-end-client-dto
- name: JsonOkResponseAgencyPropertiesForUpdateDto
  property_count: 3
  slug: metricool-json-ok-response-agency-properties-for-update-dto
- name: JsonOkResponseAgencySmtpConfigurationDto
  property_count: 3
  slug: metricool-json-ok-response-agency-smtp-configuration-dto
- name: JsonOkResponseAgencySmtpTestResultDto
  property_count: 3
  slug: metricool-json-ok-response-agency-smtp-test-result-dto
- name: JsonOkResponseAgencyUserDto
  property_count: 3
  slug: metricool-json-ok-response-agency-user-dto
- name: JsonOkResponseAssistantMessageResponse
  property_count: 3
  slug: metricool-json-ok-response-assistant-message-response
- name: JsonOkResponseBoard
  property_count: 3
  slug: metricool-json-ok-response-board
- name: JsonOkResponseBoolean
  property_count: 3
  slug: metricool-json-ok-response-boolean
- name: JsonOkResponseCollectionString
  property_count: 3
  slug: metricool-json-ok-response-collection-string
- name: JsonOkResponseConsolidationRunDto
  property_count: 3
  slug: metricool-json-ok-response-consolidation-run-dto
- name: JsonOkResponseDouble
  property_count: 3
  slug: metricool-json-ok-response-double
- name: JsonOkResponseInteger
  property_count: 3
  slug: metricool-json-ok-response-integer
- name: JsonOkResponseJobInfoResponse
  property_count: 3
  slug: metricool-json-ok-response-job-info-response
- name: JsonOkResponseNaturalLanguageScheduledPostsResultDto
  property_count: 3
  slug: metricool-json-ok-response-natural-language-scheduled-posts-result-dto
- name: JsonOkResponseOpenedTasksCount
  property_count: 3
  slug: metricool-json-ok-response-opened-tasks-count
- name: JsonOkResponseReviewerPostsDecisionResponse
  property_count: 3
  slug: metricool-json-ok-response-reviewer-posts-decision-response
- name: JsonOkResponseSocialMediaSystemPromptResponse
  property_count: 3
  slug: metricool-json-ok-response-social-media-system-prompt-response
- name: JsonOkResponseSystemPromptResponse
  property_count: 3
  slug: metricool-json-ok-response-system-prompt-response
- name: JsonOkResponseUpdateAffiliationLinkResponse
  property_count: 3
  slug: metricool-json-ok-response-update-affiliation-link-response
- name: PageDeletedBrandDto
  property_count: 4
  slug: metricool-page-deleted-brand-dto
- name: PlannerList
  property_count: 54
  slug: metricool-planner-list
- name: PublicBlog
  property_count: 92
  slug: metricool-public-blog
- name: ScheduledPost
  property_count: 43
  slug: metricool-scheduled-post
- name: TeamMemberForUpdateDto
  property_count: 1
  slug: metricool-team-member-for-update-dto
- name: Tweet
  property_count: 46
  slug: metricool-tweet
- name: UpdateJobStatusRequest
  property_count: 1
  slug: metricool-update-job-status-request
jsonld:
- class_count: 120
  name: Metricool Context
  property_count: 806
  slug: metricool-context
layout: provider
modified: '2026-10-14'
name: Metricool
nav: Providers
network: true
overview: 'Metricool publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 124 APIs, including Addons Api Service API, Adgroups Api Service API, Admin API, and 121 more. Tagged areas include Company, Social Media, Marketing, Analytics, and Software-as-a-Service.


  The Metricool catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Metricool''s developer surface includes changelog, documentation, engineering blog, pricing, support, and 25 more developer resources.'
plans:
- name: Metricool Plans Pricing
  plan_count: 11
  slug: metricool-plans-pricing
- name: Metricool Price Estimates
  plan_count: 0
  slug: metricool-price-estimates
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Metricool API Rules
  rule_count: 11
  severity_counts:
    error: 5
    hint: 0
    info: 2
    warn: 4
  slug: metricool-rules
score:
  band: strong
  composite: 54.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 50.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.38
  coverage:
    artifact_dirs: 32
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 59.7
    developer_ergonomics: 16.3
    discoverability: 85.7
    operational_transparency: 33.3
  previous_composite: 54.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 123
    mcp: unknown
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
    score: 38.9
screenshot: https://apis.io/screenshots/metricool/metricool-2026-11-03T135545.png
security:
- kind: domain-security
  name: Metricool Domain Security
  slug: metricool-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: metricool
tags:
- Company
- Social Media
- Marketing
- Analytics
- Software-as-a-Service
website: https://metricool.com
---
