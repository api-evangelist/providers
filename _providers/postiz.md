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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 131
  human_in_the_loop: 2
  name: Postiz Agentic Access
  operation_count: 220
  slug: postiz-agentic-access
  summary_line: 220 operations · 131 acting · 2 human-in-the-loop
api_count: 3
apis:
- description: Configure a webhook URL in Postiz to receive an HTTP POST notifying your own systems when a post is published, so you can sync downstream tools such as spreadsheets, Slack, or a CRM. Webhooks are conf
  name: Postiz Webhooks
  slug: webhooks
- baseURL: https://api.postiz.com/public/v1
  baseurl_source: declared
  description: Platform- and post-level analytics.
  name: Postiz Analytics API
  phrasing_intents:
  - id: AnalyticsController_getIntegration
    intent: Get analytics for an integration
    question: How many posts were published through an integration on a given date?
  - id: AnalyticsController_getPostAnalytics
    intent: Get analytics for a post
    question: How many views did a particular post get on a given date?
  phrasing_ops: 2
  slug: postiz-analytics-api
- baseURL: https://api.postiz.com/public/v1
  baseurl_source: declared
  description: Connected social media channels and scheduling slots.
  name: Postiz Integrations API
  phrasing_intents:
  - id: NoAuthIntegrationsController_getIntegrations
    intent: List integrations (no auth)
    question: Which integrations are connected to my account without an auth token?
  - id: IntegrationsController_deleteChannel
    intent: Disconnect a channel integration
    question: How do I disconnect a channel integration?
  - id: NoAuthIntegrationsController_connectSocialMedia
    intent: Connect a social media account
    question: How do I connect a social media account to my Postiz account?
  - id: NoAuthIntegrationsController_saveProviderPage
    intent: Connect a provider page (public)
    question: How do I connect a provider page from the public endpoint?
  - id: NoAuthIntegrationsController_extensionRefreshCookies
    intent: Refresh cookies for the browser extension
    question: How does the browser extension refresh its cookies?
  - id: IntegrationsController_saveProviderPage
    intent: Connect a provider page
    question: How do I connect a provider page to my account?
  - id: IntegrationsController_getInternalPlugs
    intent: List internal plugs for an integration
    question: What internal plugs are available for an integration?
  - id: IntegrationsController_getCustomers
    intent: List customers with integrations
    question: Which customers have integrations set up?
  phrasing_ops: 34
  slug: postiz-integrations-api
- baseURL: https://api.postiz.com/public/v1
  baseurl_source: declared
  description: Account notifications.
  name: Postiz Notifications API
  phrasing_intents:
  - id: NotificationsController_mainPageList
    intent: List notifications on the main page
    question: What notifications appear on the main notifications page?
  - id: NotificationsController_notifications
    intent: List notifications from the notifications list
    question: Can I fetch the notifications list from the notifications endpoint?
  phrasing_ops: 2
  slug: postiz-notifications-api
- baseURL: https://api.postiz.com/public/v1
  baseurl_source: declared
  description: Create, schedule, list, and delete posts.
  name: Postiz Posts API
  phrasing_intents:
  - id: PostsController_getStatistics
    intent: Get statistics for a post
    question: How many views and likes has a particular post received?
  - id: PostsController_getMissingContent
    intent: Check what a post is missing
    question: What content is missing from a post that I need to fill in?
  - id: PostsController_updateReleaseId
    intent: Set a release ID on a post
    question: How do I attach a release ID to an existing post?
  - id: PostsController_shouldShortlink
    intent: Check whether a post should get a shortlink
    question: Does a given post qualify for a shortlink?
  - id: PostsController_createComment
    intent: Comment on a post
    question: How do I add a comment to a post?
  - id: PostsController_getTags
    intent: List post tags
    question: What tags are available for posts?
  - id: PostsController_createTag
    intent: Create a post tag
    question: How do I create a new tag for posts?
  - id: PostsController_editTag
    intent: Edit a post tag
    question: How do I rename or edit an existing post tag?
  phrasing_ops: 28
  slug: postiz-posts-api
- baseURL: https://api.postiz.com/public/v1
  baseurl_source: declared
  description: Upload media files referenced by posts.
  name: Postiz Uploads API
  phrasing_intents:
  - id: uploadFile
    intent: Upload a file to the media library
    question: How do I upload a video or image file to Postiz?
  - id: uploadFromUrl
    intent: Upload a file from a URL
    question: Can I import a file into Postiz by pointing at its URL?
  phrasing_ops: 2
  slug: postiz-uploads-api
- description: Hosted, remote Model Context Protocol server run as part of the Postiz backend, exposing 11 tools for listing channels, reading platform settings schemas, scheduling and re-settings posts, and generat
  name: Postiz MCP Server
  slug: postiz-mcp-server
- baseURL: https://api.postiz.com/public/v1
  baseurl_source: declared
  description: The Admin API from Postiz — 3 operation(s) for admin.
  name: Postiz Admin API
  phrasing_intents:
  - id: AdminController_listErrors
    intent: List errors for a user on a platform
    question: Which errors has a user reported on a given platform?
  - id: AdminController_listPlatforms
    intent: List platforms that report errors
    question: Which platforms are reporting errors?
  - id: AdminController_getStats
    intent: Get error stats for a date range
    question: How many errors were reported between two dates?
  phrasing_ops: 3
  slug: postiz-admin-api
- baseURL: https://api.postiz.com/public/v1
  baseurl_source: declared
  description: The Announcements API from Postiz — 2 operation(s) for announcements.
  name: Postiz Announcements API
  phrasing_intents:
  - id: AnnouncementsController_getAnnouncements
    intent: List announcements
    question: What announcements have been posted?
  - id: AnnouncementsController_createAnnouncement
    intent: Post an announcement
    question: How do I post a site-wide announcement?
  - id: AnnouncementsController_deleteAnnouncement
    intent: Delete an announcement
    question: How do I remove an announcement?
  phrasing_ops: 3
  slug: postiz-announcements-api
- baseURL: https://api.postiz.com/public/v1
  baseurl_source: declared
  description: The Approved Apps API from Postiz — 2 operation(s) for approved apps.
  name: Postiz Approved Apps API
  phrasing_intents:
  - id: ApprovedAppsController_list
    intent: List apps approved for my account
    question: Which third-party apps have I approved for my account?
  - id: ApprovedAppsController_revoke
    intent: Revoke an approved app
    question: How do I disconnect an app I approved?
  phrasing_ops: 2
  slug: postiz-approved-apps-api
- baseURL: https://api.postiz.com/public/v1
  baseurl_source: declared
  description: The Auth API from Postiz — 10 operation(s) for auth.
  name: Postiz Auth API
  phrasing_intents:
  - id: AuthController_canRegister
    intent: Check whether a user can register
    question: Is a new user allowed to sign up on this service?
  - id: AuthController_register
    intent: Register a new user
    question: How do I sign up a new user with their email and password?
  - id: AuthController_login
    intent: Log in a user
    question: How do I authenticate an existing user with their email and password?
  - id: AuthController_forgot
    intent: Start a password reset
    question: How do I send a user a password reset link?
  - id: AuthController_forgotReturn
    intent: Complete a password reset
    question: How do I finish resetting a user's password with a reset token?
  - id: AuthController_mobileCallback
    intent: Complete mobile OAuth login
    question: How do I finish the OAuth login on a mobile app after the user approves?
  - id: AuthController_oauthLink
    intent: Get an OAuth login link for a provider
    question: How do I get a link to log in with Google or Apple?
  - id: AuthController_activate
    intent: Activate a user account
    question: How do I activate a user's account after they confirm their email?
  phrasing_ops: 10
  slug: postiz-auth-api
- baseURL: https://api.postiz.com/public/v1
  baseurl_source: declared
  description: The Autopost API from Postiz — 4 operation(s) for autopost.
  name: Postiz Autopost API
  phrasing_intents:
  - id: AutopostController_getAutoposts
    intent: List scheduled autoposts
    question: Which autoposts are scheduled to publish?
  - id: AutopostController_createAutopost
    intent: Schedule an autopost
    question: How do I schedule a post to publish automatically?
  - id: AutopostController_updateAutopost
    intent: Update an autopost
    question: Can I change the text of a scheduled autopost?
  - id: AutopostController_deleteAutopost
    intent: Delete an autopost
    question: Can I delete a scheduled autopost?
  - id: AutopostController_changeActive
    intent: Turn autoposting on or off
    question: How do I activate autoposting for a post?
  - id: AutopostController_sendWebhook
    intent: Send a webhook for an autopost
    question: Can I trigger a webhook for an autopost?
  phrasing_ops: 6
  slug: postiz-autopost-api
- baseURL: https://api.postiz.com/public/v1
  baseurl_source: declared
  description: The Billing API from Postiz — 20 operation(s) for billing.
  name: Postiz Billing API
  phrasing_intents:
  - id: BillingController_checkId
    intent: Check a billing ID
    question: How do I look up a billing ID?
  - id: BillingController_checkDiscount
    intent: Check whether a discount is applied
    question: Is a discount currently applied to my account?
  - id: BillingController_applyDiscount
    intent: Apply a discount to an account
    question: How do I apply a discount to a customer's account?
  - id: BillingController_finishTrial
    intent: End a trial period
    question: How do I end a customer's trial early?
  - id: BillingController_isTrialFinished
    intent: Check whether a trial has finished
    question: Has the trial period ended?
  - id: BillingController_embedded
    intent: Create an embedded billing portal
    question: How do I generate an embedded billing portal link?
  - id: BillingController_subscribe
    intent: Subscribe a customer to billing
    question: How do I subscribe a customer to billing?
  - id: BillingController_modifyPayment
    intent: Open the billing portal to change payment
    question: How do I let a customer change their payment method?
  phrasing_ops: 20
  slug: postiz-billing-api
- baseURL: https://api.postiz.com/public/v1
  baseurl_source: declared
  description: The Copilot API from Postiz — 5 operation(s) for copilot.
  name: Postiz Copilot API
  phrasing_intents:
  - id: CopilotController_chatAgent
    intent: Chat with the Copilot agent
    question: Can I send a message to the Copilot agent and get a reply?
  - id: CopilotController_agent
    intent: Use the Copilot agent endpoint
    question: Is there a direct agent endpoint for Copilot interactions?
  - id: CopilotController_calculateCredits
    intent: Calculate Copilot credits for a type
    question: How many Copilot credits does a given type cost?
  - id: CopilotController_getMessagesList
    intent: List messages in a Copilot thread
    question: What messages are in a Copilot thread?
  - id: CopilotController_getList
    intent: List Copilot sessions
    question: Which Copilot sessions exist?
  phrasing_ops: 5
  slug: postiz-copilot-api
- baseURL: https://api.postiz.com/public/v1
  baseurl_source: declared
  description: The Enterprise API from Postiz — 3 operation(s) for enterprise.
  name: Postiz Enterprise API
  phrasing_intents:
  - id: EnterpriseController_createUser
    intent: Create an enterprise user
    question: How do I add a new user to our enterprise account?
  - id: EnterpriseController_redirectParams
    intent: Get a redirect URL for an enterprise account
    question: How do I get a redirect URL for an enterprise account?
  - id: EnterpriseController_deleteChannel
    intent: Delete an enterprise channel
    question: How do I delete a channel from our enterprise account?
  phrasing_ops: 3
  slug: postiz-enterprise-api
- baseURL: https://api.postiz.com/public/v1
  baseurl_source: declared
  description: The Media API from Postiz — 13 operation(s) for media.
  name: Postiz Media API
  phrasing_intents:
  - id: MediaController_deleteMedia
    intent: Delete a media file
    question: How do I delete a media file by its ID?
  - id: MediaController_generateVideo
    intent: Generate a video from a template
    question: Can I generate a video from one of the available templates?
  - id: MediaController_generateImage
    intent: Generate an image from a template
    question: Can I generate an image from one of the image templates?
  - id: MediaController_generateImageFromText
    intent: Generate an image from a text prompt
    question: Can I generate an image from a text prompt instead of a template?
  - id: MediaController_uploadServer
    intent: Upload media to a server endpoint
    question: How do I upload media to the server upload endpoint?
  - id: MediaController_saveMedia
    intent: Save a media file
    question: Can I save a media file after generating it?
  - id: MediaController_saveMediaInformation
    intent: Save media metadata
    question: Can I save metadata about a media file?
  - id: MediaController_uploadSimple
    intent: Upload media with a simple form
    question: Is there a simple upload form for media files?
  phrasing_ops: 13
  slug: postiz-media-api
- baseURL: https://api.postiz.com/public/v1
  baseurl_source: declared
  description: The Monitor API from Postiz — 1 operation(s) for monitor.
  name: Postiz Monitor API
  phrasing_intents:
  - id: MonitorController_getMessagesGroup
    intent: Get a monitor queue
    question: How do I read the messages in a monitor queue?
  phrasing_ops: 1
  slug: postiz-monitor-api
- baseURL: https://api.postiz.com/public/v1
  baseurl_source: declared
  description: The OAuth App API from Postiz — 2 operation(s) for oauth app.
  name: Postiz OAuth App API
  phrasing_intents:
  - id: OAuthAppController_getApp
    intent: Get my OAuth app
    question: What are the details of the OAuth app I registered?
  - id: OAuthAppController_createApp
    intent: Create an OAuth app
    question: How do I register a new OAuth app?
  - id: OAuthAppController_updateApp
    intent: Update my OAuth app
    question: Can I change the redirect URL on my OAuth app?
  - id: OAuthAppController_deleteApp
    intent: Delete my OAuth app
    question: Can I delete an OAuth app I registered?
  - id: OAuthAppController_rotateSecret
    intent: Rotate my OAuth app secret
    question: How do I rotate the client secret on my OAuth app?
  phrasing_ops: 5
  slug: postiz-oauth-app-api
- baseURL: https://api.postiz.com/public/v1
  baseurl_source: declared
  description: The Public API API from Postiz — 22 operation(s) for public api.
  name: Postiz Public API
  phrasing_intents:
  - id: PublicIntegrationsController_uploadSimple
    intent: Upload a simple file to a slot
    question: How do I upload a simple file to a slot?
  - id: PublicIntegrationsController_uploadsFromUrl
    intent: Upload a file from a URL to a slot
    question: Can I upload a file to a slot from a URL?
  - id: PublicIntegrationsController_findSlotIntegration
    intent: Look up a slot integration by ID
    question: What is the status of a particular slot integration?
  - id: PublicIntegrationsController_getPosts
    intent: List posts
    question: What posts have been published?
  - id: PublicIntegrationsController_createPost
    intent: Create a post
    question: How do I create a new post?
  - id: PublicIntegrationsController_deletePost
    intent: Delete a post
    question: Can I delete a single post?
  - id: PublicIntegrationsController_deletePostByGroup
    intent: Delete all posts in a group
    question: Can I delete every post in a group at once?
  - id: PublicIntegrationsController_getActiveIntegrations
    intent: Check which integrations are connected
    question: Which social media integrations are connected?
  phrasing_ops: 23
  slug: postiz-public-api-api
- baseURL: https://api.postiz.com/public/v1
  baseurl_source: declared
  description: The Public API from Postiz — 6 operation(s) for public.
  name: Postiz Public API
  phrasing_intents:
  - id: PublicController_createAgent
    intent: Create a public agent
    question: How do I create a public agent for my app?
  - id: PublicController_getPreview
    intent: Preview a public post
    question: How do I preview a public post before sharing it?
  - id: PublicController_getComments
    intent: List comments on a public post
    question: How do I see the comments on a public post?
  - id: PublicController_trackEvent
    intent: Track a public event
    question: How do I track an event from my public app?
  - id: PublicController_modifySubscription
    intent: Modify a public subscription
    question: How do I change a user's subscription through the public API?
  - id: PublicController_streamFile
    intent: Stream a public file
    question: How do I stream a file from the public endpoint?
  phrasing_ops: 6
  slug: postiz-public-api
- baseURL: https://api.postiz.com/public/v1
  baseurl_source: declared
  description: The Root API from Postiz — 1 operation(s) for root.
  name: Postiz Root API
  phrasing_intents:
  - id: RootController_getRoot
    intent: Get the root document
    question: What does the root document of the API return?
  phrasing_ops: 1
  slug: postiz-root-api
- baseURL: https://api.postiz.com/public/v1
  baseurl_source: declared
  description: The Sets API from Postiz — 2 operation(s) for sets.
  name: Postiz Sets API
  phrasing_intents:
  - id: SetsController_getSets
    intent: List sets
    question: What sets exist in my Postiz account?
  - id: SetsController_createASet
    intent: Create a set
    question: How do I add a new set to my account?
  - id: SetsController_updateSet
    intent: Replace the sets
    question: How do I overwrite all sets at once?
  - id: SetsController_deleteSet
    intent: Delete a set
    question: How do I remove a single set?
  phrasing_ops: 4
  slug: postiz-sets-api
- baseURL: https://api.postiz.com/public/v1
  baseurl_source: declared
  description: The Settings API from Postiz — 4 operation(s) for settings.
  name: Postiz Settings API
  phrasing_intents:
  - id: SettingsController_getTeam
    intent: Get the team settings
    question: What team settings are configured for my account?
  - id: SettingsController_inviteTeamMember
    intent: Invite a team member
    question: How do I invite someone to my team?
  - id: SettingsController_addTeamMember
    intent: Add a team member to the team
    question: Can I add a team member through the add endpoint?
  - id: SettingsController_deleteTeamMember
    intent: Remove a team member
    question: How do I remove someone from my team?
  - id: SettingsController_getShortlinkPreference
    intent: Get shortlink settings
    question: What shortlink preference is set for my account?
  - id: SettingsController_updateShortlinkPreference
    intent: Update shortlink settings
    question: How do I change my shortlink preference?
  phrasing_ops: 6
  slug: postiz-settings-api
- baseURL: https://api.postiz.com/public/v1
  baseurl_source: declared
  description: The Signatures API from Postiz — 3 operation(s) for signatures.
  name: Postiz Signatures API
  phrasing_intents:
  - id: SignatureController_getSignatures
    intent: List all signatures
    question: What signatures have I saved?
  - id: SignatureController_createSignature
    intent: Create a signature
    question: How do I save a new signature?
  - id: SignatureController_getDefaultSignature
    intent: Get the default signature
    question: What signature is my default?
  - id: SignatureController_deleteSignature
    intent: Delete a signature
    question: How do I remove a signature?
  - id: SignatureController_updateSignature
    intent: Update a signature
    question: How do I change an existing signature?
  phrasing_ops: 5
  slug: postiz-signatures-api
- baseURL: https://api.postiz.com/public/v1
  baseurl_source: declared
  description: The Stripe API from Postiz — 1 operation(s) for stripe.
  name: Postiz Stripe API
  phrasing_intents:
  - id: StripeController_stripe
    intent: Connect a Stripe account
    question: How do I connect my account to Stripe?
  phrasing_ops: 1
  slug: postiz-stripe-api
- baseURL: https://api.postiz.com/public/v1
  baseurl_source: declared
  description: The Third Party API from Postiz — 7 operation(s) for third party.
  name: Postiz Third Party API
  phrasing_intents:
  - id: ThirdPartyController_getThirdPartyList
    intent: List third-party integrations
    question: Which third-party integrations are available?
  - id: ThirdPartyController_getSavedThirdParty
    intent: Get my saved third-party connection
    question: What third-party connection do I have saved?
  - id: ThirdPartyController_deleteById
    intent: Delete a third-party integration
    question: How do I remove a third-party integration?
  - id: ThirdPartyController_generate
    intent: Submit a third-party integration
    question: How do I submit a third-party integration for processing?
  - id: ThirdPartyController_callFunction
    intent: Call a function on a third-party integration
    question: Can I invoke a function on a third-party integration?
  - id: ThirdPartyController_importMedia
    intent: Import media into a third-party integration
    question: How do I import media into a third-party integration?
  - id: ThirdPartyController_addApiKey
    intent: Add an API key to a third-party integration
    question: How do I add an API key to a third-party integration?
  phrasing_ops: 7
  slug: postiz-third-party-api
- baseURL: https://api.postiz.com/public/v1
  baseurl_source: declared
  description: The User API from Postiz — 15 operation(s) for user.
  name: Postiz User API
  phrasing_intents:
  - id: UsersController_getChatbaseToken
    intent: Get a chatbase token for the user
    question: How do I get the chatbase token for the current user?
  - id: UsersController_getAgentMediaSsoUrl
    intent: Get an agent media SSO URL
    question: How do I get a single sign-on URL for my agent media?
  - id: UsersController_getSelf
    intent: Get the current user
    question: Who am I signed in as?
  - id: UsersController_getPersonalInformation
    intent: Get the user's personal information
    question: What personal details are on my account?
  - id: UsersController_changePersonal
    intent: Update the user's personal information
    question: How do I change my name or email on my account?
  - id: UsersController_getImpersonate
    intent: Get an impersonation token for a user
    question: How do I get a token to impersonate another user?
  - id: UsersController_setImpersonate
    intent: Start impersonating a user
    question: How do I impersonate another user?
  - id: UsersController_switchUser
    intent: Switch to another user
    question: How do I switch my session to another user?
  phrasing_ops: 18
  slug: postiz-user-api
- baseURL: https://api.postiz.com/public/v1
  baseurl_source: declared
  description: Generate videos with AI
  name: Postiz Video Generation API
  phrasing_intents:
  - id: generateVideo
    intent: Generate an AI video for a post
    question: How do I generate an AI video for a social media post?
  - id: videoFunction
    intent: Run a video function like loading voices
    question: How do I load the available voices for video generation?
  phrasing_ops: 2
  slug: postiz-video-generation-api
- baseURL: https://api.postiz.com/public/v1
  baseurl_source: declared
  description: The Webhooks API from Postiz — 3 operation(s) for webhooks.
  name: Postiz Webhooks API
  phrasing_intents:
  - id: WebhookController_getStatistics
    intent: Get webhook statistics
    question: What are the current webhook statistics?
  - id: WebhookController_createAWebhook
    intent: Create a webhook
    question: How do I set up a webhook to receive events?
  - id: WebhookController_updateWebhook
    intent: Update the webhook URL
    question: How do I change the URL my webhook posts to?
  - id: WebhookController_deleteWebhook
    intent: Delete a webhook
    question: How do I remove a webhook I no longer need?
  - id: WebhookController_sendWebhook
    intent: Send a test webhook
    question: Can I trigger a test webhook to check my endpoint?
  phrasing_ops: 5
  slug: postiz-webhooks-api
- baseURL: https://api.postiz.com/public/v1
  baseurl_source: declared
  description: The OAuth API from Postiz — 2 operation(s) for oauth.
  name: Postiz O Auth API
  phrasing_intents:
  - id: OAuthController_authorize
    intent: Start an OAuth authorization
    question: How do I begin the OAuth flow to connect a user's account?
  - id: OAuthAuthorizedController_approveOrDeny
    intent: Approve or deny an OAuth request
    question: How do I accept or decline a pending OAuth authorization request?
  - id: OAuthController_token
    intent: Exchange an OAuth code for a token
    question: How do I turn an OAuth authorization code into an access token?
  phrasing_ops: 3
  slug: postiz-oauth-api
artifact_total: 54
asyncapis:
- description: ''
  name: Postiz Webhooks
  slug: postiz-webhooks
collections:
- collection_type: open
  name: Postiz Public Analytics API
  slug: open-postiz-analytics-api
- collection_type: open
  name: Postiz Public Analytics Integrations API
  slug: open-postiz-integrations-api
- collection_type: open
  name: Postiz Public Analytics Notifications API
  slug: open-postiz-notifications-api
- collection_type: open
  name: Postiz Public Analytics Posts API
  slug: open-postiz-posts-api
- collection_type: open
  name: Postiz Public Analytics Uploads API
  slug: open-postiz-uploads-api
- collection_type: open
  name: Postiz Public API
  slug: open-postiz
common:
- group: commercial
  title: AGPL-3.0
  type: License
  url: https://github.com/gitroomhq/postiz-app/blob/main/LICENSE
- group: other
  href: https://artifacts.apis.io/postiz/capabilities/postiz-capability-edges.yml
  title: Postiz Business Capability Map
  type: CapabilityMap
  url: capabilities/postiz-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/postiz/agentic-access/postiz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/postiz-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/postiz/security/postiz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postiz-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/postiz/authentication/postiz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/postiz-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gitroomhq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/postiz
- group: company
  title: ''
  type: Website
  url: https://postiz.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.postiz.com
- group: company
  title: ''
  type: Blog
  url: https://postiz.com/blog
- group: commercial
  href: https://artifacts.apis.io/postiz/plans/postiz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postiz-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/postiz/rate-limits/postiz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/postiz-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/postiz/finops/postiz-finops.yml
  title: ''
  type: FinOps
  url: finops/postiz-finops.yml
- group: build
  href: https://artifacts.apis.io/postiz/packages/postiz-packages.yml
  title: ''
  type: Packages
  url: packages/postiz-packages.yml
- group: build
  href: https://artifacts.apis.io/postiz/packages/postiz-packages.yml
  title: ''
  type: SDKs
  url: packages/postiz-packages.yml
- group: build
  href: https://artifacts.apis.io/postiz/cli/postiz-cli.yml
  title: ''
  type: CLI
  url: cli/postiz-cli.yml
- group: agent
  href: https://artifacts.apis.io/postiz/mcp/postiz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/postiz-mcp.yml
- group: build
  href: https://artifacts.apis.io/postiz/mcp/postiz-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/postiz-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/postiz/a2a/postiz-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/postiz-a2a.yml
- group: agent
  href: https://artifacts.apis.io/postiz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/postiz/llms/postiz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postiz-llms.txt
- group: agent
  href: https://artifacts.apis.io/postiz/well-known/postiz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postiz-well-known.yml
- group: auth
  href: https://artifacts.apis.io/postiz/scopes/postiz-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/postiz-scopes.yml
- group: design
  href: https://artifacts.apis.io/postiz/conventions/postiz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/postiz-conventions.yml
- group: design
  href: https://artifacts.apis.io/postiz/errors/postiz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/postiz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/postiz/data-model/postiz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/postiz-data-model.yml
- group: design
  href: https://artifacts.apis.io/postiz/conformance/postiz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/postiz-conformance.yml
- group: design
  href: https://artifacts.apis.io/postiz/lifecycle/postiz-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/postiz-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.postiz.com
- group: operate
  href: https://artifacts.apis.io/postiz/changelog/postiz-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/postiz-changelog.yml
- group: start
  href: https://artifacts.apis.io/postiz/sandbox/postiz-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/postiz-sandbox.yml
- group: design
  href: https://artifacts.apis.io/postiz/asyncapi/postiz-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/postiz-webhooks.yml
- group: other
  href: https://artifacts.apis.io/postiz/overlays/postiz-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/postiz-public-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/postiz/security/postiz-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/postiz-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/gitroomhq/postiz-app/blob/main/SECURITY.md
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.postiz.com/public-api/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.postiz.com/public-api/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.postiz.com/quickstart
- group: operate
  title: ''
  type: Support
  url: https://docs.postiz.com/support
- group: operate
  title: ''
  type: Community
  url: https://discord.postiz.com
- group: operate
  title: ''
  type: Roadmap
  url: https://roadmap.postiz.com
- group: commercial
  title: ''
  type: Pricing
  url: https://postiz.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://platform.postiz.com/auth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postiz.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postiz.com/privacy
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/gitroomhq/postiz-app
- group: commercial
  href: https://artifacts.apis.io/postiz/terms/postiz-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/postiz-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/postiz/privacy/postiz-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/postiz-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/postiz/eligibility/postiz-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/postiz-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/postiz/ai-preferences/postiz-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/postiz-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/postiz/data-license/postiz-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/postiz-data-license.yml
created: '2026-06-25'
description: Postiz is an open-source social media scheduling and management platform for posting across 30+ social, video, community, and blogging channels from a single calendar. It ships as a free AGPL-licensed self-hosted app and as a paid managed Cloud. The Postiz Public API uses simple API-key auth to list connected channels, upload media, and create, schedule, list, and delete posts.
finops:
- has_sources: true
  method: derived
  name: Postiz Finops
  primary_unit: subscription
  service_category: ''
  slug: postiz-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/postiz.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.postiz.com over HTTP requiring OAuth; 11 tools listed.
  name: Postiz MCP Server
  slug: postiz
modified: '2026-08-13'
name: Postiz
nav: Providers
network: true
overview: 'Postiz publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Analytics API, Integrations API, Notifications API, and 27 more. Tagged areas include Social Media, Scheduling, Open Source, Content, and Marketing.


  The Postiz catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Postiz''s developer surface includes authentication, documentation, engineering blog, CLI, changelog, sandbox, API reference, and 44 more developer resources.'
plans:
- name: Postiz Plans Pricing
  plan_count: 4
  slug: postiz-plans-pricing
- name: Postiz Price Estimates
  plan_count: 0
  slug: postiz-price-estimates
random_paper: 1
rate_limits:
- limit_count: 5
  name: Postiz Rate Limits
  slug: postiz-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Postiz API Rules
  rule_count: 51
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 3
  slug: postiz-rules
scopes:
- name: Postiz Scopes
  scope_count: 2
  slug: postiz-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: exemplar
  composite: 67.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.63
  coverage:
    artifact_dirs: 44
    catalog_earned: 71.5
    catalog_earned_first_party: 24.0
    catalog_gap: 43.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 47.6
    developer_ergonomics: 86.0
    discoverability: 80.0
    operational_transparency: 83.3
  previous_composite: 67.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 22.2
      derived: 0
      marker_coverage: 0.0
      total: 28
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/postiz/postiz-2026-08-17T080412.png
security:
- kind: authentication
  name: Postiz Authentication
  slug: postiz-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Postiz Domain Security
  slug: postiz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Postiz Vulnerability Disclosure
  slug: postiz-vulnerability-disclosure
  summary_line: contact published
skill_count: 6
skills:
- name: postiz
  slug: postiz-agent-SKILL
  url: https://artifacts.apis.io/postiz/skills/postiz-agent-SKILL.md
- name: postiz-audit-channels
  slug: postiz-audit-channels
  url: https://artifacts.apis.io/postiz/skills/postiz-audit-channels.md
- name: postiz-generate-video-post
  slug: postiz-generate-video-post
  url: https://artifacts.apis.io/postiz/skills/postiz-generate-video-post.md
- name: postiz
  slug: postiz-provider-skill
  url: https://artifacts.apis.io/postiz/skills/postiz-provider-skill.md
- name: postiz-reconcile-published-posts
  slug: postiz-reconcile-published-posts
  url: https://artifacts.apis.io/postiz/skills/postiz-reconcile-published-posts.md
- name: postiz-schedule-post-with-media
  slug: postiz-schedule-post-with-media
  url: https://artifacts.apis.io/postiz/skills/postiz-schedule-post-with-media.md
slug: postiz
tags:
- Social Media
- Scheduling
- Open Source
- Content
- Marketing
- Agents
- MCP
- Automation
- Publishing
- Analytics
- A2A
website: https://postiz.com
---
