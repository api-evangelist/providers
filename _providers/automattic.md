---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1210
  human_in_the_loop: 16
  name: Automattic Agentic Access
  operation_count: 2351
  slug: automattic-agentic-access
  summary_line: 2351 operations · 1210 acting · 16 human-in-the-loop
api_count: 2
apis:
- description: Automattic's hosted Model Context Protocol server for WordPress.com. Streamable HTTP transport secured with OAuth 2.1 (PKCE S256, dynamic client registration, token rotation, no client secret). Twelve
  name: WordPress.com MCP Server
  slug: wordpresscom-mcp-server
- description: The GraphQL API for WordPress VIP, Automattic's enterprise WordPress and Node.js platform. Documented operation categories cover apps, domains, organizations, users, integrations, security and observa
  name: WordPress VIP Platform API
  slug: wordpress-vip-platform-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The a8c-lore API from Automattic — 2 operation(s) for a8c-lore.
  name: Automattic A8c Lore API
  phrasing_intents:
  - id: postWpcomV2A8CLoreSlackEvents
    intent: Send Slack events to A8c Lore
    question: How does A8c Lore receive Slack events?
  - id: postWpcomV2A8CLoreSlackInteractivity
    intent: Send Slack interactivity to A8c Lore
    question: How does A8c Lore handle Slack interactivity?
  phrasing_ops: 2
  slug: automattic-a8c-lore-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The a8cmentorship API from Automattic — 1 operation(s) for a8cmentorship.
  name: Automattic A8cmentorship API
  phrasing_intents:
  - id: postWpcomV2A8CmentorshipSlackInteractivity
    intent: Handle a Slack interactivity event
    question: How does the mentorship program respond to Slack button clicks?
  phrasing_ops: 1
  slug: automattic-a8cmentorship-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The abilities API from Automattic — 1 operation(s) for abilities.
  name: Automattic Abilities API
  phrasing_intents:
  - id: getWpV2AbilitiesbyNameRun
    intent: Run an ability and get its result
    question: Can I execute a built-in ability and read its output?
  - id: postWpV2AbilitiesbyNameRun
    intent: Execute an ability and create its result
    question: How do I trigger an ability and create its output?
  - id: putWpV2AbilitiesbyNameRun
    intent: Replace an ability's result
    question: Can I overwrite an ability's output with a new value?
  - id: patchWpV2AbilitiesbyNameRun
    intent: Update an ability's result
    question: Can I partially update an ability's output?
  - id: deleteWpV2AbilitiesbyNameRun
    intent: Clear an ability's result
    question: Can I clear the output of an ability?
  phrasing_ops: 5
  slug: automattic-abilities-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The activity API from Automattic — 8 operation(s) for activity.
  name: Automattic Activity API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteActivity
    intent: Record an action on a site
    question: Can I log a custom action on my site through the API?
  - id: getWpcomV2SitesbyWpcomSiteActivity
    intent: List a site's activity stream
    question: What has happened on my site recently?
  - id: getWpcomV2SitesbyWpcomSiteActivityActors
    intent: List actors in a site's activity
    question: Who has been active on my site?
  - id: getWpcomV2SitesbyWpcomSiteActivityCount
    intent: Count a site's activity
    question: How many actions have happened on my site?
  - id: getWpcomV2SitesbyWpcomSiteActivityCountGroup
    intent: Count a site's activity by group
    question: How is my site's activity grouped by action type?
  - id: getWpcomV2SitesbyWpcomSiteActivityRewindable
    intent: List rewindable changes on a site
    question: Which changes on my site can be undone?
  - id: getWpcomV2SitesbyWpcomSiteActivityRewindableCountGroup
    intent: Count rewindable changes by group
    question: How are the rewindable changes on my site grouped?
  - id: getWpcomV2SitesbyWpcomSiteActivitybyRewindId
    intent: Get a rewindable change
    question: Can I read one undoable change on my site?
  phrasing_ops: 9
  slug: automattic-activity-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The activity-log-events API from Automattic — 4 operation(s) for activity-log-events.
  name: Automattic Activity Log Events API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteActivityLogEvents
    intent: List a site's activity log events
    question: What has happened on my WordPress.com site recently?
  - id: postWpV2SitesbyWpcomSiteActivityLogEvents
    intent: Record an activity log event on a site
    question: How do I log an action on a WordPress.com site through the API?
  - id: getWpV2SitesbyWpcomSiteActivityLogEventsbyId
    intent: Get one activity log event
    question: How do I read a single activity log event?
  - id: postWpV2SitesbyWpcomSiteActivityLogEventsbyId
    intent: Create an autosave of an activity log event
    question: How do I save a draft of an activity log event?
  - id: putWpV2SitesbyWpcomSiteActivityLogEventsbyId
    intent: Replace an activity log event
    question: How do I overwrite an existing activity log event?
  - id: patchWpV2SitesbyWpcomSiteActivityLogEventsbyId
    intent: Update an activity log event
    question: How do I change the status of an existing activity log event?
  - id: deleteWpV2SitesbyWpcomSiteActivityLogEventsbyId
    intent: Delete an activity log event
    question: How do I remove an activity log event from a site?
  - id: getWpV2SitesbyWpcomSiteActivityLogEventsbyIdAutosaves
    intent: List autosaves of an activity log event
    question: What autosaves exist for an activity log event?
  phrasing_ops: 10
  slug: automattic-activity-log-events-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The activitypub API from Automattic — 1 operation(s) for activitypub.
  name: Automattic Activitypub API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteActivitypubStatus
    intent: Get a site's ActivityPub status
    question: Is ActivityPub enabled on my site?
  - id: postWpcomV2SitesbyWpcomSiteActivitypubStatus
    intent: Enable or disable ActivityPub on a site
    question: Can I enable ActivityPub on a site with a POST request?
  - id: putWpcomV2SitesbyWpcomSiteActivitypubStatus
    intent: Turn ActivityPub on or off for a site
    question: How do I enable ActivityPub on a site?
  - id: patchWpcomV2SitesbyWpcomSiteActivitypubStatus
    intent: Toggle ActivityPub on a site
    question: Can I toggle ActivityPub on a site with a PATCH request?
  phrasing_ops: 4
  slug: automattic-activitypub-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The adflow API from Automattic — 1 operation(s) for adflow.
  name: Automattic Adflow API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteAdflowConf
    intent: Get ad flow configuration for a site
    question: What ad flow settings does a site have?
  phrasing_ops: 1
  slug: automattic-adflow-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The admin-bar API from Automattic — 1 operation(s) for admin-bar.
  name: Automattic Admin Bar API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteAdminBar
    intent: Get a site's admin bar
    question: What does the admin bar look like for my site?
  phrasing_ops: 1
  slug: automattic-admin-bar-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The admin-color API from Automattic — 1 operation(s) for admin-color.
  name: Automattic Admin Color API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteAdminColor
    intent: Get a site's admin color scheme
    question: Which admin color scheme is a site using?
  phrasing_ops: 1
  slug: automattic-admin-color-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The admin-menu API from Automattic — 1 operation(s) for admin-menu.
  name: Automattic Admin Menu API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteAdminMenu
    intent: Get the admin menu for a site
    question: What does the WordPress admin menu look like for my site?
  phrasing_ops: 1
  slug: automattic-admin-menu-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  conformant_ops: 0
  description: The agency API from Automattic — 88 operation(s) for agency.
  name: Automattic Agency API
  phrasing_intents:
  - id: getWpcomV2Agency
    intent: Get my agency profile
    question: How do I see the agency profile I registered?
  - id: postWpcomV2Agency
    intent: Register an agency
    question: How do I register my agency with WordPress.com?
  - id: getWpcomV2AgencyBlogbyBlogId
    intent: Get an agency site's details
    question: How do I look up the details of a site my agency manages?
  - id: getWpcomV2AgencyEmbedsTipalti
    intent: Get Tipalti embed for an agency
    question: Where do I get the Tipalti payment link for my agency?
  - id: getWpcomV2AgencyExistsName
    intent: Check if an agency name is taken
    question: Is a particular agency name already registered?
  - id: getWpcomV2AgencyExistsUrl
    intent: Check if an agency URL is taken
    question: Is a given website URL already registered to an agency?
  - id: postWpcomV2AgencyHelpPressableSupport
    intent: Contact Pressable support for an agency
    question: How do I contact Pressable support on behalf of my agency?
  - id: postWpcomV2AgencyHelpZendeskCreateTicket
    intent: Open a Zendesk ticket for an agency
    question: How do I open a Zendesk support ticket for my agency?
  phrasing_ops: 120
  slug: automattic-agency-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  conformant_ops: 0
  description: The agency-client API from Automattic — 8 operation(s) for agency-client.
  name: Automattic Agency Client API
  phrasing_intents:
  - id: getWpcomV2AgencyClientAgencybyAgencyIdReferralsbyReferralId
    intent: Get an agency referral
    question: How do I look up a referral a client sent to my agency?
  - id: postWpcomV2AgencyClientAgencybyAgencyIdReferralsbyReferralId
    intent: Send a referral to an agency
    question: How do I send a referral to an agency through the API?
  - id: deleteWpcomV2AgencyClientLicense
    intent: Cancel the agency client license
    question: How do I cancel the license for the agency client?
  - id: getWpcomV2AgencyClientPublicPricing
    intent: List agency client pricing
    question: What pricing plans are available to agency clients?
  - id: getWpcomV2AgencyClientPublicProducts
    intent: List agency client products
    question: Which products can I sell to agency clients?
  - id: getWpcomV2AgencyClientReferrals
    intent: List agency referrals
    question: Which referrals has my agency received?
  - id: getWpcomV2AgencyClientStripeInvoices
    intent: List agency client Stripe invoices
    question: What Stripe invoices has my agency client received?
  - id: postWpcomV2AgencyClientStripePaymentMethod
    intent: Attach a Stripe payment method
    question: How do I attach a credit card to my agency client account?
  phrasing_ops: 10
  slug: automattic-agency-client-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The agents-manager API from Automattic — 1 operation(s) for agents-manager.
  name: Automattic Agents Manager API
  phrasing_intents:
  - id: getWpcomV2AgentsManagerState
    intent: Get the Agents Manager state
    question: What state is the Agents Manager in right now?
  - id: postWpcomV2AgentsManagerState
    intent: Set the Agents Manager state
    question: Can I set the Agents Manager state with a POST request?
  - id: putWpcomV2AgentsManagerState
    intent: Replace the Agents Manager state
    question: How do I overwrite the entire Agents Manager state at once?
  - id: patchWpcomV2AgentsManagerState
    intent: Patch the Agents Manager state
    question: Can I change just one Agents Manager preference without resending the rest?
  phrasing_ops: 4
  slug: automattic-agents-manager-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The ai-agents-settings API from Automattic — 1 operation(s) for ai-agents-settings.
  name: Automattic AI Agents Settings API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteAiAgentsSettings
    intent: Get a site's AI agent settings
    question: Is AI agent access enabled on my site?
  - id: postWpcomV2SitesbyWpcomSiteAiAgentsSettings
    intent: Enable or disable AI agents on a site
    question: How do I turn AI agents on or off for a site?
  phrasing_ops: 2
  slug: automattic-ai-agents-settings-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The ai API from Automattic — 17 operation(s) for ai.
  name: Automattic AI API
  phrasing_intents:
  - id: postWpcomV2AiAgentbyAgentId
    intent: Create an AI agent
    question: Can I create a new AI agent for my site?
  - id: getWpcomV2AiAgentbyAgentIdSites
    intent: List sites an AI agent is on
    question: Which sites has a particular AI agent been added to?
  - id: getWpcomV2AiBots
    intent: List AI bots
    question: What AI bots are available?
  - id: postWpcomV2AiBots
    intent: Create an AI bot from YAML
    question: How do I create an AI bot from a YAML configuration?
  - id: getWpcomV2AiBotsbySlug
    intent: Get an AI bot's default version
    question: What does a specific AI bot's default version contain?
  - id: getWpcomV2AiBotsbySlugVersions
    intent: List an AI bot's versions
    question: Which versions exist for a given AI bot?
  - id: postWpcomV2AiBotsbySlugVersions
    intent: Create a new version of an AI bot
    question: How do I add a new version to an existing AI bot?
  - id: getWpcomV2AiBotsbySlugVersionsbyVersion
    intent: Get a specific AI bot version
    question: What does a particular version of an AI bot contain?
  phrasing_ops: 19
  slug: automattic-ai-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The ai-image API from Automattic — 1 operation(s) for ai-image.
  name: Automattic AI Image API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteAiImage
    intent: Generate an AI image for a site
    question: How do I generate an AI image for a WordPress.com site?
  phrasing_ops: 1
  slug: automattic-ai-image-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The ai-launchpad API from Automattic — 6 operation(s) for ai-launchpad.
  name: Automattic AI Launchpad API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteAiLaunchpad
    intent: Get a site's AI launchpad
    question: What tasks does the AI wizard suggest for my site?
  - id: deleteWpcomV2SitesbyWpcomSiteAiLaunchpad
    intent: Reset a site's AI launchpad
    question: How do I clear the AI wizard's task list for a site?
  - id: getWpcomV2SitesbyWpcomSiteAiLaunchpadAvailableTasks
    intent: List AI tasks for a goal
    question: Which AI tasks are available for a site goal like sell?
  - id: postWpcomV2SitesbyWpcomSiteAiLaunchpadCompleteTask
    intent: Mark an AI task as complete
    question: How do I mark an AI task as done?
  - id: postWpcomV2SitesbyWpcomSiteAiLaunchpadSkipTask
    intent: Skip an AI task
    question: How do I skip an AI task I don't want?
  - id: putWpcomV2SitesbyWpcomSiteAiLaunchpadTailored
    intent: Report AI task tailoring
    question: How do I report how long AI task tailoring took?
  - id: putWpcomV2SitesbyWpcomSiteAiLaunchpadWizard
    intent: Start the AI wizard for a site
    question: How do I start the AI wizard to set up a new site?
  phrasing_ops: 7
  slug: automattic-ai-launchpad-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The akismet API from Automattic — 1 operation(s) for akismet.
  name: Automattic Akismet API
  phrasing_intents:
  - id: postWpV2SitesbyWpcomSiteAkismetV1Webhook
    intent: Register an Akismet webhook
    question: How do I get Akismet spam notifications sent to my own webhook?
  phrasing_ops: 1
  slug: automattic-akismet-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The alerts API from Automattic — 3 operation(s) for alerts.
  name: Automattic Alerts API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteAlerts
    intent: List security alerts for a site
    question: What security alerts are raised on my site?
  - id: postWpcomV2SitesbyWpcomSiteAlerts
    intent: Create a site security alert
    question: How do I add a new security alert to a site?
  - id: putWpcomV2SitesbyWpcomSiteAlerts
    intent: Replace a site's security alerts
    question: How do I overwrite all security alerts on a site in one request?
  - id: patchWpcomV2SitesbyWpcomSiteAlerts
    intent: Update a site's security alerts
    question: How do I change the type of a site's existing security alerts?
  - id: getWpcomV2SitesbyWpcomSiteAlertsFix
    intent: Get fix suggestions for threats
    question: What fixes are suggested for a list of threats?
  - id: postWpcomV2SitesbyWpcomSiteAlertsFix
    intent: Mark security threats as fixed on a site
    question: How do I mark a list of security threats on my site as fixed?
  - id: putWpcomV2SitesbyWpcomSiteAlertsFix
    intent: Apply fixes to threats
    question: How do I apply a batch of fixes to threats on a site?
  - id: patchWpcomV2SitesbyWpcomSiteAlertsFix
    intent: Patch fixes for threats on a site
    question: Can I submit a partial update to the fixes recorded for several threats on my WordPress.com site?
  phrasing_ops: 12
  slug: automattic-alerts-api
- baseURL: https://public-api.wordpress.com/rest/v1.1
  baseurl_source: declared
  description: The alternates API from Automattic — 1 operation(s) for alternates.
  name: Automattic Alternates API
  phrasing_intents:
  - id: getSupportAlternatesBySitePostsByPostId
    intent: Get alternate versions of a support article
    question: What alternate versions exist for a support article on a site?
  phrasing_ops: 1
  slug: automattic-alternates-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The analytics API from Automattic — 25 operation(s) for analytics.
  name: Automattic Analytics API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteAnalyticsOptionsCampaigns
    intent: List a site's analytics campaigns
    question: Which campaigns are tracked for my site's analytics?
  - id: getWpcomV2SitesbyWpcomSiteAnalyticsOptionsChannels
    intent: List a site's analytics traffic channels
    question: What traffic channels does my site's analytics report?
  - id: getWpcomV2SitesbyWpcomSiteAnalyticsOptionsChannelsSources
    intent: List a site's analytics channel sources
    question: Which sources feed each traffic channel on my site?
  - id: getWpcomV2SitesbyWpcomSiteAnalyticsOptionsSources
    intent: List available source options for a site
    question: Which traffic sources can I break down my site's analytics by?
  - id: getWpcomV2SitesbyWpcomSiteAnalyticsReportsBookingsByDate
    intent: Report bookings over time
    question: How many bookings did my site get each day over a period?
  - id: getWpcomV2SitesbyWpcomSiteAnalyticsReportsCoupons
    intent: Report coupon usage over time
    question: How many coupons were used on my site over a period?
  - id: getWpcomV2SitesbyWpcomSiteAnalyticsReportsCouponsByDate
    intent: Report coupon redemptions over time
    question: How many coupons did my site redeem each day or week?
  - id: getWpcomV2SitesbyWpcomSiteAnalyticsReportsCustomersByDate
    intent: Report new and returning customers over time
    question: How many new and returning customers did my site get each day?
  phrasing_ops: 25
  slug: automattic-analytics-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The analyze-url API from Automattic — 1 operation(s) for analyze-url.
  name: Automattic Analyze URL API
  phrasing_intents:
  - id: postWpcomV2AnalyzeUrlColors
    intent: Extract a site's color palette
    question: Can I get the dominant colors from a website for a theme?
  phrasing_ops: 1
  slug: automattic-analyze-url-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The app-media API from Automattic — 1 operation(s) for app-media.
  name: Automattic App Media API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteAppMedia
    intent: List app media for a site
    question: How do I list media uploaded by third-party apps on a site?
  phrasing_ops: 1
  slug: automattic-app-media-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The articles API from Automattic — 1 operation(s) for articles.
  name: Automattic Articles API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteArticles
    intent: List a site's articles
    question: How do I list the articles on a WordPress.com site?
  phrasing_ops: 1
  slug: automattic-articles-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The atomic API from Automattic — 2 operation(s) for atomic.
  name: Automattic Atomic API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteAtomicTransferSshMigration
    intent: Migrate a site to Atomic via SSH
    question: How do I move a WordPress.com site to Atomic over SSH?
  - id: postWpcomV2SitesbyWpcomSiteAtomicTransferWithSoftware
    intent: Migrate a site to Atomic with plugins and theme
    question: Can I transfer a site to Atomic along with its plugins and theme?
  phrasing_ops: 2
  slug: automattic-atomic-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The atomic-migration-status API from Automattic — 3 operation(s) for atomic-migration-status.
  name: Automattic Atomic Migration Status API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteAtomicMigrationStatus
    intent: Report an atomic migration status
    question: How do I tell WordPress.com a site's atomic migration has started?
  - id: getWpcomV2SitesbyWpcomSiteAtomicMigrationStatusMigrateGuruKey
    intent: Get a site's Migrate Guru key
    question: Where do I get the Migrate Guru key for a site?
  - id: getWpcomV2SitesbyWpcomSiteAtomicMigrationStatusWpcomMigrationKey
    intent: Get a site's WordPress.com migration key
    question: Where do I get the WordPress.com migration key for a site?
  phrasing_ops: 3
  slug: automattic-atomic-migration-status-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The auth API from Automattic — 8 operation(s) for auth.
  name: Automattic Auth API
  phrasing_intents:
  - id: postWpcomV2AuthQrCodeAppApprove
    intent: Approve a QR code login on the app
    question: How does the user approve a QR login on the WordPress.com app?
  - id: postWpcomV2AuthQrCodeAppExchange
    intent: Exchange a QR code scan for a token
    question: How do I turn a QR code scan into an access token on the app?
  - id: postWpcomV2AuthQrCodeAppScan
    intent: Scan a QR code for login on the app
    question: How does the app scan a QR code to log in?
  - id: getWpcomV2AuthQrCodeAppSessionStatus
    intent: Check the QR code login session status
    question: Is the QR code login session still active?
  - id: getWpcomV2AuthQrCodeAppStatus
    intent: Get the QR code login status
    question: Is QR code login currently enabled?
  - id: postWpcomV2AuthQrCodeAppToken
    intent: Request a QR code login token
    question: How do I request a QR code login token?
  - id: postWpcomV2AuthQrCodeAuthenticate
    intent: Authenticate a QR code login
    question: How do I authenticate a QR code login with a token?
  - id: postWpcomV2AuthQrCodeValidate
    intent: Validate a QR code login token
    question: How do I validate a QR code login token?
  phrasing_ops: 8
  slug: automattic-auth-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The automated-migration API from Automattic — 6 operation(s) for automated-migration.
  name: Automattic Automated Migration API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteAutomatedMigration
    intent: Start an automated migration to WordPress.com
    question: How do I move my blog from another host to WordPress.com automatically?
  - id: postWpcomV2SitesbyWpcomSiteAutomatedMigrationApplicationPasswords
    intent: Migrate a site using application passwords
    question: Can I migrate a site by logging in with an application password?
  - id: postWpcomV2SitesbyWpcomSiteAutomatedMigrationApplicationPasswordsSetup
    intent: Set up application passwords for a migration
    question: How do I generate application passwords for a site I'm migrating?
  - id: postWpcomV2SitesbyWpcomSiteAutomatedMigrationCancelMigration
    intent: Cancel an automated migration
    question: How do I stop an automated migration that's in progress?
  - id: getWpcomV2SitesbyWpcomSiteAutomatedMigrationFindTicket
    intent: Find the ticket for an automated migration
    question: Where do I find the ticket number for an automated migration?
  - id: postWpcomV2SitesbyWpcomSiteAutomatedMigrationWpcomSurvey
    intent: Answer the WordPress.com migration survey
    question: What does WordPress.com ask me about my migration intentions?
  phrasing_ops: 6
  slug: automattic-automated-migration-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The backup API from Automattic — 1 operation(s) for backup.
  name: Automattic Backup API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteBackupRetentionUpdate
    intent: Set how many days backups are kept
    question: How long does WordPress.com keep my site's backups?
  phrasing_ops: 1
  slug: automattic-backup-api
- baseURL: https://public-api.wordpress.com/rest/v1.1
  baseurl_source: declared
  description: The batch API from Automattic — 1 operation(s) for batch.
  name: Automattic Batch API
  phrasing_intents:
  - id: getBatch
    intent: Run several GET endpoints in one request
    question: How do I fetch several WordPress.com endpoints in a single batch request?
  phrasing_ops: 1
  slug: automattic-batch-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The big-sky API from Automattic — 11 operation(s) for big-sky.
  name: Automattic Big Sky API
  phrasing_intents:
  - id: getWpcomV2BigSkyBlueprintStatusbySpecId
    intent: Check a blueprint's status
    question: Is my site blueprint built yet?
  - id: postWpcomV2BigSkyBuildFromBrief
    intent: Build a site from a markdown brief
    question: How do I build a new site from a markdown brief?
  - id: getWpcomV2BigSkyBuildFromBriefStatus
    intent: Check a site build-from-brief session
    question: Is my site built from a brief yet?
  - id: postWpcomV2BigSkyReplaceContent
    intent: Replace a site's content
    question: How do I replace a site's content with new text?
  - id: postWpcomV2BigSkySiteSpecAvatar
    intent: Set a site spec's avatar
    question: How do I set an avatar on a site spec?
  - id: getWpcomV2BigSkySiteSpecbySpecId
    intent: Get a site spec
    question: What does a particular site spec contain?
  - id: postWpcomV2BigSkySiteSpecbySpecIdBlueprint
    intent: Build a site spec from a blueprint
    question: How do I turn a blueprint into a site spec?
  - id: getWpcomV2SitesbyWpcomSiteBigSkyBuildProgress
    intent: Check a site's build progress
    question: How far along is the Big Sky build of my site?
  phrasing_ops: 11
  slug: automattic-big-sky-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The blaze API from Automattic — 5 operation(s) for blaze.
  name: Automattic Blaze API
  phrasing_intents:
  - id: postWpcomV2BlazeAssignUserToExperiment
    intent: Assign a user to an experiment
    question: How do I put a particular user into an A/B experiment?
  - id: getWpcomV2SitesbyWpcomSiteBlazePosts
    intent: List a site's Blaze posts
    question: Which posts on my site are in the Blaze analytics experiment?
  - id: getWpcomV2SitesbyWpcomSiteBlazePostsbyPostId
    intent: Get a Blaze post
    question: What are the details of one Blaze post on my site?
  - id: getWpcomV2SitesbyWpcomSiteBlazePostsbyPostIdViewStats
    intent: Get a post's Blaze view stats
    question: How many views did a Blaze post get each day?
  - id: getWpcomV2SitesbyWpcomSiteBlazeStatus
    intent: Check a site's Blaze status
    question: Is Blaze enabled on my site?
  phrasing_ops: 5
  slug: automattic-blaze-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The block-directory API from Automattic — 1 operation(s) for block-directory.
  name: Automattic Block Directory API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteBlockDirectorySearch
    intent: Search the block directory for a site
    question: How do I find blocks in the block directory for my site?
  phrasing_ops: 1
  slug: automattic-block-directory-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The block-editor API from Automattic — 6 operation(s) for block-editor.
  name: Automattic Block Editor API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteBlockEditor
    intent: Get the block editor settings for a site
    question: What block editor settings are configured for my site?
  - id: getWpcomV2SitesbyWpcomSiteBlockEditorHasSeenSellerCelebrationModal
    intent: Check whether the seller celebration modal was seen
    question: Has the seller celebration modal been seen on my site?
  - id: postWpcomV2SitesbyWpcomSiteBlockEditorHasSeenSellerCelebrationModal
    intent: Record that the seller celebration modal was seen
    question: Can I record that a visitor saw the seller celebration modal?
  - id: putWpcomV2SitesbyWpcomSiteBlockEditorHasSeenSellerCelebrationModal
    intent: Mark the seller celebration modal as seen
    question: How do I mark the seller celebration modal as seen on my site?
  - id: patchWpcomV2SitesbyWpcomSiteBlockEditorHasSeenSellerCelebrationModal
    intent: Update the seller celebration modal seen state
    question: Can I patch the seller celebration modal seen state for a site?
  - id: getWpcomV2SitesbyWpcomSiteBlockEditorHasSeenVideoCelebrationModal
    intent: Check whether the video celebration modal was seen
    question: Has the video celebration modal been seen on my site?
  - id: postWpcomV2SitesbyWpcomSiteBlockEditorHasSeenVideoCelebrationModal
    intent: Record that the video celebration modal was seen
    question: Can I record that a visitor saw the video celebration modal?
  - id: putWpcomV2SitesbyWpcomSiteBlockEditorHasSeenVideoCelebrationModal
    intent: Mark the video celebration modal as seen
    question: How do I mark the video celebration modal as seen on my site?
  phrasing_ops: 17
  slug: automattic-block-editor-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The block-layouts API from Automattic — 1 operation(s) for block-layouts.
  name: Automattic Block Layouts API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteBlockLayouts
    intent: List block layouts for a site
    question: Which block layouts are available for my site?
  phrasing_ops: 1
  slug: automattic-block-layouts-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The block-patterns API from Automattic — 2 operation(s) for block-patterns.
  name: Automattic Block Patterns API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteBlockPatternsCategories
    intent: List block pattern categories
    question: Which categories are block patterns grouped into on my site?
  - id: getWpV2SitesbyWpcomSiteBlockPatternsPatterns
    intent: List block patterns
    question: What block patterns are available on my site?
  phrasing_ops: 2
  slug: automattic-block-patterns-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The block-previews API from Automattic — 2 operation(s) for block-previews.
  name: Automattic Block Previews API
  phrasing_intents:
  - id: getWpcomV2BlockPreviewsPattern
    intent: Preview a single block pattern
    question: How do I preview one block pattern on a site?
  - id: getWpcomV2BlockPreviewsSite
    intent: Preview a site's block patterns
    question: Can I preview several block patterns on a site at once?
  phrasing_ops: 2
  slug: automattic-block-previews-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The block-recipes API from Automattic — 2 operation(s) for block-recipes.
  name: Automattic Block Recipes API
  phrasing_intents:
  - id: getWpcomV2BlockRecipes
    intent: List block recipes
    question: Which block recipes are available for my site?
  - id: postWpcomV2BlockRecipes
    intent: Create a block recipe
    question: How do I create a new block recipe?
  - id: postWpcomV2BlockRecipesbyRecipeId
    intent: Duplicate a block recipe
    question: Can I duplicate a block recipe to another site?
  - id: putWpcomV2BlockRecipesbyRecipeId
    intent: Replace a block recipe
    question: How do I overwrite a block recipe completely?
  - id: patchWpcomV2BlockRecipesbyRecipeId
    intent: Update a block recipe
    question: Can I change just one block in a recipe?
  - id: getWpcomV2BlockRecipesbyRecipeId
    intent: Get a block recipe
    question: What blocks make up a particular recipe?
  - id: deleteWpcomV2BlockRecipesbyRecipeId
    intent: Delete a block recipe
    question: How do I remove a block recipe?
  phrasing_ops: 7
  slug: automattic-block-recipes-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The block-renderer API from Automattic — 4 operation(s) for block-renderer.
  name: Automattic Block Renderer API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteBlockRendererbyName
    intent: Render a block on a site
    question: How do I render a single block on a WordPress.com site?
  - id: postWpV2SitesbyWpcomSiteBlockRendererbyName
    intent: Render a block on a site with attributes
    question: Can I render a block with custom attributes on a site?
  - id: postWpcomV2SitesbyWpcomSiteBlockRendererContentRender
    intent: Render block content for a stylesheet
    question: How do I render block content for a site's stylesheet?
  - id: getWpcomV2SitesbyWpcomSiteBlockRendererPatternsRender
    intent: Render site patterns
    question: How do I render a site's patterns with a stylesheet?
  - id: getWpcomV2SitesbyWpcomSiteBlockRendererSettings
    intent: Get block rendering settings
    question: What block rendering settings does a site use?
  phrasing_ops: 5
  slug: automattic-block-renderer-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The block-types API from Automattic — 3 operation(s) for block-types.
  name: Automattic Block Types API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteBlockTypes
    intent: List block types on a site
    question: Which block types are registered on my WordPress.com site?
  - id: getWpV2SitesbyWpcomSiteBlockTypesbyNamespace
    intent: Get a block type by namespace
    question: What does a single block type registered on my site look like?
  - id: getWpV2SitesbyWpcomSiteBlockTypesbyNamespacebyName
    intent: Get a block type by namespace and name
    question: Can I fetch a specific block type by its namespace and name?
  phrasing_ops: 3
  slug: automattic-block-types-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The blocks API from Automattic — 6 operation(s) for blocks.
  name: Automattic Blocks API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteBlocks
    intent: List reusable site blocks
    question: What reusable blocks are available on my site?
  - id: postWpV2SitesbyWpcomSiteBlocks
    intent: Create a reusable block
    question: How do I save a reusable block on my site?
  - id: getWpV2SitesbyWpcomSiteBlocksbyId
    intent: Get a reusable block
    question: How do I view one reusable block?
  - id: postWpV2SitesbyWpcomSiteBlocksbyId
    intent: Duplicate a reusable block
    question: How do I duplicate a reusable block?
  - id: putWpV2SitesbyWpcomSiteBlocksbyId
    intent: Replace a reusable block
    question: How do I overwrite a reusable block's content?
  - id: patchWpV2SitesbyWpcomSiteBlocksbyId
    intent: Update a reusable block
    question: How do I change the title of a reusable block?
  - id: deleteWpV2SitesbyWpcomSiteBlocksbyId
    intent: Delete a reusable block
    question: How do I permanently delete a reusable block?
  - id: getWpV2SitesbyWpcomSiteBlocksbyIdAutosaves
    intent: List autosaves of a reusable block
    question: What autosaves exist for a reusable block?
  phrasing_ops: 13
  slug: automattic-blocks-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The blog-stats API from Automattic — 1 operation(s) for blog-stats.
  name: Automattic Blog Stats API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteBlogStats
    intent: Get a blog's stats
    question: How many views has a particular post on my blog had?
  phrasing_ops: 1
  slug: automattic-blog-stats-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The blogging-prompts API from Automattic — 2 operation(s) for blogging-prompts.
  name: Automattic Blogging Prompts API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteBloggingPrompts
    intent: List blog writing prompts
    question: What blog writing prompts has my site been given?
  - id: getWpcomV2SitesbyWpcomSiteBloggingPromptsSettings
    intent: Get a site's blog prompts settings
    question: Is my site opted into the daily writing prompts card?
  - id: postWpcomV2SitesbyWpcomSiteBloggingPromptsSettings
    intent: Set a site's blog prompts settings
    question: How do I turn on the daily writing prompts card for my site?
  phrasing_ops: 3
  slug: automattic-blogging-prompts-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The blueprint-archive API from Automattic — 1 operation(s) for blueprint-archive.
  name: Automattic Blueprint Archive API
  phrasing_intents:
  - id: getWpcomV2BlueprintArchivebySlug
    intent: Get a blueprint archive
    question: How do I look up a blueprint archive by its slug?
  phrasing_ops: 1
  slug: automattic-blueprint-archive-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The blueprint-archive-import API from Automattic — 1 operation(s) for blueprint-archive-import.
  name: Automattic Blueprint Archive Import API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteBlueprintArchiveImport
    intent: Import a site blueprint into a site
    question: How do I import a blueprint archive into a site?
  phrasing_ops: 1
  slug: automattic-blueprint-archive-import-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The breakingbot API from Automattic — 2 operation(s) for breakingbot.
  name: Automattic Breakingbot API
  phrasing_intents:
  - id: postWpcomV2BreakingbotReportNew
    intent: Report a breaking change to Breakingbot
    question: How does a developer report a breaking change to the WordPress.com Breakingbot?
  - id: getWpcomV2BreakingbotResolveuser
    intent: Resolve a Slack member ID to a WordPress.com user
    question: How do I find the WordPress.com user behind a Slack member ID?
  phrasing_ops: 2
  slug: automattic-breakingbot-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The business-hours API from Automattic — 1 operation(s) for business-hours.
  name: Automattic Business Hours API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteBusinessHoursLocalizedWeek
    intent: Get a site's business hours as a localized week
    question: What hours is my site open each day of the week?
  phrasing_ops: 1
  slug: automattic-business-hours-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The calypso-slack-channel-status API from Automattic — 1 operation(s) for calypso-slack-channel-status.
  name: Automattic Calypso Slack Channel Status API
  phrasing_intents:
  - id: getWpcomV2CalypsoSlackChannelStatus
    intent: Check Slack channel status for Calypso
    question: Is the Calypso Slack channel currently connected?
  phrasing_ops: 1
  slug: automattic-calypso-slack-channel-status-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The categories API from Automattic — 2 operation(s) for categories.
  name: Automattic Categories API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteCategories
    intent: List a site's categories
    question: What categories are set up on my WordPress.com site?
  - id: postWpV2SitesbyWpcomSiteCategories
    intent: Create a category on a site
    question: How do I add a new category to my WordPress.com site?
  - id: getWpV2SitesbyWpcomSiteCategoriesbyId
    intent: Get a post category
    question: How do I look up one category on a WordPress.com site?
  - id: postWpV2SitesbyWpcomSiteCategoriesbyId
    intent: Replace a category on a site (POST)
    question: Is there a POST method that fully replaces a category by ID?
  - id: putWpV2SitesbyWpcomSiteCategoriesbyId
    intent: Replace a category on a site
    question: How do I overwrite a category's name and description on my site?
  - id: patchWpV2SitesbyWpcomSiteCategoriesbyId
    intent: Update a category on a site
    question: Can I change just a category's description without resending everything?
  - id: deleteWpV2SitesbyWpcomSiteCategoriesbyId
    intent: Delete a category from a site
    question: How do I permanently remove a category from my site?
  phrasing_ops: 7
  slug: automattic-categories-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The ceo-voice-agent API from Automattic — 3 operation(s) for ceo-voice-agent.
  name: Automattic Ceo Voice Agent API
  phrasing_intents:
  - id: getWpcomV2CeoVoiceAgentGroundTruth
    intent: Get the ground truth for the CEO voice agent
    question: What does the CEO voice agent ground truth say?
  - id: postWpcomV2CeoVoiceAgentIngest
    intent: Re-run the CEO voice agent ingest
    question: Can I force the CEO voice agent to re-ingest its ground truth?
  - id: postWpcomV2CeoVoiceAgentRunStream
    intent: Run the CEO voice agent stream
    question: How do I get the CEO voice agent to respond to a prompt?
  phrasing_ops: 3
  slug: automattic-ceo-voice-agent-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The checkGoogleDocVisibility API from Automattic — 1 operation(s) for checkgoogledocvisibility.
  name: Automattic Check Google Doc Visibility API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteCheckgoogledocvisibility
    intent: Check whether a site's Google Docs are visible
    question: Can I check whether a site's Google Docs are visible to the public?
  phrasing_ops: 1
  slug: automattic-checkgoogledocvisibility-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The ciab API from Automattic — 1 operation(s) for ciab.
  name: Automattic Ciab API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteCiabAddressAutocompleteToken
    intent: Get an address autocomplete token for a site
    question: How do I get an address autocomplete token for a site?
  phrasing_ops: 1
  slug: automattic-ciab-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The cmp API from Automattic — 3 operation(s) for cmp.
  name: Automattic Cmp API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteCmpConfigurationbyLocale
    intent: Get a site's CMP configuration for a locale
    question: What does the CMP configuration look like for a given locale on my site?
  - id: getWpcomV2SitesbyWpcomSiteCmpVendorsbyLanguage
    intent: List CMP vendors for a language
    question: Which vendors are listed in the cookie consent manager for a language?
  - id: getWpcomV2SitesbyWpcomSiteCmpVGvlSpecificationVersionVendorsbyLanguage
    intent: List CMP vendors for a GVL version
    question: Can I get the CMP vendor list for a specific GVL specification version?
  phrasing_ops: 3
  slug: automattic-cmp-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The colors API from Automattic — 4 operation(s) for colors.
  name: Automattic Colors API
  phrasing_intents:
  - id: getWpcomV2ColorsPalettes
    intent: List color palettes
    question: What color palettes are available for my site?
  - id: getWpcomV2ColorsPalettesbyId
    intent: Get a color palette
    question: What colors make up a specific palette?
  - id: getWpcomV2ColorsPatterns
    intent: List color patterns
    question: Which color patterns can I use on my site?
  - id: getWpcomV2ColorsPatternsbyId
    intent: Get a color pattern
    question: What does a particular color pattern look like?
  phrasing_ops: 4
  slug: automattic-colors-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The coming-soon API from Automattic — 1 operation(s) for coming-soon.
  name: Automattic Coming Soon API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteComingSoon
    intent: Put a site into coming soon mode
    question: How do I hide a site until it's ready?
  phrasing_ops: 1
  slug: automattic-coming-soon-api
- baseURL: https://public-api.wordpress.com/rest/v1.1
  baseurl_source: declared
  description: The comments API from Automattic — 14 operation(s) for comments.
  name: Automattic Comments API
  phrasing_intents:
  - id: getSitesBySiteCommentCounts
    intent: Count a site's comments by status
    question: How many comments are approved, pending or spam on my site?
  - id: getSitesBySiteCommentHistoryByCommentId
    intent: See the audit history of a comment
    question: Who edited a comment and when?
  - id: getSitesBySiteComments
    intent: List recent comments on a site
    question: What are the latest comments on my site?
  - id: getSitesBySiteCommentsByCommentId
    intent: Get one comment
    question: What does a specific comment say?
  - id: postSitesBySiteCommentsByCommentId
    intent: Edit a comment
    question: How do I change the text of an existing comment?
  - id: postSitesBySiteCommentsByCommentIdDelete
    intent: Delete a comment via the action endpoint
    question: How do I delete a comment using the delete action on the comment endpoint?
  - id: getSitesBySiteCommentsByCommentIdLikes
    intent: List likes on a comment
    question: How many likes has a comment received?
  - id: getSitesBySiteCommentsByCommentIdLikesMine
    intent: Check my like on a comment
    question: Have I already liked this comment?
  phrasing_ops: 20
  slug: automattic-comments-api
- baseURL: https://public-api.wordpress.com/rest/v1.1
  baseurl_source: declared
  description: The comments-tree API from Automattic — 1 operation(s) for comments-tree.
  name: Automattic Comments Tree API
  phrasing_intents:
  - id: getSitesBySiteCommentsTree
    intent: Get the comments tree for a site
    question: How do I see the full threaded comments tree for a site?
  phrasing_ops: 1
  slug: automattic-comments-tree-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The commercial-classification API from Automattic — 1 operation(s) for commercial-classification.
  name: Automattic Commercial Classification API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteCommercialClassification
    intent: Create a site's commercial classification
    question: How do I classify a site as commercial for the first time?
  - id: putWpcomV2SitesbyWpcomSiteCommercialClassification
    intent: Replace a site's commercial classification
    question: How do I set a site's commercial classification in one PUT request?
  - id: patchWpcomV2SitesbyWpcomSiteCommercialClassification
    intent: Update a site's commercial classification
    question: How do I change just the commercial classification of a site?
  phrasing_ops: 3
  slug: automattic-commercial-classification-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  conformant_ops: 0
  description: The common-block-layouts API from Automattic — 1 operation(s) for common-block-layouts.
  name: Automattic Common Block Layouts API
  phrasing_intents:
  - id: getWpcomV2CommonBlockLayouts
    intent: List common block layouts
    question: What common block layouts are available for my site?
  phrasing_ops: 1
  slug: automattic-common-block-layouts-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  conformant_ops: 0
  description: The common-starter-site-designs API from Automattic — 1 operation(s) for common-starter-site-designs.
  name: Automattic Common Starter Site Designs API
  phrasing_intents:
  - id: getWpcomV2CommonStarterSiteDesigns
    intent: List common starter site designs
    question: What starter site designs come with WordPress.com?
  phrasing_ops: 1
  slug: automattic-common-starter-site-designs-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The concierge API from Automattic — 11 operation(s) for concierge.
  name: Automattic Concierge API
  phrasing_intents:
  - id: getWpcomV2ConciergeInitial
    intent: Get the concierge onboarding session
    question: What does the concierge onboarding session offer?
  - id: getWpcomV2ConciergeSchedules
    intent: List concierge appointment schedules
    question: Which concierge appointment schedules exist?
  - id: getWpcomV2ConciergeSchedulesbyIdAvailableStaff
    intent: List staff available for a schedule
    question: Who is available to take appointments on a schedule?
  - id: getWpcomV2ConciergeSchedulesbyIdAvailableTimes
    intent: List free appointment slots on a schedule
    question: What times are free on a concierge schedule?
  - id: getWpcomV2ConciergeSchedulesbyScheduleIdAppointments
    intent: List appointments on a schedule
    question: Which appointments are booked on a schedule?
  - id: postWpcomV2ConciergeSchedulesbyScheduleIdAppointments
    intent: Request an appointment on a schedule
    question: How do I book a concierge appointment?
  - id: getWpcomV2ConciergeSchedulesbyScheduleIdAppointmentsAll
    intent: List all appointments on a schedule
    question: Can I see every appointment on a schedule, including cancelled ones?
  - id: postWpcomV2ConciergeSchedulesbyScheduleIdAppointmentsbyAppointmentIdCancel
    intent: Cancel a concierge appointment
    question: How do I cancel a concierge appointment?
  phrasing_ops: 12
  slug: automattic-concierge-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The content-research API from Automattic — 2 operation(s) for content-research.
  name: Automattic Content Research API
  phrasing_intents:
  - id: getWpcomV2ContentResearchSearch
    intent: Search content research results
    question: What does the content research endpoint return for a given topic?
  - id: postWpcomV2ContentResearchSummarize
    intent: Summarize research results
    question: Can I get a summary of a set of research results?
  phrasing_ops: 2
  slug: automattic-content-research-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The copy-from-site API from Automattic — 1 operation(s) for copy-from-site.
  name: Automattic Copy From Site API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteCopyFromSite
    intent: Copy a site's content from another site
    question: How do I copy everything from another blog into my site?
  phrasing_ops: 1
  slug: automattic-copy-from-site-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  conformant_ops: 0
  description: The country-codes API from Automattic — 1 operation(s) for country-codes.
  name: Automattic Country Codes API
  phrasing_intents:
  - id: getWpcomV2CountryCodes
    intent: List country codes
    question: Which country codes does WordPress.com support?
  phrasing_ops: 1
  slug: automattic-country-codes-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  conformant_ops: 0
  description: The courses API from Automattic — 2 operation(s) for courses.
  name: Automattic Courses API
  phrasing_intents:
  - id: getWpcomV2Courses
    intent: Look up a course by slug
    question: How do I find a course by its slug?
  - id: postWpcomV2CoursesVideos
    intent: Add a video to a course
    question: How do I add a video to a course?
  phrasing_ops: 2
  slug: automattic-courses-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  conformant_ops: 0
  description: The currency-overrides API from Automattic — 1 operation(s) for currency-overrides.
  name: Automattic Currency Overrides API
  phrasing_intents:
  - id: getWpcomV2CurrencyOverrides
    intent: List currency overrides
    question: Which currencies are overridden for my sites?
  phrasing_ops: 1
  slug: automattic-currency-overrides-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The dashboard API from Automattic — 5 operation(s) for dashboard.
  name: Automattic Dashboard API
  phrasing_intents:
  - id: getWpcomV2DashboardAdminBar
    intent: Get the dashboard admin bar
    question: What does the WordPress.com dashboard admin bar contain?
  - id: getWpcomV2DashboardSiteFilters
    intent: List dashboard site filters
    question: Which site types can I filter the dashboard by?
  - id: getWpcomV2DashboardSiteIssues
    intent: List dashboard site issues
    question: What issues are showing up in the dashboard for my sites?
  - id: getWpcomV2SitesbyWpcomSiteDashboardCards
    intent: Get dashboard cards for a site
    question: What dashboard cards does a site have?
  - id: getWpcomV2SitesbyWpcomSiteDashboardCardsData
    intent: Fetch dashboard card data for a site
    question: How do I get the data behind dashboard cards on a site?
  phrasing_ops: 5
  slug: automattic-dashboard-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The dashboards API from Automattic — 3 operation(s) for dashboards.
  name: Automattic Dashboards API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteDashboardsbyNameDefaultLayout
    intent: Get a dashboard's default layout
    question: What does a site's dashboard default layout look like?
  - id: getWpcomV2SitesbyWpcomSiteDashboardsbyNameSections
    intent: List a dashboard's sections
    question: Which sections make up a dashboard?
  - id: getWpcomV2SitesbyWpcomSiteDashboardsbyNameSectionsbySectionDefaultLayout
    intent: Get the default layout of a dashboard section
    question: What is the out-of-the-box layout for one particular section of a site dashboard?
  phrasing_ops: 3
  slug: automattic-dashboards-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The deepl API from Automattic — 1 operation(s) for deepl.
  name: Automattic Deepl API
  phrasing_intents:
  - id: postWpcomV2DeeplTranslate
    intent: Translate text with DeepL
    question: Can I translate a sentence into French with DeepL through WordPress.com?
  phrasing_ops: 1
  slug: automattic-deepl-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The dictation-client-secret API from Automattic — 3 operation(s) for dictation-client-secret.
  name: Automattic Dictation Client Secret API
  phrasing_intents:
  - id: postWpcomV2DictationClientSecret
    intent: Request a dictation client secret
    question: How do I get a client secret for dictation?
  - id: getWpcomV2DictationClientSecretRemainingTime
    intent: Check how long dictation client secrets last
    question: How much time is left on my dictation client secret?
  - id: postWpcomV2DictationClientSecretSettle
    intent: Settle a dictation client secret
    question: How do I settle a dictation client secret after dictation?
  phrasing_ops: 3
  slug: automattic-dictation-client-secret-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The discount API from Automattic — 1 operation(s) for discount.
  name: Automattic Discount API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteDiscount
    intent: Get a site's discount
    question: What discount is applied to my site?
  phrasing_ops: 1
  slug: automattic-discount-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The do-it-for-me API from Automattic — 1 operation(s) for do-it-for-me.
  name: Automattic Do It For Me API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteDoItForMeWebsiteContent
    intent: Create a site's generated website content
    question: Can I ask the site builder to generate pages and a logo for my site?
  - id: putWpcomV2SitesbyWpcomSiteDoItForMeWebsiteContent
    intent: Replace a site's generated website content
    question: How do I overwrite the builder-generated pages on my site?
  - id: getWpcomV2SitesbyWpcomSiteDoItForMeWebsiteContent
    intent: Get a site's generated website content
    question: What pages and content did the site builder generate for my site?
  phrasing_ops: 3
  slug: automattic-do-it-for-me-api
- baseURL: https://public-api.wordpress.com/rest/v1.3
  baseurl_source: contract
  description: The domain-connect API from Automattic — 5 operation(s) for domain-connect.
  name: Automattic Domain Connect API
  phrasing_intents:
  - id: getDomainConnectAuthorizeV2DomaintemplatesProvidersByProviderIdServicesByServiceIdApply
    intent: Start applying a Domain Connect template to a domain
    question: How do I begin applying a Domain Connect template to my domain?
  - id: getDomainConnectAuthorizeV2DomaintemplatesProvidersByProviderIdServicesByServiceIdApplyAuthorized
    intent: Apply a template after authorization
    question: How do I finish applying a Domain Connect template after the user grants permission?
  - id: getDomainConnectUnsupported
    intent: Report an unsupported Domain Connect endpoint
    question: What does WordPress.com return for an unsupported Domain Connect endpoint?
  - id: getDomainConnectV2DomaintemplatesProvidersByProviderIdServicesByServiceId
    intent: Check whether a Domain Connect template is supported
    question: Is a particular Domain Connect template supported for my domain?
  - id: getDomainConnectV2ByDomainSettings
    intent: Get Domain Connect settings for a domain
    question: What settings does WordPress.com recommend for Domain Connect on my domain?
  phrasing_ops: 5
  slug: automattic-domain-connect-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The domains API from Automattic — 25 operation(s) for domains.
  name: Automattic Domains API
  phrasing_intents:
  - id: getWpcomV2DomainsAuctionExpiredDomainStats
    intent: Get stats on expired domains in auction
    question: How many expired domains are currently in the auction?
  - id: getWpcomV2DomainsAuctionExpiredListCsv
    intent: Download the expired domain auction list as CSV
    question: Can I download the list of domains that just dropped into auction?
  - id: postWpcomV2DomainsAuctionRenew
    intent: Renew a domain I just won in auction
    question: How do I renew a domain I won in the auction?
  - id: postWpcomV2DomainsAuctionTransferQueryString
    intent: Transfer a domain into auction
    question: Can I transfer a domain into the auction?
  - id: getWpcomV2DomainsBulkActions
    intent: List pending bulk domain actions
    question: Which bulk domain actions are still waiting to run?
  - id: deleteWpcomV2DomainsBulkActions
    intent: Clear all pending bulk domain actions
    question: Can I clear every bulk domain action at once?
  - id: postWpcomV2DomainsBulkActionsSetAutoRenew
    intent: Turn auto-renew on for many domains
    question: Can I turn on auto-renew for a batch of domains?
  - id: postWpcomV2DomainsBulkActionsUpdateContactInfo
    intent: Update contact info for many domains
    question: Can I change the registrant contact on a batch of domains?
  phrasing_ops: 31
  slug: automattic-domains-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The editor API from Automattic — 1 operation(s) for editor.
  name: Automattic Editor API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteEditorRedirect
    intent: Get an editor redirect URL for a site
    question: How do I get a redirect URL so I can open the WordPress.com editor for a site?
  phrasing_ops: 1
  slug: automattic-editor-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The editor-assets API from Automattic — 1 operation(s) for editor-assets.
  name: Automattic Editor Assets API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteEditorAssets
    intent: Get editor assets for a site
    question: What CSS and JavaScript does the Gutenberg editor load on my site?
  phrasing_ops: 1
  slug: automattic-editor-assets-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The email-like API from Automattic — 1 operation(s) for email-like.
  name: Automattic Email Like API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteEmailLike
    intent: Like a post by email
    question: How does a reader who arrives by email react to a post and signal a like?
  phrasing_ops: 1
  slug: automattic-email-like-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The email-preview API from Automattic — 1 operation(s) for email-preview.
  name: Automattic Email Preview API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteEmailPreview
    intent: Preview a site email
    question: Can I preview a site's email before it goes out?
  phrasing_ops: 1
  slug: automattic-email-preview-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The emails API from Automattic — 10 operation(s) for emails.
  name: Automattic Emails API
  phrasing_intents:
  - id: getWpcomV2EmailsTitanbyAccountIdControlPanelAutoLoginUrl
    intent: Get a Titan email control panel auto-login link
    question: How do I get a one-click login link to the Titan email control panel for an account?
  - id: getWpcomV2EmailsTitanbyAccountIdControlPanelIframeUrl
    intent: Get a Titan email control panel iframe URL
    question: Can I embed the Titan email control panel in an iframe for an account?
  - id: getWpcomV2EmailsTitanbyDomainCheckMailboxAvailabilitybyMailbox
    intent: Check if a Titan mailbox name is available
    question: Is a mailbox name still available on my Titan email domain?
  - id: postWpcomV2EmailsTitanbyDomainMailboxCreate
    intent: Create a Titan mailbox
    question: How do I create a new mailbox on my Titan email domain?
  - id: deleteWpcomV2EmailsTitanbyDomainMailboxbyMailbox
    intent: Delete a Titan mailbox
    question: How do I delete a mailbox from my Titan email domain?
  - id: getWpcomV2EmailsTitanbyDomainOrderProvisioningUrl
    intent: Get the provisioning URL for a Titan email domain
    question: Where do I order email hosting for a domain through Titan?
  - id: getWpcomV2SitesbyWpcomSiteEmailsAccountsbyDomain
    intent: Get a site's email account for a domain
    question: Which email account is set up for a domain on my site?
  - id: getWpcomV2SitesbyWpcomSiteEmailsAccountsbyDomainMailboxes
    intent: List mailboxes on a site's email account
    question: What mailboxes exist on a domain's email account on my site?
  phrasing_ops: 10
  slug: automattic-emails-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The enterpret-webhook API from Automattic — 1 operation(s) for enterpret-webhook.
  name: Automattic Enterpret Webhook API
  phrasing_intents:
  - id: postWpcomV2EnterpretWebhookbySecretbyEnterpretApiKey
    intent: Send a webhook to Enterpret
    question: How do I send a webhook to Enterpret for a site?
  phrasing_ops: 1
  slug: automattic-enterpret-webhook-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The experiments API from Automattic — 29 operation(s) for experiments.
  name: Automattic Experiments API
  phrasing_intents:
  - id: getWpcomV2Experiments010AnalysesbyExperimentId
    intent: Get an experiment's analysis
    question: What did the analysis of an experiment look like?
  - id: getWpcomV2Experiments010AnalysesbyExperimentIdLatest
    intent: Get the latest analysis of an experiment
    question: What is the most recent analysis of an experiment?
  - id: patchWpcomV2Experiments010Assignments
    intent: Assign users to experiment variations
    question: How do I assign a logged-in user to an experiment variation?
  - id: postWpcomV2Experiments010AssignmentsLog
    intent: Log an experiment assignment for a user
    question: How do I record that a user was assigned to an experiment variation?
  - id: getWpcomV2Experiments010AssignmentsbyPlatform
    intent: List experiment assignments for a platform
    question: Which users were assigned to experiments on a given platform?
  - id: getWpcomV2Experiments010AutocompleteEvents
    intent: List experiment event types
    question: What event types can I use in experiments?
  - id: getWpcomV2Experiments010AutocompleteEventsbyName
    intent: Look up an experiment event type
    question: What does a specific experiment event type record?
  - id: getWpcomV2Experiments010AutocompleteProducts
    intent: List experiment product types
    question: What product types can I target in experiments?
  phrasing_ops: 42
  slug: automattic-experiments-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The external-contributors API from Automattic — 3 operation(s) for external-contributors.
  name: Automattic External Contributors API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteExternalContributors
    intent: List external contributors on a site
    question: Which external contributors have access to my site?
  - id: postWpcomV2SitesbyWpcomSiteExternalContributorsAdd
    intent: Add an external contributor to a site
    question: How do I invite a guest author to my site?
  - id: postWpcomV2SitesbyWpcomSiteExternalContributorsRemove
    intent: Remove an external contributor from a site
    question: How do I revoke a guest author's access?
  phrasing_ops: 3
  slug: automattic-external-contributors-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The external-media API from Automattic — 7 operation(s) for external-media.
  name: Automattic External Media API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteExternalMediaConnectionbyService
    intent: Check a media connection
    question: Is my site connected to a media service like Google Photos?
  - id: deleteWpcomV2SitesbyWpcomSiteExternalMediaConnectionbyService
    intent: Disconnect a media connection
    question: How do I disconnect my site from a media service?
  - id: getWpcomV2SitesbyWpcomSiteExternalMediaConnectionbyServicePickerStatus
    intent: Get the media picker status for a service
    question: Is the media picker enabled for this external service on my site?
  - id: postWpcomV2SitesbyWpcomSiteExternalMediaCopybyService
    intent: Copy media from a service
    question: How do I copy a photo from Google Photos into my post?
  - id: getWpcomV2SitesbyWpcomSiteExternalMediaListbyService
    intent: List media from a service
    question: What photos are available from Google Photos on my site?
  - id: postWpcomV2SitesbyWpcomSiteExternalMediaProxybyService
    intent: Proxy a media URL
    question: How do I proxy a media URL from a service?
  - id: postWpcomV2SitesbyWpcomSiteExternalMediaSessionbyService
    intent: Start a media picker session
    question: How do I open the media picker for a service?
  - id: getWpcomV2SitesbyWpcomSiteExternalMediaSessionbyServicebySessionId
    intent: Get a media picker session
    question: Is my media picker session still open?
  phrasing_ops: 9
  slug: automattic-external-media-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The external-services API from Automattic — 1 operation(s) for external-services.
  name: Automattic External Services API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteExternalServices
    intent: List external services connected to a site
    question: Which external services are connected to my WordPress.com site?
  phrasing_ops: 1
  slug: automattic-external-services-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The feedback API from Automattic — 14 operation(s) for feedback.
  name: Automattic Feedback API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteFeedback
    intent: List feedback submissions on a site
    question: What feedback has been submitted on my site?
  - id: postWpV2SitesbyWpcomSiteFeedback
    intent: Submit feedback for a site
    question: How do I submit a new feedback response on a site?
  - id: postWpV2SitesbyWpcomSiteFeedbackBulkActions
    intent: Apply bulk actions to feedback
    question: Can I mark several feedback items as read at once?
  - id: getWpV2SitesbyWpcomSiteFeedbackConfig
    intent: Get a site's feedback settings
    question: What feedback settings are configured for my site?
  - id: getWpV2SitesbyWpcomSiteFeedbackCounts
    intent: Count feedback on a site
    question: How many feedback items have been submitted on my site?
  - id: postWpV2SitesbyWpcomSiteFeedbackDismissClassicFormsNotice
    intent: Dismiss the classic feedback forms notice
    question: How do I stop the classic feedback forms notice from showing on my site?
  - id: getWpV2SitesbyWpcomSiteFeedbackFilters
    intent: List feedback filters for a site
    question: What filters are available for filtering feedback on my site?
  - id: getWpV2SitesbyWpcomSiteFeedbackIntegrations
    intent: List feedback integrations for a site
    question: Which feedback integrations are connected to my site?
  phrasing_ops: 21
  slug: automattic-feedback-api
- baseURL: https://public-api.wordpress.com/rest/v1.1
  baseurl_source: declared
  description: The follow API from Automattic — 4 operation(s) for follow.
  name: Automattic Follow API
  phrasing_intents:
  - id: getSitesBySiteFollows
    intent: List who follows a site
    question: Who is following a particular blog?
  - id: getSitesBySiteFollowsMine
    intent: Check whether I follow a site
    question: Am I following a given blog?
  - id: postSitesBySiteFollowsMineDelete
    intent: Unfollow a blog
    question: How do I stop following a blog?
  - id: postSitesBySiteFollowsNew
    intent: Follow a blog
    question: How do I follow a blog?
  phrasing_ops: 4
  slug: automattic-follow-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The following API from Automattic — 2 operation(s) for following.
  name: Automattic Following API
  phrasing_intents:
  - id: getWpcomV2FollowingMine
    intent: List the blogs I follow
    question: Which blogs am I currently following?
  - id: getWpcomV2FollowingRecommendations
    intent: Get blog recommendations to follow
    question: Which blogs does WordPress.com recommend I follow?
  phrasing_ops: 2
  slug: automattic-following-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The font-collections API from Automattic — 2 operation(s) for font-collections.
  name: Automattic Font Collections API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteFontCollections
    intent: List font collections on a site
    question: Which font collections are available on a WordPress.com site?
  - id: getWpV2SitesbyWpcomSiteFontCollectionsbySlug
    intent: Get a font collection by slug
    question: How do I fetch one font collection by slug?
  phrasing_ops: 2
  slug: automattic-font-collections-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The font-families API from Automattic — 4 operation(s) for font-families.
  name: Automattic Font Families API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteFontFamilies
    intent: List a site's font families
    question: Which font families are defined for my WordPress.com site?
  - id: postWpV2SitesbyWpcomSiteFontFamilies
    intent: Add a font family to a site
    question: How do I add a new font family to my site's theme?
  - id: getWpV2SitesbyWpcomSiteFontFamiliesbyFontFamilyIdFontFaces
    intent: List font faces of a font family
    question: What font faces make up a particular font family on my site?
  - id: postWpV2SitesbyWpcomSiteFontFamiliesbyFontFamilyIdFontFaces
    intent: Add a font face to a font family
    question: How do I add a new font face to an existing font family?
  - id: getWpV2SitesbyWpcomSiteFontFamiliesbyFontFamilyIdFontFacesbyId
    intent: Get a font face of a font family
    question: What are the settings of one font face in a font family?
  - id: deleteWpV2SitesbyWpcomSiteFontFamiliesbyFontFamilyIdFontFacesbyId
    intent: Delete a font face from a font family
    question: How do I remove a font face from a font family?
  - id: getWpV2SitesbyWpcomSiteFontFamiliesbyId
    intent: Get a font family
    question: What settings does a specific font family have?
  - id: postWpV2SitesbyWpcomSiteFontFamiliesbyId
    intent: Create a font family by ID
    question: Can I create a font family on a site by its ID rather than its slug?
  phrasing_ops: 11
  slug: automattic-font-families-api
- baseURL: https://public-api.wordpress.com/rest/v1.1
  baseurl_source: declared
  description: The freshly-pressed API from Automattic — 1 operation(s) for freshly-pressed.
  name: Automattic Freshly Pressed API
  phrasing_intents:
  - id: getFreshlyPressed
    intent: Get the Freshly Pressed picks
    question: Which blog posts are Freshly Pressed this week?
  phrasing_ops: 1
  slug: automattic-freshly-pressed-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The fsor-airtable-report API from Automattic — 1 operation(s) for fsor-airtable-report.
  name: Automattic Fsor Airtable Report API
  phrasing_intents:
  - id: postWpcomV2FsorAirtableReportGenerate
    intent: Generate an Airtable clustering report
    question: How do I generate a clustering report from Airtable records?
  phrasing_ops: 1
  slug: automattic-fsor-airtable-report-api
- baseURL: https://public-api.wordpress.com/rest/v1.1
  baseurl_source: declared
  description: The general API from Automattic — 5 operation(s) for general.
  name: Automattic General API
  phrasing_intents:
  - id: postSitesBySiteSyncNow
    intent: Force an immediate sync of a site's top items
    question: How do I kick off a sync of my site's top items right now?
  - id: getSitesBySiteSyncStatus
    intent: Check the status of a site's full sync
    question: Has the full sync on my site finished?
  - id: getSitesBySiteTranslations
    intent: Get core translation info for a Jetpack site
    question: What does Jetpack know about the core installation of my site?
  - id: postSitesBySiteTranslations
    intent: Toggle automatic core updates for a Jetpack site
    question: Can I turn off automatic core updates on my Jetpack blog?
  - id: postSitesBySiteTranslationsUpdate
    intent: Update all translations on a Jetpack site
    question: How do I force Jetpack to update all translations on my site?
  - id: getSitesBySiteUpdates
    intent: Count available updates for a site
    question: How many updates are waiting for my site?
  phrasing_ops: 6
  slug: automattic-general-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The github API from Automattic — 2 operation(s) for github.
  name: Automattic Github API
  phrasing_intents:
  - id: postWpcomV2Github
    intent: Connect a WordPress.com site to a GitHub repo
    question: How do I link a GitHub repository to my WordPress.com site?
  - id: postWpcomV2GithubCommitEmailValidator
    intent: Validate a GitHub commit email
    question: How do I check that a GitHub commit email is valid before syncing it?
  phrasing_ops: 2
  slug: automattic-github-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The global-styles API from Automattic — 6 operation(s) for global-styles.
  name: Automattic Global Styles API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteGlobalStylesThemesbyStylesheet
    intent: Get a theme's global styles
    question: How do I read the global styles for a theme on a site?
  - id: getWpV2SitesbyWpcomSiteGlobalStylesThemesbyStylesheetVariations
    intent: List a theme's global style variations
    question: What style variations exist for a theme's global styles?
  - id: getWpV2SitesbyWpcomSiteGlobalStylesbyId
    intent: Get a site's global styles
    question: How do I fetch a single theme.json on a site?
  - id: postWpV2SitesbyWpcomSiteGlobalStylesbyId
    intent: Create a global styles variation
    question: How do I create a new named global styles variation?
  - id: putWpV2SitesbyWpcomSiteGlobalStylesbyId
    intent: Replace a global styles variation
    question: How do I overwrite a named global styles variation?
  - id: patchWpV2SitesbyWpcomSiteGlobalStylesbyId
    intent: Update a global styles variation
    question: How do I change the styles of an existing global styles variation?
  - id: getWpV2SitesbyWpcomSiteGlobalStylesbyParentRevisions
    intent: List revisions of a global styles variation
    question: What revisions exist for a global styles variation?
  - id: getWpV2SitesbyWpcomSiteGlobalStylesbyParentRevisionsbyId
    intent: Get one revision of a global styles variation
    question: How do I fetch a single revision of a global styles variation?
  phrasing_ops: 9
  slug: automattic-global-styles-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The global-styles-variation API from Automattic — 5 operation(s) for global-styles-variation.
  name: Automattic Global Styles Variation API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteGlobalStylesVariationColorPalettes
    intent: List a site's color palettes
    question: What color palettes are available for a site's global styles variation?
  - id: getWpcomV2SitesbyWpcomSiteGlobalStylesVariationCurrent
    intent: Get the current global styles variation
    question: Which global styles variation is my site currently using?
  - id: getWpcomV2SitesbyWpcomSiteGlobalStylesVariationFontPairings
    intent: List a site's font pairings
    question: Which font pairings are used in a site's global styles variation?
  - id: getWpcomV2SitesbyWpcomSiteGlobalStylesVariationSiteAccentColor
    intent: Get a site's accent color
    question: What accent color is set on my site?
  - id: postWpcomV2SitesbyWpcomSiteGlobalStylesVariationSiteAccentColor
    intent: Set a site's accent color (POST)
    question: Can I set a site's accent color with a POST request?
  - id: putWpcomV2SitesbyWpcomSiteGlobalStylesVariationSiteAccentColor
    intent: Set a site's accent color (PUT)
    question: How do I set my site's accent color with a PUT request?
  - id: patchWpcomV2SitesbyWpcomSiteGlobalStylesVariationSiteAccentColor
    intent: Change a site's accent color (PATCH)
    question: Can I change just the accent color of my site without a full update?
  - id: getWpcomV2SitesbyWpcomSiteGlobalStylesVariationTheme
    intent: Get a site's global styles variation theme
    question: Which theme is a site's global styles variation based on?
  phrasing_ops: 8
  slug: automattic-global-styles-variation-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The glossary API from Automattic — 2 operation(s) for glossary.
  name: Automattic Glossary API
  phrasing_intents:
  - id: getWpcomV2Glossary
    intent: List the glossary of terms
    question: What terms are in the glossary of my site?
  - id: postWpcomV2Glossary
    intent: Add a glossary term
    question: How do I add a new term to the glossary?
  - id: getWpcomV2GlossarybyItemId
    intent: Get a glossary term
    question: What does a specific glossary term mean?
  - id: postWpcomV2GlossarybyItemId
    intent: Replace a glossary term with a POST
    question: Is there a POST method that replaces a glossary term?
  - id: putWpcomV2GlossarybyItemId
    intent: Replace a glossary term
    question: How do I overwrite a glossary term completely?
  - id: patchWpcomV2GlossarybyItemId
    intent: Update a glossary term
    question: How do I change just the description of a glossary term?
  - id: deleteWpcomV2GlossarybyItemId
    intent: Delete a glossary term
    question: How do I remove a term from the glossary?
  phrasing_ops: 7
  slug: automattic-glossary-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The goodreads API from Automattic — 1 operation(s) for goodreads.
  name: Automattic Goodreads API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteGoodreadsUserId
    intent: Get a Goodreads user ID for a site
    question: How do I find the Goodreads user ID linked to my site?
  phrasing_ops: 1
  slug: automattic-goodreads-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The google-drive API from Automattic — 2 operation(s) for google-drive.
  name: Automattic Google Drive API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteGoogleDriveConnection
    intent: Get the Google Drive connection for a site
    question: Is my site connected to Google Drive?
  - id: postWpcomV2SitesbyWpcomSiteGoogleDriveSheets
    intent: Create a Google Sheet on a site
    question: Can I create a new Google Sheet for my site?
  - id: putWpcomV2SitesbyWpcomSiteGoogleDriveSheets
    intent: Replace a Google Sheet on a site
    question: How do I overwrite a Google Sheet on my site with new rows?
  - id: patchWpcomV2SitesbyWpcomSiteGoogleDriveSheets
    intent: Update a Google Sheet on a site
    question: Can I append rows to an existing Google Sheet on my site?
  phrasing_ops: 4
  slug: automattic-google-drive-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The grafana API from Automattic — 1 operation(s) for grafana.
  name: Automattic Grafana API
  phrasing_intents:
  - id: postWpcomV2GrafanaAlertWebhook
    intent: Send an alert to Grafana
    question: How do I send a Grafana alert to WordPress.com?
  phrasing_ops: 1
  slug: automattic-grafana-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The gravatar API from Automattic — 13 operation(s) for gravatar.
  name: Automattic Gravatar API
  phrasing_intents:
  - id: postWpcomV2GravatarCustomDomainsAddEmailForward
    intent: Add an email forward to a custom domain
    question: How do I forward mail from a custom domain to another address?
  - id: deleteWpcomV2GravatarCustomDomainsDeleteEmailForward
    intent: Remove an email forward from a custom domain
    question: How do I stop forwarding mail from a custom domain?
  - id: getWpcomV2GravatarCustomDomainsEmailForwards
    intent: List email forwards on a custom domain
    question: Which mailboxes on my custom domain are forwarding?
  - id: getWpcomV2GravatarCustomDomainsPurchase
    intent: Check the price of a custom domain
    question: How much does a custom domain cost?
  - id: postWpcomV2GravatarCustomDomainsSetAutoRenew
    intent: Turn auto-renew on for a custom Gravatar domain
    question: Can I enable auto-renewal for my custom Gravatar domain?
  - id: putWpcomV2GravatarCustomDomainsSetAutoRenew
    intent: Set auto-renew for a domain subscription
    question: How do I turn on auto-renew for my domain?
  - id: patchWpcomV2GravatarCustomDomainsSetAutoRenew
    intent: Change auto-renew on a custom domain subscription
    question: Can I turn auto-renew off for a custom Gravatar domain?
  - id: postWpcomV2GravatarCustomDomainsSetEmailForward
    intent: Set up email forwarding for a custom Gravatar domain
    question: How do I forward emails from a custom Gravatar domain?
  phrasing_ops: 27
  slug: automattic-gravatar-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The gravatar-upload API from Automattic — 1 operation(s) for gravatar-upload.
  name: Automattic Gravatar Upload API
  phrasing_intents:
  - id: postWpcomV2GravatarUpload
    intent: Upload a profile photo for a WordPress.com account
    question: How do I set a profile photo for my WordPress.com account?
  phrasing_ops: 1
  slug: automattic-gravatar-upload-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The guidelines API from Automattic — 6 operation(s) for guidelines.
  name: Automattic Guidelines API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteGuidelines
    intent: List a site's guidelines
    question: What guidelines apply to a site on WordPress.com?
  - id: postWpV2SitesbyWpcomSiteGuidelines
    intent: Create a guideline
    question: How do I create a new guideline for a site?
  - id: getWpV2SitesbyWpcomSiteGuidelinesbyId
    intent: Get a guideline
    question: What does a specific guideline say?
  - id: postWpV2SitesbyWpcomSiteGuidelinesbyId
    intent: Duplicate a guideline
    question: Can I duplicate an existing guideline as a new one?
  - id: putWpV2SitesbyWpcomSiteGuidelinesbyId
    intent: Replace a guideline
    question: How do I overwrite a guideline's content?
  - id: patchWpV2SitesbyWpcomSiteGuidelinesbyId
    intent: Update a guideline
    question: How do I change just the title of a guideline?
  - id: deleteWpV2SitesbyWpcomSiteGuidelinesbyId
    intent: Delete a guideline
    question: How do I delete a guideline from a site?
  - id: getWpV2SitesbyWpcomSiteGuidelinesbyIdAutosaves
    intent: List a guideline's autosaves
    question: What autosaves exist for a guideline?
  phrasing_ops: 13
  slug: automattic-guidelines-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The gutenberg API from Automattic — 3 operation(s) for gutenberg.
  name: Automattic Gutenberg API
  phrasing_intents:
  - id: getWpcomV2GutenbergCoreServerBlockSettings
    intent: Get core server block settings
    question: What core server block settings does Gutenberg use?
  - id: getWpcomV2SitesbyWpcomSiteGutenberg
    intent: Get a site's Gutenberg editor settings
    question: Which editor is a site using for Gutenberg?
  - id: postWpcomV2SitesbyWpcomSiteGutenberg
    intent: Create a site's Gutenberg editor settings
    question: How do I set Gutenberg editor settings for a new site?
  - id: putWpcomV2SitesbyWpcomSiteGutenberg
    intent: Replace a site's Gutenberg editor settings
    question: How do I set a site's Gutenberg editor settings in one go?
  - id: patchWpcomV2SitesbyWpcomSiteGutenberg
    intent: Update a site's Gutenberg editor settings
    question: Can I change just one setting of a site's Gutenberg editor?
  - id: getWpcomV2SitesbyWpcomSiteGutenbergAvailableExtensions
    intent: List Gutenberg extensions available to a site
    question: Which Gutenberg extensions can a site install?
  phrasing_ops: 6
  slug: automattic-gutenberg-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The gutenpen API from Automattic — 3 operation(s) for gutenpen.
  name: Automattic Gutenpen API
  phrasing_intents:
  - id: getWpcomV2GutenpenPatterns
    intent: List GutenPen patterns
    question: What GutenPen patterns are available for my site?
  - id: postWpcomV2GutenpenPostContent
    intent: Save post content to a GutenPen pattern
    question: How do I save a post's content into a GutenPen pattern?
  - id: deleteWpcomV2GutenpenPostContentbyPostId
    intent: Delete a saved GutenPen pattern
    question: Can I delete a post I saved as a GutenPen pattern?
  phrasing_ops: 3
  slug: automattic-gutenpen-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The hello API from Automattic — 1 operation(s) for hello.
  name: Automattic Hello API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteHello
    intent: Get the Hello message for a site
    question: What does the Hello message say for my WordPress.com site?
  phrasing_ops: 1
  slug: automattic-hello-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The help API from Automattic — 22 operation(s) for help.
  name: Automattic Help API
  phrasing_intents:
  - id: getWpcomV2HelpArticle
    intent: Look up a help article by URL
    question: Can I fetch a WordPress.com help article from its URL?
  - id: getWpcomV2HelpArticlebyBlogIdbyPostId
    intent: Get a help article on a blog
    question: How do I read a help article that lives on a particular blog?
  - id: getWpcomV2HelpArticles
    intent: Get several help articles
    question: Can I fetch a batch of help articles by post ID?
  - id: postWpcomV2HelpAuthenticateChat
    intent: Authenticate a chat with support
    question: How do I start a chat with WordPress.com support?
  - id: getWpcomV2HelpCourses
    intent: List help courses
    question: What help courses are available to new users?
  - id: postWpcomV2HelpCsat
    intent: Submit a support satisfaction score
    question: How do I rate support after a ticket?
  - id: getWpcomV2HelpCta
    intent: Get a help center call to action
    question: What call to action does the help center show?
  - id: postWpcomV2HelpForumNew
    intent: Start a help forum thread
    question: How do I post a new question in the help forums?
  phrasing_ops: 24
  slug: automattic-help-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The home API from Automattic — 2 operation(s) for home.
  name: Automattic Home API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteHomeLayout
    intent: Get a site's home layout
    question: What does the home layout of my site look like?
  - id: postWpcomV2SitesbyWpcomSiteHomeLayoutSkip
    intent: Skip a home layout card (POST)
    question: Can I skip a home card on my site's home screen with a POST?
  - id: putWpcomV2SitesbyWpcomSiteHomeLayoutSkip
    intent: Skip a home layout card
    question: How do I dismiss a card from my site's home screen?
  - id: patchWpcomV2SitesbyWpcomSiteHomeLayoutSkip
    intent: Skip a home layout card (PATCH)
    question: Can I patch a home card skip on my site?
  phrasing_ops: 4
  slug: automattic-home-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The host-partners API from Automattic — 39 operation(s) for host-partners.
  name: Automattic Host Partners API
  phrasing_intents:
  - id: getWpcomV2HostPartners
    intent: List host partner accounts
    question: Which host partner accounts exist?
  - id: postWpcomV2HostPartnersForbyClientIdMetricsSitebySite
    intent: Record metrics for a host partner site
    question: How do I send metrics for a site a host partner manages?
  - id: getWpcomV2HostPartnersForbyClientIdSiteMetabySitebyKey
    intent: Read a host partner site's metadata
    question: What is stored in a host partner site's metadata?
  - id: getWpcomV2HostPartnersJetpackLicenses
    intent: List host partner Jetpack licenses
    question: Which Jetpack licenses are held by host partners?
  - id: deleteWpcomV2HostPartnersJetpackbyLicenseKey
    intent: Revoke a host partner Jetpack license
    question: How do I revoke a Jetpack license a host partner holds?
  - id: getWpcomV2HostPartnersMembers
    intent: List host partner team members
    question: Who are the members of a host partner team?
  - id: postWpcomV2HostPartnersMembersInvite
    intent: Invite a member to a host partner team
    question: How do I invite someone to a host partner team?
  - id: getWpcomV2HostPartnersMembersInvitesMine
    intent: List my host partner team invites
    question: Which team invites have been sent to me?
  phrasing_ops: 44
  slug: automattic-host-partners-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The hosting API from Automattic — 23 operation(s) for hosting.
  name: Automattic Hosting API
  phrasing_intents:
  - id: postWpcomV2HostingGithubAccounts
    intent: Connect a GitHub access token to hosting
    question: How do I connect my GitHub access token to WordPress.com hosting?
  - id: getWpcomV2HostingGithubAppAuthorize
    intent: Start the GitHub app authorization flow
    question: Where do I begin authorizing a GitHub app for hosting?
  - id: getWpcomV2HostingGithubAppCallback
    intent: Complete the GitHub app authorization callback
    question: What happens after I authorize the GitHub app in the callback?
  - id: getWpcomV2HostingGithubAppInstall
    intent: Get the GitHub app installation URL
    question: Where do I install the GitHub app for hosting?
  - id: postWpcomV2HostingGithubAppWebhook
    intent: Send a GitHub app installation webhook
    question: How do I notify the GitHub app of a new installation?
  - id: getWpcomV2HostingGithubInstallations
    intent: List GitHub app installations for hosting
    question: Which GitHub apps are installed for hosting?
  - id: getWpcomV2HostingGithubRepositories
    intent: List repositories for a GitHub installation
    question: Which repositories can I deploy from for hosting?
  - id: getWpcomV2HostingGithubRepositoryBranches
    intent: List branches of a GitHub repository
    question: What branches exist in my GitHub repository for hosting?
  phrasing_ops: 35
  slug: automattic-hosting-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The hosting-provider API from Automattic — 1 operation(s) for hosting-provider.
  name: Automattic Hosting Provider API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteHostingProvider
    intent: Get a site's hosting provider
    question: Which hosting provider is a site using?
  phrasing_ops: 1
  slug: automattic-hosting-provider-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The iap API from Automattic — 3 operation(s) for iap.
  name: Automattic Iap API
  phrasing_intents:
  - id: postWpcomV2IapNotification
    intent: Send an in-app purchase receipt notification
    question: How does WordPress.com verify an in-app purchase receipt from Apple or Google?
  - id: getWpcomV2IapOrders
    intent: List in-app purchase orders
    question: What in-app purchases have been made on my site?
  - id: postWpcomV2IapOrders
    intent: Record an in-app purchase
    question: How do I record an in-app purchase made through Apple or Google?
  - id: getWpcomV2IapProducts
    intent: List in-app purchase products
    question: Which in-app products are available on my site?
  phrasing_ops: 4
  slug: automattic-iap-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The icon-collections API from Automattic — 2 operation(s) for icon-collections.
  name: Automattic Icon Collections API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteIconCollections
    intent: List icon collections on a site
    question: Which icon collections are available on my WordPress.com site?
  - id: getWpV2SitesbyWpcomSiteIconCollectionsbySlug
    intent: Get an icon collection by slug
    question: How do I fetch one icon collection by its slug?
  phrasing_ops: 2
  slug: automattic-icon-collections-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The icons API from Automattic — 3 operation(s) for icons.
  name: Automattic Icons API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteIcons
    intent: List a site's icon collections
    question: Which icon collections does my site have?
  - id: getWpV2SitesbyWpcomSiteIconsbyCollection
    intent: Get one icon collection
    question: How do I fetch a single icon collection by slug?
  - id: getWpV2SitesbyWpcomSiteIconsbyName
    intent: Get an icon by name
    question: How do I fetch a single icon by its name?
  phrasing_ops: 3
  slug: automattic-icons-api
- baseURL: https://public-api.wordpress.com/rest/v1.1
  baseurl_source: declared
  description: The import API from Automattic — 4 operation(s) for import.
  name: Automattic Import API
  phrasing_intents:
  - id: getSitesBySiteImports
    intent: List current imports on a site
    question: Is there an import already in progress on my site?
  - id: postSitesBySiteImportsLibraryNew
    intent: Prepare an import from a blueprint library
    question: Can I kick off a new import from a blueprint library?
  - id: postSitesBySiteImportsNew
    intent: Prepare an import from a file or URL
    question: How do I start a new import from a file or URL?
  - id: getSitesBySiteImportsByImportId
    intent: Get the state of one import
    question: Has my import finished yet?
  - id: postSitesBySiteImportsByImportId
    intent: Update an import's status
    question: Can I update the status of an import I already prepared?
  phrasing_ops: 5
  slug: automattic-import-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The imports API from Automattic — 2 operation(s) for imports.
  name: Automattic Imports API
  phrasing_intents:
  - id: getWpcomV2ImportsUrlAnalyzerImages
    intent: Analyze images on a URL for import
    question: Can I see what images a WordPress.com site would import from a URL?
  - id: getWpcomV2ImportsUrlAnalyzerMultiple
    intent: Analyze several URLs for import
    question: Can I analyze multiple URLs at once to see what would be imported?
  phrasing_ops: 2
  slug: automattic-imports-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The individual-subscriber-stats API from Automattic — 1 operation(s) for individual-subscriber-stats.
  name: Automattic Individual Subscriber Stats API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteIndividualSubscriberStats
    intent: Get a subscriber's stats on a site
    question: How do I see the stats of one subscriber on a WordPress.com site?
  phrasing_ops: 1
  slug: automattic-individual-subscriber-stats-api
- baseURL: https://public-api.wordpress.com/rest/v1.1
  baseurl_source: declared
  description: The insights API from Automattic — 2 operation(s) for insights.
  name: Automattic Insights API
  phrasing_intents:
  - id: getInsights
    intent: List the stats and metrics I can access
    question: Which stats and metrics can I see across my sites?
  - id: getInsightsBySlug
    intent: Get raw data for one insight graph
    question: How do I get the raw data behind a specific insight graph?
  phrasing_ops: 2
  slug: automattic-insights-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The instagram API from Automattic — 3 operation(s) for instagram.
  name: Automattic Instagram API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteInstagrambyTokenId
    intent: Get an Instagram connection
    question: Is my site connected to Instagram?
  - id: deleteWpcomV2SitesbyWpcomSiteInstagrambyTokenId
    intent: Disconnect Instagram
    question: How do I disconnect Instagram from my site?
  - id: getWpcomV2SitesbyWpcomSiteInstagrambyTokenIdCheckLegacy
    intent: Check an Instagram connection for legacy
    question: Is my Instagram connection using the older legacy setup?
  - id: getWpcomV2SitesbyWpcomSiteInstagrambyTokenIdCheckToken
    intent: Verify an Instagram connection token
    question: Is my Instagram connection token still valid?
  phrasing_ops: 4
  slug: automattic-instagram-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The instagram-gallery API from Automattic — 3 operation(s) for instagram-gallery.
  name: Automattic Instagram Gallery API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteInstagramGalleryConnectUrl
    intent: Get an Instagram connection URL
    question: How do I connect an Instagram account to my site?
  - id: getWpcomV2SitesbyWpcomSiteInstagramGalleryConnections
    intent: List Instagram connections
    question: Which Instagram accounts are connected to my site?
  - id: getWpcomV2SitesbyWpcomSiteInstagramGalleryGallery
    intent: Pull Instagram posts into the gallery
    question: How do I pull Instagram posts into my site's gallery?
  phrasing_ops: 3
  slug: automattic-instagram-gallery-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The introductory-offers API from Automattic — 1 operation(s) for introductory-offers.
  name: Automattic Introductory Offers API
  phrasing_intents:
  - id: getWpcomV2IntroductoryOffers
    intent: List introductory offers
    question: What introductory offers are available for a product?
  phrasing_ops: 1
  slug: automattic-introductory-offers-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The invites API from Automattic — 7 operation(s) for invites.
  name: Automattic Invites API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteInvitesAreUsersInvited
    intent: Check whether users are already invited to a site
    question: Are these users already invited to my site?
  - id: postWpcomV2SitesbyWpcomSiteInvitesDelete
    intent: Revoke invites by ID
    question: How do I revoke invites I sent by mistake?
  - id: getWpcomV2SitesbyWpcomSiteInvitesIsInvited
    intent: Check whether an email is invited to a site
    question: Has a particular email address been invited to my site?
  - id: postWpcomV2SitesbyWpcomSiteInvitesLinksDisable
    intent: Disable a site's invite links
    question: How do I turn off the invite links on a site?
  - id: postWpcomV2SitesbyWpcomSiteInvitesLinksGenerate
    intent: Generate a new invite link for a role
    question: How do I create a fresh invite link for my site?
  - id: postWpcomV2SitesbyWpcomSiteInvitesNew
    intent: Invite new people to a site
    question: How do I invite new people to my site?
  - id: postWpcomV2SitesbyWpcomSiteInvitesResend
    intent: Resend an existing invite
    question: How do I resend an invite that never got opened?
  phrasing_ops: 7
  slug: automattic-invites-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The ip-to-geo API from Automattic — 1 operation(s) for ip-to-geo.
  name: Automattic Ip To Geo API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteIpToGeobyIpAddress
    intent: Geolocate an IP address on a site
    question: Where is a visitor's IP address located on my site?
  phrasing_ops: 1
  slug: automattic-ip-to-geo-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-about API from Automattic — 1 operation(s) for jetpack-about.
  name: Automattic Jetpack About API
  phrasing_intents:
  - id: getWpcomV2JetpackAbout
    intent: Get Jetpack plugin version and details
    question: Which version of Jetpack is my site running?
  phrasing_ops: 1
  slug: automattic-jetpack-about-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-active-connected-plugins API from Automattic — 1 operation(s) for jetpack-active-connected-plugins.
  name: Automattic Jetpack Active Connected Plugins API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteJetpackActiveConnectedPlugins
    intent: Create a site's active connected plugins
    question: Can I set the connected plugins on a site for the first time?
  - id: putWpcomV2SitesbyWpcomSiteJetpackActiveConnectedPlugins
    intent: Replace a site's active connected plugins
    question: How do I overwrite the active connected plugins on a Jetpack site?
  - id: patchWpcomV2SitesbyWpcomSiteJetpackActiveConnectedPlugins
    intent: Update a site's active connected plugins
    question: How do I add or remove connected plugins on a site?
  phrasing_ops: 3
  slug: automattic-jetpack-active-connected-plugins-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-agency API from Automattic — 8 operation(s) for jetpack-agency.
  name: Automattic Jetpack Agency API
  phrasing_intents:
  - id: postWpcomV2JetpackAgencyContacts
    intent: Add a contact to the agency
    question: How do I add a new email contact to my Jetpack agency?
  - id: getWpcomV2JetpackAgencyContacts
    intent: List Jetpack agency contacts
    question: Which email addresses are on file for my Jetpack agency?
  - id: postWpcomV2JetpackAgencyContactsResendVerification
    intent: Resend a contact verification email
    question: How do I resend the verification email for a contact?
  - id: postWpcomV2JetpackAgencyContactsVerify
    intent: Verify a contact with a code
    question: How do I confirm a contact's email address with a verification code?
  - id: getWpcomV2JetpackAgencyProvisioningSites
    intent: List sites waiting to be provisioned
    question: Which sites are still waiting to be provisioned for my agency?
  - id: getWpcomV2JetpackAgencySites
    intent: List sites managed by the agency
    question: Which sites does my Jetpack agency manage?
  - id: postWpcomV2JetpackAgencySitesBoostScores
    intent: Boost scores for managed sites
    question: How do I boost the scores of several managed sites at once?
  - id: postWpcomV2JetpackAgencySitesFavorite
    intent: Favorite a managed site
    question: How do I mark a managed site as a favorite?
  phrasing_ops: 10
  slug: automattic-jetpack-agency-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-ai API from Automattic — 6 operation(s) for jetpack-ai.
  name: Automattic Jetpack AI API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteJetpackAiAiAssistantFeature
    intent: Check whether the AI assistant feature is enabled
    question: Is the AI assistant feature turned on for my site?
  - id: getWpcomV2SitesbyWpcomSiteJetpackAiBloggingPrompts
    intent: List AI blogging prompts
    question: What AI writing prompts are available for blog posts?
  - id: postWpcomV2SitesbyWpcomSiteJetpackAiCompletions
    intent: Generate an AI blog post
    question: How do I get Jetpack AI to write a blog post from a prompt?
  - id: postWpcomV2SitesbyWpcomSiteJetpackAiGuidelinesBannerDismissed
    intent: Dismiss the AI guidelines banner (POST)
    question: Is there a POST method to dismiss the AI guidelines banner?
  - id: putWpcomV2SitesbyWpcomSiteJetpackAiGuidelinesBannerDismissed
    intent: Mark the AI guidelines banner dismissed
    question: How do I clear the AI guidelines banner on my site?
  - id: patchWpcomV2SitesbyWpcomSiteJetpackAiGuidelinesBannerDismissed
    intent: Patch the AI guidelines banner dismissed flag
    question: Can I patch the AI guidelines banner dismissed flag?
  - id: postWpcomV2SitesbyWpcomSiteJetpackAiImagesGenerations
    intent: Generate an AI image from a prompt
    question: How do I generate an image with AI from a prompt?
  - id: postWpcomV2SitesbyWpcomSiteJetpackAiSuggestGuidelines
    intent: Suggest AI writing guidelines for categories
    question: How do I get AI writing guidelines tailored to my blog's categories?
  phrasing_ops: 8
  slug: automattic-jetpack-ai-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-ai-image API from Automattic — 1 operation(s) for jetpack-ai-image.
  name: Automattic Jetpack AI Image API
  phrasing_intents:
  - id: getWpcomV2JetpackAiImage
    intent: Get an AI-generated image
    question: Can I fetch an image generated by OpenAI through the Jetpack AI endpoint?
  - id: postWpcomV2JetpackAiImage
    intent: Generate an AI image
    question: How do I generate an image with a text prompt?
  - id: putWpcomV2JetpackAiImage
    intent: Replace an AI image
    question: Can I overwrite an existing AI-generated image?
  - id: patchWpcomV2JetpackAiImage
    intent: Update an AI image
    question: Can I change an existing AI image without regenerating it?
  phrasing_ops: 4
  slug: automattic-jetpack-ai-image-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-ai-query API from Automattic — 1 operation(s) for jetpack-ai-query.
  name: Automattic Jetpack AI Query API
  phrasing_intents:
  - id: getWpcomV2JetpackAiQuery
    intent: Ask an AI question over GET
    question: Can I send a Jetpack AI prompt as a GET request?
  - id: postWpcomV2JetpackAiQuery
    intent: Ask an AI question over POST
    question: Can I send a Jetpack AI prompt as a POST request?
  - id: putWpcomV2JetpackAiQuery
    intent: Ask an AI question over PUT
    question: Can I send a Jetpack AI prompt as a PUT request?
  - id: patchWpcomV2JetpackAiQuery
    intent: Ask an AI question over PATCH
    question: Can I send a Jetpack AI prompt as a PATCH request?
  phrasing_ops: 4
  slug: automattic-jetpack-ai-query-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-ai-transcription API from Automattic — 1 operation(s) for jetpack-ai-transcription.
  name: Automattic Jetpack AI Transcription API
  phrasing_intents:
  - id: postWpcomV2JetpackAiTranscription
    intent: Submit audio for transcription
    question: Can I upload an audio file to be turned into text?
  - id: putWpcomV2JetpackAiTranscription
    intent: Transcribe an audio file to text
    question: How do I send an audio file to be transcribed into a message?
  - id: patchWpcomV2JetpackAiTranscription
    intent: Update an existing transcription request
    question: Can I change an audio file that's already been submitted for transcription?
  phrasing_ops: 3
  slug: automattic-jetpack-ai-transcription-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack API from Automattic — 2 operation(s) for jetpack.
  name: Automattic Jetpack API
  phrasing_intents:
  - id: getWpcomV2JetpackStripeConfiguration
    intent: Get Jetpack Stripe configuration
    question: How do I get the Stripe configuration Jetpack uses for payments?
  - id: getWpcomV2JetpackSupportUserChatToken
    intent: Get a chat token for support
    question: How do I get a chat token to contact Jetpack support?
  phrasing_ops: 2
  slug: automattic-jetpack-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-boost API from Automattic — 13 operation(s) for jetpack-boost.
  name: Automattic Jetpack Boost API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteJetpackBoostCloudCss
    intent: Generate a site's cloud CSS
    question: How do I generate the cloud CSS for my site's Jetpack Boost optimization?
  - id: postWpcomV2SitesbyWpcomSiteJetpackBoostCloudCssUpdate
    intent: Update a site's cloud CSS
    question: How do I refresh the cloud CSS on a site I already generated?
  - id: getWpcomV2SitesbyWpcomSiteJetpackBoostFeatures
    intent: List Jetpack Boost features
    question: Which Jetpack Boost features are enabled on my site?
  - id: postWpcomV2SitesbyWpcomSiteJetpackBoostLcp
    intent: Measure a site's LCP
    question: How do I measure the Largest Contentful Paint of my site?
  - id: postWpcomV2SitesbyWpcomSiteJetpackBoostLcpUpdate
    intent: Update a site's LCP test
    question: How do I re-run the Largest Contentful Paint test on a site?
  - id: postWpcomV2SitesbyWpcomSiteJetpackBoostSpeedScores
    intent: Submit a site speed test
    question: How do I submit a URL for a site speed test?
  - id: getWpcomV2SitesbyWpcomSiteJetpackBoostSpeedScoresHistory
    intent: Get a site's speed test history
    question: What has my site's speed test history looked like over time?
  - id: postWpcomV2SitesbyWpcomSiteJetpackBoostSpeedScoresUpdate
    intent: Report a post-boost speed score
    question: How do I send a site speed score back to Jetpack Boost after running a test?
  phrasing_ops: 16
  slug: automattic-jetpack-boost-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-boost-proxy API from Automattic — 4 operation(s) for jetpack-boost-proxy.
  name: Automattic Jetpack Boost Proxy API
  phrasing_intents:
  - id: getWpcomV2JetpackBoostProxyHealthCheck
    intent: Check the Boost proxy health
    question: Is the Jetpack Boost proxy up?
  - id: getWpcomV2JetpackBoostProxyHealthCheckAuth
    intent: Check the Boost preview service health
    question: Is the Jetpack Boost preview service up?
  - id: getWpcomV2JetpackBoostProxyServicePayload
    intent: Get a service payload for Boost
    question: How do I fetch the rendered output of a service like PageSpeed insights for a page?
  - id: postWpcomV2JetpackBoostProxybyVersionMetrics
    intent: Send Boost performance metrics
    question: How do I send screenshot and performance metrics from the Boost proxy?
  phrasing_ops: 4
  slug: automattic-jetpack-boost-proxy-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-clone-settings API from Automattic — 1 operation(s) for jetpack-clone-settings.
  name: Automattic Jetpack Clone Settings API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteJetpackCloneSettings
    intent: Clone Jetpack settings to another site
    question: How do I copy my Jetpack settings to a different WordPress.com site?
  phrasing_ops: 1
  slug: automattic-jetpack-clone-settings-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-connect API from Automattic — 1 operation(s) for jetpack-connect.
  name: Automattic Jetpack Connect API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteJetpackConnectIsUserConnected
    intent: Check whether the user is connected to Jetpack
    question: Is the current user connected to Jetpack on my site?
  phrasing_ops: 1
  slug: automattic-jetpack-connect-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-connection-health API from Automattic — 1 operation(s) for jetpack-connection-health.
  name: Automattic Jetpack Connection Health API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteJetpackConnectionHealth
    intent: Check a site's Jetpack connection health
    question: Is my Jetpack site connected to WordPress.com?
  phrasing_ops: 1
  slug: automattic-jetpack-connection-health-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-forms API from Automattic — 8 operation(s) for jetpack-forms.
  name: Automattic Jetpack Forms API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteJetpackForms
    intent: List Jetpack forms on a site
    question: Which contact forms have been created on my WordPress.com site?
  - id: postWpV2SitesbyWpcomSiteJetpackForms
    intent: Create a Jetpack form
    question: How do I create a new contact form with Jetpack?
  - id: getWpV2SitesbyWpcomSiteJetpackFormsStatusCounts
    intent: Count Jetpack forms by status
    question: How many Jetpack forms are draft, published or trash on my site?
  - id: getWpV2SitesbyWpcomSiteJetpackFormsbyId
    intent: Get a Jetpack form
    question: Can I view the details of one contact form?
  - id: postWpV2SitesbyWpcomSiteJetpackFormsbyId
    intent: Submit a Jetpack form
    question: How do I submit a contact form on my site?
  - id: putWpV2SitesbyWpcomSiteJetpackFormsbyId
    intent: Replace a Jetpack form
    question: How do I overwrite a contact form with new content?
  - id: patchWpV2SitesbyWpcomSiteJetpackFormsbyId
    intent: Update a Jetpack form
    question: How do I change the title of an existing contact form?
  - id: deleteWpV2SitesbyWpcomSiteJetpackFormsbyId
    intent: Delete a Jetpack form
    question: How do I delete a contact form?
  phrasing_ops: 15
  slug: automattic-jetpack-forms-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-global-styles API from Automattic — 1 operation(s) for jetpack-global-styles.
  name: Automattic Jetpack Global Styles API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteJetpackGlobalStyles
    intent: Get a site's global styles
    question: What global styles are set on my site?
  - id: postWpV2SitesbyWpcomSiteJetpackGlobalStyles
    intent: Set a site's global styles
    question: How do I change the global style settings of my site?
  phrasing_ops: 2
  slug: automattic-jetpack-global-styles-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-golden-token API from Automattic — 2 operation(s) for jetpack-golden-token.
  name: Automattic Jetpack Golden Token API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteJetpackGoldenTokenActivate
    intent: Activate a Jetpack golden token
    question: How do I activate a golden token on a Jetpack site?
  - id: getWpcomV2SitesbyWpcomSiteJetpackGoldenTokenGet
    intent: Get a Jetpack golden token
    question: What is the golden token for a Jetpack site?
  phrasing_ops: 2
  slug: automattic-jetpack-golden-token-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-licensing API from Automattic — 24 operation(s) for jetpack-licensing.
  name: Automattic Jetpack Licensing API
  phrasing_intents:
  - id: getWpcomV2JetpackLicensingDevLicenses
    intent: List development licenses
    question: Which development licenses do I have?
  - id: getWpcomV2JetpackLicensingJetpackCrmLicense
    intent: Get a Jetpack CRM license
    question: What does my Jetpack CRM license key give me?
  - id: getWpcomV2JetpackLicensingLicense
    intent: Look up a Jetpack license key
    question: Is a particular Jetpack license key still valid?
  - id: postWpcomV2JetpackLicensingLicense
    intent: Buy a Jetpack license
    question: How do I buy a new Jetpack license for a product?
  - id: deleteWpcomV2JetpackLicensingLicense
    intent: Cancel a Jetpack license
    question: How do I cancel a Jetpack license?
  - id: getWpcomV2JetpackLicensingLicensebyLicenseKeyChildren
    intent: List sites a license covers
    question: Which sites is a given license attached to?
  - id: getWpcomV2JetpackLicensingLicensebyLicenseKeyDownload
    intent: Download a license
    question: How do I download a license file?
  - id: postWpcomV2JetpackLicensingLicensebyLicenseKeySite
    intent: Attach a site to a license
    question: How do I attach a site to an existing license?
  phrasing_ops: 31
  slug: automattic-jetpack-licensing-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-manage API from Automattic — 2 operation(s) for jetpack-manage.
  name: Automattic Jetpack Manage API
  phrasing_intents:
  - id: postWpcomV2JetpackManageSite
    intent: Manage a Jetpack site
    question: How do I manage a Jetpack site through the API?
  - id: postWpcomV2JetpackManageUserFeedback
    intent: Submit user feedback about Jetpack
    question: How do I send feedback about the Jetpack plugin?
  phrasing_ops: 2
  slug: automattic-jetpack-manage-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-marketing API from Automattic — 2 operation(s) for jetpack-marketing.
  name: Automattic Jetpack Marketing API
  phrasing_intents:
  - id: getWpcomV2JetpackMarketingJetpackMenu
    intent: Get the Jetpack marketing menu
    question: What does the Jetpack marketing menu contain?
  - id: getWpcomV2JetpackMarketingSaleCoupon
    intent: Get the current sale coupon
    question: What sale coupon is currently active?
  phrasing_ops: 2
  slug: automattic-jetpack-marketing-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-monitor-incidents API from Automattic — 1 operation(s) for jetpack-monitor-incidents.
  name: Automattic Jetpack Monitor Incidents API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteJetpackMonitorIncidents
    intent: List Jetpack Monitor incidents
    question: Has my site's uptime monitor reported any incidents?
  phrasing_ops: 1
  slug: automattic-jetpack-monitor-incidents-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-monitor-settings API from Automattic — 2 operation(s) for jetpack-monitor-settings.
  name: Automattic Jetpack Monitor Settings API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteJetpackMonitorSettings
    intent: Get a site's Jetpack Monitor settings
    question: Which contacts and notification settings does Jetpack Monitor use for my site?
  - id: postWpcomV2SitesbyWpcomSiteJetpackMonitorSettings
    intent: Update a site's Jetpack Monitor settings
    question: How do I change who Jetpack Monitor notifies by email or SMS?
  - id: postWpcomV2SitesbyWpcomSiteJetpackMonitorSettingsVerifyContactMethod
    intent: Verify a Jetpack Monitor contact
    question: How do I confirm a phone number Jetpack Monitor should text?
  phrasing_ops: 3
  slug: automattic-jetpack-monitor-settings-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-monitor-status API from Automattic — 1 operation(s) for jetpack-monitor-status.
  name: Automattic Jetpack Monitor Status API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteJetpackMonitorStatus
    intent: Get a site's Jetpack monitor status
    question: Is Jetpack monitoring enabled on my site?
  phrasing_ops: 1
  slug: automattic-jetpack-monitor-status-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-monitor-uptime API from Automattic — 1 operation(s) for jetpack-monitor-uptime.
  name: Automattic Jetpack Monitor Uptime API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteJetpackMonitorUptime
    intent: Get uptime for a monitored site
    question: Has my site been down recently?
  phrasing_ops: 1
  slug: automattic-jetpack-monitor-uptime-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-openai-query API from Automattic — 1 operation(s) for jetpack-openai-query.
  name: Automattic Jetpack Openai Query API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteJetpackOpenaiQueryJwt
    intent: Get a JWT for OpenAI queries on a site
    question: How do I get a short-lived token to run OpenAI queries on my site?
  phrasing_ops: 1
  slug: automattic-jetpack-openai-query-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-package-versions API from Automattic — 1 operation(s) for jetpack-package-versions.
  name: Automattic Jetpack Package Versions API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteJetpackPackageVersions
    intent: Report installed Jetpack package versions
    question: How do I tell WordPress.com what versions of my Jetpack packages are installed?
  - id: putWpcomV2SitesbyWpcomSiteJetpackPackageVersions
    intent: Set Jetpack package versions for a site
    question: How do I pin every Jetpack package on my site to specific versions?
  - id: patchWpcomV2SitesbyWpcomSiteJetpackPackageVersions
    intent: Patch Jetpack package versions for a site
    question: How do I bump just one Jetpack package version on a site?
  phrasing_ops: 3
  slug: automattic-jetpack-package-versions-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-partner API from Automattic — 4 operation(s) for jetpack-partner.
  name: Automattic Jetpack Partner API
  phrasing_intents:
  - id: getWpcomV2JetpackPartnerCouponV1Coupon
    intent: Look up a partner coupon
    question: Is a particular Jetpack partner coupon code still valid?
  - id: postWpcomV2JetpackPartnerCouponV1Coupon
    intent: Create one partner coupon
    question: How do I generate a single Jetpack partner coupon?
  - id: deleteWpcomV2JetpackPartnerCouponV1Coupon
    intent: Delete a partner coupon
    question: Can I remove a Jetpack partner coupon I no longer need?
  - id: postWpcomV2JetpackPartnerCouponV1Coupons
    intent: Create several partner coupons
    question: How do I generate a batch of Jetpack partner coupons?
  - id: getWpcomV2JetpackPartnerCouponV1Coupons
    intent: Look up several partner coupons
    question: Can I check the validity of several partner coupons at once?
  - id: getWpcomV2JetpackPartnerCouponV1Presets
    intent: List partner coupon presets
    question: What coupon presets are available for Jetpack partners?
  - id: getWpcomV2SitesbyWpcomSiteJetpackPartnerCouponV1SiteCoupon
    intent: Check a partner coupon on a site
    question: Has a specific Jetpack partner coupon been applied to a site?
  phrasing_ops: 7
  slug: automattic-jetpack-partner-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-partners API from Automattic — 14 operation(s) for jetpack-partners.
  name: Automattic Jetpack Partners API
  phrasing_intents:
  - id: getWpcomV2JetpackPartners
    intent: List Jetpack partner keys
    question: Which partner keys are registered with Jetpack?
  - id: postWpcomV2JetpackPartners
    intent: Create a Jetpack partner key
    question: How do I add a new partner key to Jetpack?
  - id: putWpcomV2JetpackPartners
    intent: Replace all Jetpack partner keys
    question: How do I overwrite every Jetpack partner key at once?
  - id: patchWpcomV2JetpackPartners
    intent: Update Jetpack partner keys
    question: Can I partially update the Jetpack partner key list?
  - id: getWpcomV2JetpackPartnersActivations
    intent: List Jetpack partner key activations
    question: Which sites have activated a Jetpack partner key?
  - id: getWpcomV2JetpackPartnersCapabilities
    intent: List Jetpack partner capabilities
    question: What capabilities do Jetpack partners have?
  - id: getWpcomV2JetpackPartnersbyPartnerId
    intent: Get a Jetpack partner
    question: What details are stored for one Jetpack partner?
  - id: postWpcomV2JetpackPartnersbyPartnerIdKey
    intent: Issue a license key for a partner
    question: How does a partner get a license key for their products?
  phrasing_ops: 26
  slug: automattic-jetpack-partners-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-pinghub API from Automattic — 1 operation(s) for jetpack-pinghub.
  name: Automattic Jetpack Pinghub API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteJetpackPinghubJwtSign
    intent: Sign a JWT for PingHub
    question: How do I get a signed JWT for PingHub?
  phrasing_ops: 1
  slug: automattic-jetpack-pinghub-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-product-data API from Automattic — 1 operation(s) for jetpack-product-data.
  name: Automattic Jetpack Product Data API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteJetpackProductData
    intent: Get Jetpack product data for a site
    question: Which Jetpack products are active on my site?
  phrasing_ops: 1
  slug: automattic-jetpack-product-data-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-protect-global-stats API from Automattic — 1 operation(s) for jetpack-protect-global-stats.
  name: Automattic Jetpack Protect Global Stats API
  phrasing_intents:
  - id: getWpcomV2JetpackProtectGlobalStats
    intent: Get Jetpack Protect global stats
    question: How many sites does Jetpack Protect defend worldwide?
  phrasing_ops: 1
  slug: automattic-jetpack-protect-global-stats-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-protect-send-verification-code API from Automattic — 1 operation(s) for jetpack-protect-send-verification-code.
  name: Automattic Jetpack Protect Send Verification Code API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteJetpackProtectSendVerificationCode
    intent: Send a Jetpack Protect verification code
    question: How do I send a Jetpack Protect verification code to a site?
  phrasing_ops: 1
  slug: automattic-jetpack-protect-send-verification-code-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-protect-status API from Automattic — 1 operation(s) for jetpack-protect-status.
  name: Automattic Jetpack Protect Status API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteJetpackProtectStatus
    intent: Check a site's Jetpack Protect status
    question: Is Jetpack Protect enabled on my site?
  phrasing_ops: 1
  slug: automattic-jetpack-protect-status-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-protect-weak-password API from Automattic — 1 operation(s) for jetpack-protect-weak-password.
  name: Automattic Jetpack Protect Weak Password API
  phrasing_intents:
  - id: getWpcomV2JetpackProtectWeakPasswordbyHashPrefix
    intent: Check whether a password hash prefix is weak
    question: Is a given password hash prefix on the weak password list?
  phrasing_ops: 1
  slug: automattic-jetpack-protect-weak-password-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-recommendations API from Automattic — 4 operation(s) for jetpack-recommendations.
  name: Automattic Jetpack Recommendations API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteJetpackRecommendationsEvaluation
    intent: Evaluate a site for Jetpack recommendations
    question: Which Jetpack recommendations does WordPress.com suggest for my site?
  - id: getWpcomV2SitesbyWpcomSiteJetpackRecommendationsProductSuggestions
    intent: Get product suggestions for a site
    question: What product suggestions does Jetpack give for my site?
  - id: getWpcomV2SitesbyWpcomSiteJetpackRecommendationsSiteRegisteredDate
    intent: Get a site's registered date
    question: When was my site registered?
  - id: getWpcomV2SitesbyWpcomSiteJetpackRecommendationsUpsell
    intent: Get Jetpack upsell recommendations for a site
    question: What Jetpack upsell recommendations does my site have?
  phrasing_ops: 4
  slug: automattic-jetpack-recommendations-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-refresh-blog-token API from Automattic — 1 operation(s) for jetpack-refresh-blog-token.
  name: Automattic Jetpack Refresh Blog Token API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteJetpackRefreshBlogToken
    intent: Refresh a Jetpack blog token
    question: How do I get a new blog token for a Jetpack site?
  phrasing_ops: 1
  slug: automattic-jetpack-refresh-blog-token-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-remote-connect-user API from Automattic — 1 operation(s) for jetpack-remote-connect-user.
  name: Automattic Jetpack Remote Connect User API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteJetpackRemoteConnectUser
    intent: Connect a remote user to a site
    question: How do I link a user from my external service to a WordPress.com site?
  phrasing_ops: 1
  slug: automattic-jetpack-remote-connect-user-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-report-error API from Automattic — 1 operation(s) for jetpack-report-error.
  name: Automattic Jetpack Report Error API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteJetpackReportError
    intent: Report a Jetpack error
    question: How do I report a Jetpack error from my site?
  phrasing_ops: 1
  slug: automattic-jetpack-report-error-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-search API from Automattic — 6 operation(s) for jetpack-search.
  name: Automattic Jetpack Search API
  phrasing_intents:
  - id: getWpcomV2JetpackSearchPricing
    intent: Estimate Jetpack Search pricing
    question: How much would Jetpack Search cost for my site?
  - id: getWpcomV2SitesbyWpcomSiteJetpackSearchAiRank
    intent: Rate an AI search result
    question: Can I rate an AI search result on my site?
  - id: getWpcomV2SitesbyWpcomSiteJetpackSearchAiSearch
    intent: Ask an AI search question on a site
    question: Can I ask my site a question and get an AI answer?
  - id: getWpcomV2SitesbyWpcomSiteJetpackSearchPlan
    intent: Get a site's Jetpack Search plan
    question: Which Jetpack Search plan is my site on?
  - id: getWpcomV2SitesbyWpcomSiteJetpackSearchQueuePostCount
    intent: Count posts waiting in the search queue
    question: How many posts are still waiting to be indexed by Jetpack Search?
  - id: getWpcomV2SitesbyWpcomSiteJetpackSearchStats
    intent: Get Jetpack Search stats for a site
    question: How is Jetpack Search performing on my site?
  phrasing_ops: 6
  slug: automattic-jetpack-search-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-social API from Automattic — 2 operation(s) for jetpack-social.
  name: Automattic Jetpack Social API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteJetpackSocial
    intent: Get a site's Jetpack Social settings
    question: What social sharing settings does a Jetpack site have?
  - id: postWpcomV2SitesbyWpcomSiteJetpackSocialGenerateImageToken
    intent: Generate a social image token
    question: How do I generate a social image token for a Jetpack site?
  phrasing_ops: 2
  slug: automattic-jetpack-social-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-start-webhooks API from Automattic — 1 operation(s) for jetpack-start-webhooks.
  name: Automattic Jetpack Start Webhooks API
  phrasing_intents:
  - id: postWpcomV2JetpackStartWebhooksStripe
    intent: Start Stripe webhooks for Jetpack
    question: How do I turn on Stripe webhooks for my Jetpack site?
  phrasing_ops: 1
  slug: automattic-jetpack-start-webhooks-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-stats API from Automattic — 2 operation(s) for jetpack-stats.
  name: Automattic Jetpack Stats API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteJetpackStatsUsage
    intent: Get Jetpack stats usage for a site
    question: How do I see Jetpack stats usage for a site?
  - id: postWpcomV2SitesbyWpcomSiteJetpackStatsUserFeedback
    intent: Send user feedback about Jetpack stats
    question: How do I send feedback about the Jetpack stats dashboard?
  phrasing_ops: 2
  slug: automattic-jetpack-stats-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-stats-dashboard API from Automattic — 3 operation(s) for jetpack-stats-dashboard.
  name: Automattic Jetpack Stats Dashboard API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteJetpackStatsDashboardModuleSettings
    intent: Create a site's stats dashboard module settings
    question: Can I set stats dashboard module settings for a site that has none?
  - id: putWpcomV2SitesbyWpcomSiteJetpackStatsDashboardModuleSettings
    intent: Replace a site's stats dashboard module settings
    question: How do I reset the stats dashboard module settings for a site?
  - id: patchWpcomV2SitesbyWpcomSiteJetpackStatsDashboardModuleSettings
    intent: Update a site's stats dashboard module settings
    question: Can I turn a single stats module on or off for a site?
  - id: getWpcomV2SitesbyWpcomSiteJetpackStatsDashboardModuleSettings
    intent: Get a site's stats dashboard module settings
    question: Which modules are enabled on my stats dashboard?
  - id: postWpcomV2SitesbyWpcomSiteJetpackStatsDashboardModules
    intent: Create a site's stats dashboard modules
    question: Can I set stats dashboard modules for a site that has none?
  - id: putWpcomV2SitesbyWpcomSiteJetpackStatsDashboardModules
    intent: Replace all stats dashboard modules on a site
    question: How do I replace the whole set of Jetpack Stats dashboard modules for my site in a single PUT?
  - id: patchWpcomV2SitesbyWpcomSiteJetpackStatsDashboardModules
    intent: Change the stats dashboard module settings
    question: Can I switch off just one stats dashboard module without touching the others?
  - id: getWpcomV2SitesbyWpcomSiteJetpackStatsDashboardModules
    intent: List a site's stats dashboard modules
    question: Which stats dashboard modules exist for a site?
  phrasing_ops: 12
  slug: automattic-jetpack-stats-dashboard-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-sync-actions API from Automattic — 1 operation(s) for jetpack-sync-actions.
  name: Automattic Jetpack Sync Actions API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteJetpackSyncActions
    intent: Send sync actions for a queue
    question: How do I send the actions a sync queue processed?
  - id: putWpcomV2SitesbyWpcomSiteJetpackSyncActions
    intent: Report sync actions for a queue
    question: How do I report the actions a sync queue processed?
  - id: patchWpcomV2SitesbyWpcomSiteJetpackSyncActions
    intent: Update sync actions for a queue
    question: How do I update the sync actions a queue processed?
  phrasing_ops: 3
  slug: automattic-jetpack-sync-actions-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-token-health API from Automattic — 3 operation(s) for jetpack-token-health.
  name: Automattic Jetpack Token Health API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteJetpackTokenHealth
    intent: Check a site's Jetpack blog and user token health
    question: Are my site's Jetpack blog and user tokens still valid?
  - id: getWpcomV2SitesbyWpcomSiteJetpackTokenHealthBlog
    intent: Check a site's Jetpack blog token health
    question: Is the blog token for my site still valid?
  - id: getWpcomV2SitesbyWpcomSiteJetpackTokenHealthUser
    intent: Check a site's Jetpack user token health
    question: Is the user token for my site still valid?
  phrasing_ops: 3
  slug: automattic-jetpack-token-health-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-user-attributes API from Automattic — 1 operation(s) for jetpack-user-attributes.
  name: Automattic Jetpack User Attributes API
  phrasing_intents:
  - id: getWpcomV2JetpackUserAttributes
    intent: Get Jetpack user attributes
    question: How do I fetch specific Jetpack user attributes?
  phrasing_ops: 1
  slug: automattic-jetpack-user-attributes-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-user-tracking API from Automattic — 1 operation(s) for jetpack-user-tracking.
  name: Automattic Jetpack User Tracking API
  phrasing_intents:
  - id: getWpcomV2JetpackUserTracking
    intent: Get the user's Jetpack tracking setting
    question: Is the user opted out of Jetpack tracking?
  - id: postWpcomV2JetpackUserTracking
    intent: Create the user's Jetpack tracking setting
    question: Can I create a new tracking preference for the current user?
  - id: putWpcomV2JetpackUserTracking
    intent: Set the user's Jetpack tracking setting
    question: How do I opt a user out of Jetpack tracking?
  - id: patchWpcomV2JetpackUserTracking
    intent: Update the user's Jetpack tracking setting
    question: Can I change just the tracking preference of the current user?
  phrasing_ops: 4
  slug: automattic-jetpack-user-tracking-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jetpack-wpcom-user-data API from Automattic — 1 operation(s) for jetpack-wpcom-user-data.
  name: Automattic Jetpack Wpcom User Data API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteJetpackWpcomUserData
    intent: Get Jetpack user data for a site
    question: How do I read the user data Jetpack stores for a site?
  phrasing_ops: 1
  slug: automattic-jetpack-wpcom-user-data-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jitm API from Automattic — 1 operation(s) for jitm.
  name: Automattic Jitm API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteJitmbyMessagePath
    intent: Read a Just-in-Time Message
    question: What does a Just-in-Time Message say?
  phrasing_ops: 1
  slug: automattic-jitm-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jp_pay_order API from Automattic — 4 operation(s) for jp_pay_order.
  name: Automattic Jp Pay Order API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteJpPayOrder
    intent: List Japanese payment orders on a site
    question: Which Japanese payment orders have been placed on my site?
  - id: postWpV2SitesbyWpcomSiteJpPayOrder
    intent: Create a Japanese payment order
    question: How do I create a Japanese payment order for a customer on my site?
  - id: getWpV2SitesbyWpcomSiteJpPayOrderbyId
    intent: Get a Japanese payment order
    question: What are the details of one Japanese payment order on my site?
  - id: postWpV2SitesbyWpcomSiteJpPayOrderbyId
    intent: Update a Japanese Pay order
    question: How do I change the status of a Japanese Pay order?
  - id: putWpV2SitesbyWpcomSiteJpPayOrderbyId
    intent: Replace a Japanese payment order
    question: How do I overwrite a Japanese payment order's full content?
  - id: patchWpV2SitesbyWpcomSiteJpPayOrderbyId
    intent: Update a Japanese payment order
    question: How do I change the status of a Japanese payment order?
  - id: deleteWpV2SitesbyWpcomSiteJpPayOrderbyId
    intent: Delete a Japanese payment order
    question: How do I delete a Japanese payment order from my site?
  - id: getWpV2SitesbyWpcomSiteJpPayOrderbyIdAutosaves
    intent: List autosaves of a Japanese payment order
    question: What autosaves exist for a Japanese payment order on my site?
  phrasing_ops: 10
  slug: automattic-jp-pay-order-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jp_pay_product API from Automattic — 4 operation(s) for jp_pay_product.
  name: Automattic Jp Pay Product API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteJpPayProduct
    intent: List a site's Japanese pay products
    question: What Japanese pay products are set up on a WordPress.com site?
  - id: postWpV2SitesbyWpcomSiteJpPayProduct
    intent: Create a Japanese pay product
    question: How do I add a new Japanese pay product to a site?
  - id: getWpV2SitesbyWpcomSiteJpPayProductbyId
    intent: Get a Japanese pay product
    question: How do I view one Japanese pay product on a site?
  - id: postWpV2SitesbyWpcomSiteJpPayProductbyId
    intent: Publish a Japanese pay product draft
    question: How do I publish a Japanese pay product draft?
  - id: putWpV2SitesbyWpcomSiteJpPayProductbyId
    intent: Replace a Japanese pay product
    question: How do I overwrite a Japanese pay product's title and price?
  - id: patchWpV2SitesbyWpcomSiteJpPayProductbyId
    intent: Update a Japanese pay product
    question: How do I change just the price of a Japanese pay product?
  - id: deleteWpV2SitesbyWpcomSiteJpPayProductbyId
    intent: Delete a Japanese pay product
    question: How do I delete a Japanese pay product from a site?
  - id: getWpV2SitesbyWpcomSiteJpPayProductbyIdAutosaves
    intent: List autosaves of a Japanese pay product
    question: Which autosaves exist for a Japanese pay product?
  phrasing_ops: 10
  slug: automattic-jp-pay-product-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The jurassic-ninja API from Automattic — 8 operation(s) for jurassic-ninja.
  name: Automattic Jurassic Ninja API
  phrasing_intents:
  - id: postWpcomV2JurassicNinjaCreateNewSiteFromZip
    intent: Create a site from a ZIP file
    question: Can I spin up a new site from a ZIP file of my theme or plugin?
  - id: postWpcomV2JurassicNinjaDelete
    intent: Delete a Jurassic Ninja site
    question: Can I delete a Jurassic Ninja site by its ID?
  - id: postWpcomV2JurassicNinjaDeleteAll
    intent: Delete every Jurassic Ninja site
    question: Is there a way to wipe out all my Jurassic Ninja sites at once?
  - id: postWpcomV2JurassicNinjaExtend
    intent: Extend a Jurassic Ninja site
    question: Can I extend the Jurassic Ninja domain for a site?
  - id: getWpcomV2JurassicNinjaList
    intent: List Jurassic Ninja sites
    question: Which Jurassic Ninja sites do I have?
  - id: getWpcomV2JurassicNinjaStatus
    intent: Check a Jurassic Ninja site's status
    question: Is my Jurassic Ninja site up and running?
  - id: postWpcomV2JurassicNinjaUpdateSiteFromZip
    intent: Update a site's ZIP file
    question: Can I send a POST to update a site's ZIP file?
  - id: putWpcomV2JurassicNinjaUpdateSiteFromZip
    intent: Replace a site's ZIP file
    question: Can I replace a site's ZIP file with a PUT request?
  phrasing_ops: 10
  slug: automattic-jurassic-ninja-api
- baseURL: https://rest.akismet.com
  baseurl_source: contract
  description: Check which sites use your API key and how many requests are being made
  name: Automattic Key Usage API
  phrasing_intents:
  - id: getKeySites
    intent: List sites using my Akismet key
    question: Which sites are using my Akismet API key?
  - id: getUsageLimit
    intent: Check my Akismet usage limit
    question: What is my Akismet API usage limit?
  phrasing_ops: 2
  slug: automattic-key-usage-api
- baseURL: https://rest.akismet.com
  baseurl_source: contract
  description: Verify Akismet API key
  name: Automattic Key Verification API
  phrasing_intents:
  - id: postVerifyKey
    intent: Verify an Akismet API key
    question: Is my Akismet API key valid?
  phrasing_ops: 1
  slug: automattic-key-verification-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The knowledge API from Automattic — 7 operation(s) for knowledge.
  name: Automattic Knowledge API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteKnowledge
    intent: List knowledge articles on a site
    question: How do I list the knowledge articles on a WordPress.com site?
  - id: postWpV2SitesbyWpcomSiteKnowledge
    intent: Create a knowledge article
    question: How do I add a new knowledge article to a site?
  - id: getWpV2SitesbyWpcomSiteKnowledgeGuidelineScopes
    intent: List knowledge guideline scopes
    question: What guideline scopes exist for a site's knowledge articles?
  - id: getWpV2SitesbyWpcomSiteKnowledgebyId
    intent: Get a knowledge article
    question: How do I read one knowledge article by ID?
  - id: postWpV2SitesbyWpcomSiteKnowledgebyId
    intent: Replace a knowledge article by ID
    question: Is there a POST method to replace a knowledge article by its ID?
  - id: putWpV2SitesbyWpcomSiteKnowledgebyId
    intent: Replace a knowledge article
    question: How do I overwrite a knowledge article's content?
  - id: patchWpV2SitesbyWpcomSiteKnowledgebyId
    intent: Update a knowledge article
    question: How do I change the status of a knowledge article?
  - id: deleteWpV2SitesbyWpcomSiteKnowledgebyId
    intent: Delete a knowledge article
    question: How do I delete a knowledge article from a site?
  phrasing_ops: 14
  slug: automattic-knowledge-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The lasagna API from Automattic — 1 operation(s) for lasagna.
  name: Automattic Lasagna API
  phrasing_intents:
  - id: postWpcomV2LasagnaJwtSign
    intent: Sign a JWT for Lasagna
    question: How do I sign a JSON Web Token for the Lasagna service?
  phrasing_ops: 1
  slug: automattic-lasagna-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The launch API from Automattic — 1 operation(s) for launch.
  name: Automattic Launch API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteLaunch
    intent: Launch a site
    question: How do I publish a site I just created?
  phrasing_ops: 1
  slug: automattic-launch-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The launch-site API from Automattic — 1 operation(s) for launch-site.
  name: Automattic Launch Site API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteLaunchSite
    intent: Launch a site on WordPress.com
    question: How do I go live with a new site on WordPress.com?
  phrasing_ops: 1
  slug: automattic-launch-site-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The launchpad API from Automattic — 2 operation(s) for launchpad.
  name: Automattic Launchpad API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteLaunchpad
    intent: Get a site's launchpad checklist
    question: What tasks does the site launchpad checklist show for my site?
  - id: postWpcomV2SitesbyWpcomSiteLaunchpad
    intent: Start a site's launchpad checklist
    question: How do I start the site launchpad checklist for a new site?
  - id: putWpcomV2SitesbyWpcomSiteLaunchpad
    intent: Save a site's launchpad checklist
    question: How do I save the launchpad checklist statuses for a site?
  - id: patchWpcomV2SitesbyWpcomSiteLaunchpad
    intent: Update a site's launchpad checklist
    question: How do I update the launchpad checklist statuses for a site?
  - id: getWpcomV2SitesbyWpcomSiteLaunchpadNavigator
    intent: Get a site's launchpad navigator
    question: Which checklist is active on my site's launchpad navigator?
  - id: postWpcomV2SitesbyWpcomSiteLaunchpadNavigator
    intent: Set a site's launch checklist
    question: How do I set the active checklist step on a WordPress.com site?
  - id: putWpcomV2SitesbyWpcomSiteLaunchpadNavigator
    intent: Set the launchpad navigator
    question: How do I set the active checklist on a site's launchpad navigator?
  - id: patchWpcomV2SitesbyWpcomSiteLaunchpadNavigator
    intent: Patch a site's launchpad navigator checklists
    question: Can I switch the active launchpad checklist and drop another one in a single request?
  phrasing_ops: 8
  slug: automattic-launchpad-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The legal API from Automattic — 1 operation(s) for legal.
  name: Automattic Legal API
  phrasing_intents:
  - id: getWpcomV2Legal
    intent: Get the legal endpoint
    question: What does the legal endpoint return?
  - id: postWpcomV2Legal
    intent: Create or submit to the legal endpoint
    question: Can I POST to the legal endpoint to submit a request?
  - id: putWpcomV2Legal
    intent: Update the legal endpoint
    question: Can I update the legal endpoint with a PUT request?
  - id: patchWpcomV2Legal
    intent: Patch the legal endpoint
    question: Can I PATCH the legal endpoint to change its state?
  phrasing_ops: 4
  slug: automattic-legal-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The liked-posts API from Automattic — 1 operation(s) for liked-posts.
  name: Automattic Liked Posts API
  phrasing_intents:
  - id: getWpcomV2LikedPosts
    intent: List posts I've liked
    question: Which posts have I liked on WordPress.com?
  phrasing_ops: 1
  slug: automattic-liked-posts-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The linear-solver API from Automattic — 8 operation(s) for linear-solver.
  name: Automattic Linear Solver API
  phrasing_intents:
  - id: getWpcomV2LinearSolverBridges
    intent: List Linear Solver bridges
    question: Which bridges are connected to the Linear Solver service?
  - id: postWpcomV2LinearSolverBridgesHeartbeat
    intent: Send a Linear Solver heartbeat
    question: How do I keep Linear Solver bridges alive?
  - id: postWpcomV2LinearSolverGithubWebhook
    intent: Create a Linear Solver GitHub webhook
    question: How do I register a new GitHub webhook with Linear Solver?
  - id: putWpcomV2LinearSolverGithubWebhook
    intent: Set the Linear Solver GitHub webhook
    question: How do I point Linear Solver at my GitHub webhook?
  - id: patchWpcomV2LinearSolverGithubWebhook
    intent: Update the Linear Solver GitHub webhook
    question: How do I change the Linear Solver GitHub webhook?
  - id: getWpcomV2LinearSolverHealth
    intent: Check Linear Solver health
    question: Is the Linear Solver service up?
  - id: postWpcomV2LinearSolverRegisterTunnel
    intent: Register a tunnel with Linear Solver
    question: How do I register a new tunnel for Linear Solver?
  - id: putWpcomV2LinearSolverRegisterTunnel
    intent: Set the Linear Solver tunnel registration
    question: How do I register a tunnel with Linear Solver?
  phrasing_ops: 15
  slug: automattic-linear-solver-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The linearmattic API from Automattic — 2 operation(s) for linearmattic.
  name: Automattic Linearmattic API
  phrasing_intents:
  - id: postWpcomV2LinearmatticWebhook
    intent: Create a Linear webhook
    question: How do I register a webhook for Linear?
  - id: putWpcomV2LinearmatticWebhook
    intent: Set the Linear webhook URL
    question: How do I point Linear's webhook to a different URL?
  - id: patchWpcomV2LinearmatticWebhook
    intent: Update the Linear webhook URL
    question: How do I change the URL of an existing Linear webhook?
  - id: postWpcomV2LinearmatticWebhookTriagebot
    intent: Create the Linear support bot webhook
    question: How do I register a new webhook for the Linear support bot?
  - id: putWpcomV2LinearmatticWebhookTriagebot
    intent: Set the Linear support bot webhook
    question: Where does Linear support send its webhook, and how do I change it?
  - id: patchWpcomV2LinearmatticWebhookTriagebot
    intent: Update the Linear support bot webhook
    question: Can I change the endpoint the Linear support bot webhook points to?
  phrasing_ops: 6
  slug: automattic-linearmattic-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The mailchimp API from Automattic — 3 operation(s) for mailchimp.
  name: Automattic Mailchimp API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteMailchimp
    intent: Get a site's Mailchimp connection
    question: Is my site connected to Mailchimp?
  - id: getWpcomV2SitesbyWpcomSiteMailchimpGroups
    intent: List Mailchimp signup groups
    question: Which Mailchimp signup groups are available for my site?
  - id: getWpcomV2SitesbyWpcomSiteMailchimpSettings
    intent: Get a site's Mailchimp settings
    question: What Mailchimp settings are configured for my site?
  phrasing_ops: 3
  slug: automattic-mailchimp-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The mailpoet API from Automattic — 1 operation(s) for mailpoet.
  name: Automattic Mailpoet API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteMailpoetAddUpgrade
    intent: Upgrade a site's MailPoet plan
    question: How do I upgrade a WordPress.com site to a higher MailPoet plan?
  phrasing_ops: 1
  slug: automattic-mailpoet-api
- baseURL: https://public-api.wordpress.com/rest/v1.1
  baseurl_source: declared
  description: The manual-payments API from Automattic — 2 operation(s) for manual-payments.
  name: Automattic Manual Payments API
  phrasing_intents:
  - id: postManualPayment
    intent: Pay a manual payment
    question: How do I record a manual payment for a customer?
  - id: getManualPaymentS
    intent: Get a manual payment
    question: How do I see the items a manual payment is for?
  phrasing_ops: 2
  slug: automattic-manual-payments-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The mapbox API from Automattic — 1 operation(s) for mapbox.
  name: Automattic Mapbox API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteMapbox
    intent: Get a site's Mapbox account
    question: Which Mapbox account is my site connected to?
  phrasing_ops: 1
  slug: automattic-mapbox-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The mapkit API from Automattic — 1 operation(s) for mapkit.
  name: Automattic Mapkit API
  phrasing_intents:
  - id: getWpcomV2Mapkit
    intent: Get the mapkit endpoint
    question: What does the mapkit endpoint return?
  phrasing_ops: 1
  slug: automattic-mapkit-api
- baseURL: https://public-api.wordpress.com/rest/v1.1
  baseurl_source: declared
  description: The marketing API from Automattic — 2 operation(s) for marketing.
  name: Automattic Marketing API
  phrasing_intents:
  - id: postMarketingSurvey
    intent: Submit a marketing survey
    question: How do I submit a marketing survey for my site?
  - id: postWpcomV2MarketingSurvey
    intent: Submit a site survey
    question: How can I submit survey responses for a site?
  phrasing_ops: 2
  slug: automattic-marketing-api
- baseURL: https://public-api.wordpress.com/rest/v1.3
  baseurl_source: contract
  description: The marketplace API from Automattic — 20 operation(s) for marketplace.
  name: Automattic Marketplace API
  phrasing_intents:
  - id: getMarketplaceSearch
    intent: Search the WordPress.com Marketplace
    question: How do I find a plugin or theme in the WordPress.com Marketplace?
  - id: getMarketplaceByProductSlugRelated
    intent: Get products related to one marketplace item
    question: What other products are recommended alongside a theme I'm considering?
  - id: postWpcomV2MarketplaceJetpackScan
    intent: Scan a site for Jetpack plugin issues
    question: How do I run a Jetpack scan on a site from the marketplace API?
  - id: getWpcomV2MarketplaceProducts
    intent: List all marketplace products
    question: Which products are available in the WordPress.com Marketplace?
  - id: getWpcomV2MarketplaceProductsbyId
    intent: Get one marketplace product by ID
    question: How do I look up a single marketplace product by its ID?
  - id: getWpcomV2MarketplaceProductsbySlug
    intent: Look up a marketplace product by slug
    question: How do I view a WordPress.com marketplace product's details using its slug?
  - id: postWpcomV2MarketplaceProductsbySlug
    intent: Create a marketplace product listing
    question: How does a vendor add a new product listing to the marketplace?
  - id: putWpcomV2MarketplaceProductsbySlug
    intent: Replace a marketplace product's landing page
    question: How do I update the SaaS landing page URL for a marketplace product?
  phrasing_ops: 23
  slug: automattic-marketplace-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The mcp-abilities API from Automattic — 1 operation(s) for mcp-abilities.
  name: Automattic MCP Abilities API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteMcpAbilities
    intent: List MCP abilities for a site
    question: Which MCP abilities are available on my site?
  - id: postWpcomV2SitesbyWpcomSiteMcpAbilities
    intent: Enable MCP abilities on a site
    question: How do I enable MCP abilities on a site?
  phrasing_ops: 2
  slug: automattic-mcp-abilities-api
- baseURL: https://public-api.wordpress.com/rest/v1.1
  baseurl_source: declared
  description: The me API from Automattic — 17 operation(s) for me.
  name: Automattic Me API
  phrasing_intents:
  - id: getMeMailboxes
    intent: List email mailboxes I can access
    question: Which email mailboxes can I access across my managed sites?
  - id: getWpcomV2MeBlocksSites
    intent: List sites blocked from my account
    question: Which sites are blocked from my account?
  - id: getWpcomV2MeConnections
    intent: List my connected accounts
    question: Which accounts am I connected to across my sites?
  - id: getWpcomV2MeConnectionsbyTokenId
    intent: Get one connected account
    question: What are the details of a single connected account?
  - id: deleteWpcomV2MeConnectionsbyTokenId
    intent: Disconnect an account
    question: How do I disconnect a connected account?
  - id: postWpcomV2MeEducationStudentValidation
    intent: Validate an education student code
    question: How do I validate a student code for education access?
  - id: getWpcomV2MeFollowing
    intent: List sites I follow
    question: Which sites am I following?
  - id: getWpcomV2MeFollowingRecommendations
    intent: Get site recommendations to follow
    question: What sites does WordPress recommend I follow?
  phrasing_ops: 33
  slug: automattic-me-api
- baseURL: https://public-api.wordpress.com/rest/v1.1
  baseurl_source: declared
  description: The media API from Automattic — 14 operation(s) for media.
  name: Automattic Media API
  phrasing_intents:
  - id: getSitesBySiteMedia
    intent: List a site's media library
    question: How do I list all the images and files in a WordPress.com site's media library?
  - id: postSitesBySiteMediaNew
    intent: Upload a new image or video
    question: How do I upload a photo to my WordPress site?
  - id: getSitesBySiteMediaByMediaId
    intent: Get a media item by ID
    question: How do I fetch one file from a site's media library by its ID?
  - id: postSitesBySiteMediaByMediaId
    intent: Edit a media item's basic info
    question: How do I change the title, caption or alt text of an uploaded image?
  - id: postSitesBySiteMediaByMediaIdDelete
    intent: Delete a media item
    question: How do I permanently delete a file from a site's media library?
  - id: postSitesBySiteMediaByMediaIdEdit
    intent: Edit a media item's details via its edit path
    question: Can I update the description or artist of an audio file in my media library?
  - id: getWpV2SitesbyWpcomSiteMedia
    intent: List a site's media via the wp/v2 endpoint
    question: How do I list a WordPress.com site's media using the wp/v2 REST endpoint?
  - id: postWpV2SitesbyWpcomSiteMedia
    intent: Upload media to a site via wp/v2
    question: How do I upload a new image to a WordPress.com site using the wp/v2 endpoint?
  phrasing_ops: 26
  slug: automattic-media-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The memberships API from Automattic — 10 operation(s) for memberships.
  name: Automattic Memberships API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteMembershipsCompbyCompId
    intent: Get a membership component
    question: What does a specific membership component on my site cover?
  - id: deleteWpcomV2SitesbyWpcomSiteMembershipsCompbyCompId
    intent: Delete a membership component
    question: How do I remove a membership component from my site?
  - id: getWpcomV2SitesbyWpcomSiteMembershipsComps
    intent: List a site's membership components
    question: Which membership components are set up on my site?
  - id: postWpcomV2SitesbyWpcomSiteMembershipsCompsbyUserIdbyPlanId
    intent: Comp a user onto a membership plan
    question: How do I give a user a free comp on a membership plan?
  - id: putWpcomV2SitesbyWpcomSiteMembershipsCouponbyCouponId
    intent: Update a membership coupon
    question: How do I change an existing membership coupon?
  - id: deleteWpcomV2SitesbyWpcomSiteMembershipsCouponbyCouponId
    intent: Delete a membership coupon
    question: How do I delete a membership coupon?
  - id: postWpcomV2SitesbyWpcomSiteMembershipsCoupons
    intent: Create a membership coupon
    question: How do I create a discount coupon for my members?
  - id: getWpcomV2SitesbyWpcomSiteMembershipsCoupons
    intent: List a site's membership coupons
    question: What membership coupons are set up on my site?
  phrasing_ops: 13
  slug: automattic-memberships-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The menu-items API from Automattic — 4 operation(s) for menu-items.
  name: Automattic Menu Items API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteMenuItems
    intent: List menu items on a site
    question: How do I list the navigation menu items on my WordPress.com site?
  - id: postWpV2SitesbyWpcomSiteMenuItems
    intent: Add a menu item to a site
    question: How do I add a link to my navigation menu?
  - id: getWpV2SitesbyWpcomSiteMenuItemsbyId
    intent: Get a menu item
    question: How do I read one navigation menu item?
  - id: postWpV2SitesbyWpcomSiteMenuItemsbyId
    intent: Update a menu item
    question: Can I change the title or URL of a menu item?
  - id: putWpV2SitesbyWpcomSiteMenuItemsbyId
    intent: Replace a menu item
    question: How do I overwrite a menu item's URL and classes?
  - id: patchWpV2SitesbyWpcomSiteMenuItemsbyId
    intent: Update a menu item
    question: How do I change the URL of an existing menu item?
  - id: deleteWpV2SitesbyWpcomSiteMenuItemsbyId
    intent: Delete a menu item
    question: Can I permanently remove a menu item from my site?
  - id: getWpV2SitesbyWpcomSiteMenuItemsbyIdAutosaves
    intent: List autosaves of a menu item
    question: How do I see the autosaved versions of a menu item?
  phrasing_ops: 10
  slug: automattic-menu-items-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The menu-locations API from Automattic — 2 operation(s) for menu-locations.
  name: Automattic Menu Locations API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteMenuLocations
    intent: List menu locations on a site
    question: Which menu locations are registered on my WordPress.com site?
  - id: getWpV2SitesbyWpcomSiteMenuLocationsbyLocation
    intent: Get a menu location on a site
    question: What does a specific menu location on my site return?
  phrasing_ops: 2
  slug: automattic-menu-locations-api
- baseURL: https://public-api.wordpress.com/rest/v1.1
  baseurl_source: declared
  description: The menus API from Automattic — 6 operation(s) for menus.
  name: Automattic Menus API
  phrasing_intents:
  - id: getSitesBySiteMenus
    intent: List navigation menus on a WordPress.com site
    question: What navigation menus exist on my WordPress.com site?
  - id: postSitesBySiteMenusNew
    intent: Create a navigation menu on a WordPress.com site
    question: How do I create a new navigation menu on my WordPress.com site?
  - id: getSitesBySiteMenusByMenuId
    intent: Get one navigation menu on a WordPress.com site
    question: How do I view the items in one specific menu on my WordPress.com site?
  - id: postSitesBySiteMenusByMenuId
    intent: Update a navigation menu on a WordPress.com site
    question: How do I change the items in an existing menu on my WordPress.com site?
  - id: postSitesBySiteMenusByMenuIdDelete
    intent: Delete a navigation menu on a WordPress.com site
    question: How do I delete a navigation menu from my WordPress.com site?
  - id: getWpV2SitesbyWpcomSiteMenus
    intent: List navigation menus on a WordPress.com site (wp/v2)
    question: Which navigation menus are available on my WordPress.com site through the wp/v2 API?
  - id: postWpV2SitesbyWpcomSiteMenus
    intent: Create a navigation menu on a WordPress.com site (wp/v2)
    question: How do I create a navigation menu on a WordPress.com site with the wp/v2 API?
  - id: getWpV2SitesbyWpcomSiteMenusbyId
    intent: Get one navigation menu on a WordPress.com site (wp/v2)
    question: How do I fetch a single navigation menu on a WordPress.com site with the wp/v2 API?
  phrasing_ops: 12
  slug: automattic-menus-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The meta API from Automattic — 6 operation(s) for meta.
  name: Automattic Meta API
  phrasing_intents:
  - id: getWpcomV2MetaExternalMediaConnectionbyService
    intent: Get a media connection for a service
    question: Is a connection established between WordPress.com and a media service like Flickr?
  - id: deleteWpcomV2MetaExternalMediaConnectionbyService
    intent: Disconnect a media service
    question: How do I unlink a media service from WordPress.com?
  - id: getWpcomV2MetaExternalMediaConnectionbyServicePickerStatus
    intent: Check a media connection's picker status
    question: Is the media picker enabled for a service?
  - id: postWpcomV2MetaExternalMediaProxybyService
    intent: Proxy a media URL through WordPress.com
    question: How do I proxy an image or video from another service through WordPress.com?
  - id: postWpcomV2MetaExternalMediaSessionbyService
    intent: Start a media session with a service
    question: How do I start a media upload session with a service?
  - id: getWpcomV2MetaExternalMediaSessionbyServicebySessionId
    intent: Get a media session with a service
    question: What is the status of a media upload session?
  - id: deleteWpcomV2MetaExternalMediaSessionbyServicebySessionId
    intent: Close a media session with a service
    question: How do I close a media upload session?
  - id: getWpcomV2MetaExternalMediabyService
    intent: List media from an external service
    question: How do I browse photos or videos from an external service?
  phrasing_ops: 8
  slug: automattic-meta-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The migrate-from API from Automattic — 1 operation(s) for migrate-from.
  name: Automattic Migrate From API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteMigrateFrombySourceBlogId
    intent: Migrate a blog into a site
    question: How do I move a blog I run into my WordPress.com site?
  phrasing_ops: 1
  slug: automattic-migrate-from-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The migrate-provision API from Automattic — 1 operation(s) for migrate-provision.
  name: Automattic Migrate Provision API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteMigrateProvisionbySourceBlogId
    intent: Provision a migrated site from a source blog
    question: How do I provision a new site from an existing blog?
  phrasing_ops: 1
  slug: automattic-migrate-provision-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The migration-enabled API from Automattic — 1 operation(s) for migration-enabled.
  name: Automattic Migration Enabled API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteMigrationEnabledbySourceBlog
    intent: Check if a site can be migrated from a source blog
    question: Is a particular site able to be migrated from another blog?
  phrasing_ops: 1
  slug: automattic-migration-enabled-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The migration-flow API from Automattic — 1 operation(s) for migration-flow.
  name: Automattic Migration Flow API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteMigrationFlow
    intent: Start a site migration flow
    question: How do I kick off a migration flow for my site?
  - id: deleteWpcomV2SitesbyWpcomSiteMigrationFlow
    intent: Cancel a site migration flow
    question: How do I cancel a migration flow I started?
  phrasing_ops: 2
  slug: automattic-migration-flow-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The migration-provider-notifications API from Automattic — 1 operation(s) for migration-provider-notifications.
  name: Automattic Migration Provider Notifications API
  phrasing_intents:
  - id: postWpcomV2MigrationProviderNotificationsbyProviderbyMode
    intent: Send a migration provider notification
    question: How do I send a notification to a migration provider?
  phrasing_ops: 1
  slug: automattic-migration-provider-notifications-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The migration-provider-redirect API from Automattic — 1 operation(s) for migration-provider-redirect.
  name: Automattic Migration Provider Redirect API
  phrasing_intents:
  - id: postWpcomV2MigrationProviderRedirectbyProviderbyMode
    intent: Redirect a migration provider
    question: How do I redirect a migration provider to a new mode?
  phrasing_ops: 1
  slug: automattic-migration-provider-redirect-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The migration-status API from Automattic — 1 operation(s) for migration-status.
  name: Automattic Migration Status API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteMigrationStatus
    intent: Check a site's migration status
    question: Has my site finished migrating to the new WordPress.com platform?
  phrasing_ops: 1
  slug: automattic-migration-status-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The migrations API from Automattic — 2 operation(s) for migrations.
  name: Automattic Migrations API
  phrasing_intents:
  - id: postWpcomV2MigrationsFromSourcebySourceBlogId
    intent: Start a migration from a source blog
    question: How do I move my self-hosted WordPress site onto WordPress.com?
  - id: getWpcomV2MigrationsFromSourcebySourceBlog
    intent: Check a migration from a source blog
    question: Has my migration from a source blog finished?
  phrasing_ops: 2
  slug: automattic-migrations-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The mobile API from Automattic — 6 operation(s) for mobile.
  name: Automattic Mobile API
  phrasing_intents:
  - id: getWpcomV2MobileFeatureAnnouncements
    intent: Get mobile feature announcements
    question: What new features are announced for the WordPress mobile app?
  - id: getWpcomV2MobileFeatureFlags
    intent: Get mobile feature flags
    question: Which features are turned on for my mobile app version?
  - id: postWpcomV2MobileMigration
    intent: Start a mobile app migration
    question: How do I start the mobile app migration process?
  - id: getWpcomV2MobileRemoteConfig
    intent: Get mobile remote config
    question: What remote config settings does the mobile app use?
  - id: getWpcomV2MobileResolveReaderUrl
    intent: Resolve a mobile reader URL
    question: How do I resolve a mobile reader URL to a post or site?
  - id: getWpcomV2MobileShareAppLink
    intent: Get a mobile app share link
    question: How do I generate a link to share the mobile app?
  phrasing_ops: 6
  slug: automattic-mobile-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The mobile-support API from Automattic — 6 operation(s) for mobile-support.
  name: Automattic Mobile Support API
  phrasing_intents:
  - id: getWpcomV2MobileSupportAttachmentsbyAttachmentId
    intent: Get a mobile support attachment
    question: Can I fetch a single attachment from a mobile support conversation?
  - id: getWpcomV2MobileSupportConversations
    intent: List mobile support conversations
    question: Which mobile support conversations exist for my app?
  - id: postWpcomV2MobileSupportConversations
    intent: Open a mobile support conversation
    question: How do I start a new mobile support conversation from my app?
  - id: getWpcomV2MobileSupportConversationsbyConversationId
    intent: Get a mobile support conversation
    question: Can I read one mobile support conversation by ID?
  - id: postWpcomV2MobileSupportConversationsbyConversationId
    intent: Reply to a mobile support conversation
    question: How do I reply to an existing mobile support conversation?
  - id: getWpcomV2MobileSupportEligibility
    intent: Check mobile support eligibility
    question: Is my app eligible for mobile support?
  - id: getWpcomV2MobileSupportUnifiedConversations
    intent: List unified mobile support conversations
    question: Can I see unified mobile support conversations across all apps?
  - id: getWpcomV2MobileSupportUnifiedConversationsbyConversationId
    intent: Get a unified mobile support conversation
    question: How do I read one conversation from the unified mobile support inbox?
  phrasing_ops: 9
  slug: automattic-mobile-support-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The navigation API from Automattic — 6 operation(s) for navigation.
  name: Automattic Navigation API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteNavigation
    intent: List a site's navigation menu items
    question: What menu items are in my site's navigation?
  - id: postWpV2SitesbyWpcomSiteNavigation
    intent: Create a navigation menu item
    question: How do I add a new link to my site's navigation menu?
  - id: getWpV2SitesbyWpcomSiteNavigationbyId
    intent: Get a navigation menu
    question: How do I retrieve a menu I created for a site?
  - id: postWpV2SitesbyWpcomSiteNavigationbyId
    intent: Create a navigation item by ID
    question: Can I create a navigation item by explicitly naming its ID?
  - id: putWpV2SitesbyWpcomSiteNavigationbyId
    intent: Replace a navigation menu item
    question: How do I overwrite an existing navigation item completely?
  - id: patchWpV2SitesbyWpcomSiteNavigationbyId
    intent: Update a navigation menu item
    question: Can I change just the title of a navigation item without resending the rest?
  - id: deleteWpV2SitesbyWpcomSiteNavigationbyId
    intent: Delete a navigation menu item
    question: How do I remove a link from my site's navigation?
  - id: getWpV2SitesbyWpcomSiteNavigationbyIdAutosaves
    intent: List autosaves of a navigation item
    question: What autosaved versions exist for a navigation item?
  phrasing_ops: 13
  slug: automattic-navigation-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The newsletter-categories API from Automattic — 5 operation(s) for newsletter-categories.
  name: Automattic Newsletter Categories API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteNewsletterCategories
    intent: List newsletter categories on a site
    question: What newsletter categories are available on my site?
  - id: getWpcomV2SitesbyWpcomSiteNewsletterCategoriesCount
    intent: Count newsletter categories on a site
    question: How many newsletter categories does my site have?
  - id: getWpcomV2SitesbyWpcomSiteNewsletterCategoriesSubscriptions
    intent: List newsletter category subscriptions
    question: Which newsletter categories is my site subscribed to?
  - id: postWpcomV2SitesbyWpcomSiteNewsletterCategoriesSubscriptions
    intent: Subscribe a site to newsletter categories
    question: How do I subscribe my site to newsletter categories?
  - id: putWpcomV2SitesbyWpcomSiteNewsletterCategoriesSubscriptions
    intent: Replace a site's newsletter category subscriptions
    question: How do I replace a site's newsletter category subscriptions in one go?
  - id: patchWpcomV2SitesbyWpcomSiteNewsletterCategoriesSubscriptions
    intent: Update a site's newsletter category subscriptions
    question: Can I add or remove newsletter categories from a site's subscriptions?
  - id: getWpcomV2SitesbyWpcomSiteNewsletterCategoriesSubscriptionsbySubscriptionId
    intent: Get a newsletter category subscription
    question: What are the details of one newsletter category subscription?
  - id: postWpcomV2SitesbyWpcomSiteNewsletterCategoriesbyTermId
    intent: Subscribe a site to a newsletter category
    question: How do I subscribe my site to one newsletter category?
  phrasing_ops: 9
  slug: automattic-newsletter-categories-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The newsletter-email-sent-status API from Automattic — 1 operation(s) for newsletter-email-sent-status.
  name: Automattic Newsletter Email Sent Status API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteNewsletterEmailSentStatus
    intent: Check whether a newsletter email was sent
    question: Has the newsletter email I sent to a site actually been delivered?
  phrasing_ops: 1
  slug: automattic-newsletter-email-sent-status-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The newspack-blocks-posts API from Automattic — 1 operation(s) for newspack-blocks-posts.
  name: Automattic Newspack Blocks Posts API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteNewspackBlocksPosts
    intent: Render a Newspack Posts block
    question: How do I render a Newspack Posts block on my site?
  phrasing_ops: 1
  slug: automattic-newspack-blocks-posts-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The newspack-blocks-specific-posts API from Automattic — 1 operation(s) for newspack-blocks-specific-posts.
  name: Automattic Newspack Blocks Specific Posts API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteNewspackBlocksSpecificPosts
    intent: List specific posts for a Newspack block
    question: Which posts are shown on a Newspack block on my site?
  phrasing_ops: 1
  slug: automattic-newspack-blocks-specific-posts-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The newspack-gpt API from Automattic — 1 operation(s) for newspack-gpt.
  name: Automattic Newspack Gpt API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteNewspackGptChatCompletion
    intent: Get a GPT chat completion for a Newspack site
    question: Can Newspack GPT answer a question on my site using its own functions?
  phrasing_ops: 1
  slug: automattic-newspack-gpt-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The newspack-manager API from Automattic — 1 operation(s) for newspack-manager.
  name: Automattic Newspack Manager API
  phrasing_intents:
  - id: postWpcomV2NewspackManagerLog
    intent: Log a newspack error or debug message
    question: How do I send a newspack error to logstash?
  phrasing_ops: 1
  slug: automattic-newspack-manager-api
- baseURL: https://public-api.wordpress.com/rest/v1.1
  baseurl_source: declared
  description: The notifications API from Automattic — 3 operation(s) for notifications.
  name: Automattic Notifications API
  phrasing_intents:
  - id: postNotificationsRead
    intent: Mark notifications as read
    question: How do I mark several notifications as read at once?
  - id: postNotificationsSeen
    intent: Record when a user last saw notifications
    question: How do I tell WordPress.com my app has seen the latest notification?
  - id: postWpcomV2Notifications
    intent: Send a notification to a user
    question: How do I send a notification to a specific user?
  phrasing_ops: 3
  slug: automattic-notifications-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The nudge API from Automattic — 1 operation(s) for nudge.
  name: Automattic Nudge API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteNudgeClick
    intent: Record a nudge click
    question: How do I log that a user clicked a nudge on my site?
  phrasing_ops: 1
  slug: automattic-nudge-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The odie API from Automattic — 5 operation(s) for odie.
  name: Automattic Odie API
  phrasing_intents:
  - id: getWpcomV2OdieChatbyBotId
    intent: Get a bot's chat history
    question: How do I see the full chat history with one of my bots?
  - id: postWpcomV2OdieChatbyBotId
    intent: Send a message to a bot
    question: How do I send a message to one of my bots?
  - id: getWpcomV2OdieChatbyBotIdbyChatId
    intent: Get one bot chat conversation
    question: How do I read a single conversation with a bot?
  - id: postWpcomV2OdieChatbyBotIdbyChatId
    intent: Reply to a bot chat conversation
    question: How do I reply to a conversation I already started with a bot?
  - id: postWpcomV2OdieChatbyBotIdbyChatIdbyMessageIdFeedback
    intent: Rate a bot's message
    question: How do I rate a specific message a bot sent me?
  - id: getWpcomV2OdieConversationsbyBotIds
    intent: List conversations across several bots
    question: How do I see conversations with multiple bots at once?
  - id: getWpcomV2OdieConversationsbyBotId
    intent: List a bot's conversations
    question: How do I see all the conversations a single bot has had?
  phrasing_ops: 7
  slug: automattic-odie-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The odie-search API from Automattic — 1 operation(s) for odie-search.
  name: Automattic Odie Search API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteOdieSearchSearchbyBotId
    intent: Search a site's content with a bot
    question: How do I search a site's content through a specific bot?
  phrasing_ops: 1
  slug: automattic-odie-search-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The oembed-proxy API from Automattic — 2 operation(s) for oembed-proxy.
  name: Automattic Oembed Proxy API
  phrasing_intents:
  - id: getWpcomV2OembedProxy
    intent: Proxy an oEmbed request
    question: How do I fetch an oEmbed preview for a URL through WordPress.com?
  - id: getWpcomV2OembedProxyInstagram
    intent: Proxy an Instagram oEmbed request
    question: How do I get an Instagram embed preview for a post URL?
  phrasing_ops: 2
  slug: automattic-oembed-proxy-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The onboarding API from Automattic — 1 operation(s) for onboarding.
  name: Automattic Onboarding API
  phrasing_intents:
  - id: getWpcomV2OnboardingDomainsCategories
    intent: List domain categories for onboarding
    question: What domain categories can I choose from when setting up a site?
  phrasing_ops: 1
  slug: automattic-onboarding-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The onboarding-customization API from Automattic — 1 operation(s) for onboarding-customization.
  name: Automattic Onboarding Customization API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteOnboardingCustomization
    intent: Create a site's onboarding customization
    question: How do I set up onboarding customization for a new site?
  - id: putWpcomV2SitesbyWpcomSiteOnboardingCustomization
    intent: Replace a site's onboarding customization
    question: How do I overwrite a site's onboarding customization settings?
  - id: patchWpcomV2SitesbyWpcomSiteOnboardingCustomization
    intent: Update a site's onboarding customization
    question: How do I change just some onboarding settings without replacing the whole customization?
  phrasing_ops: 3
  slug: automattic-onboarding-customization-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The p2 API from Automattic — 2 operation(s) for p2.
  name: Automattic P2 API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteP2SummaryRank
    intent: Rank a P2 post summary
    question: How do I rank a P2 post summary on my site?
  - id: postWpcomV2SitesbyWpcomSiteP2SummarySummarize
    intent: Summarize a P2 post
    question: How do I get a summary of a P2 post?
  phrasing_ops: 2
  slug: automattic-p2-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The pages API from Automattic — 6 operation(s) for pages.
  name: Automattic Pages API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSitePages
    intent: List pages on a site
    question: What pages are published on my WordPress.com site?
  - id: postWpV2SitesbyWpcomSitePages
    intent: Create a page on a site
    question: How do I create a new page on my WordPress.com site?
  - id: getWpV2SitesbyWpcomSitePagesbyId
    intent: Get a page on a site
    question: What is the content of a specific page on my site?
  - id: postWpV2SitesbyWpcomSitePagesbyId
    intent: Save a page as a draft on a site
    question: How do I save a page as a draft without publishing it?
  - id: putWpV2SitesbyWpcomSitePagesbyId
    intent: Replace a page on a site
    question: How do I overwrite an existing page's content?
  - id: patchWpV2SitesbyWpcomSitePagesbyId
    intent: Update a page on a site
    question: How do I change just the title of an existing page?
  - id: deleteWpV2SitesbyWpcomSitePagesbyId
    intent: Delete a page on a site
    question: How do I permanently delete a page from my site?
  - id: getWpV2SitesbyWpcomSitePagesbyIdAutosaves
    intent: List autosaves of a page
    question: What autosaves exist for a page I'm editing?
  phrasing_ops: 13
  slug: automattic-pages-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The pagespeed API from Automattic — 1 operation(s) for pagespeed.
  name: Automattic Pagespeed API
  phrasing_intents:
  - id: postWpcomV2Pagespeed
    intent: Run a PageSpeed test on a URL
    question: How do I get PageSpeed scores for my site's pages?
  phrasing_ops: 1
  slug: automattic-pagespeed-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The partners API from Automattic — 1 operation(s) for partners.
  name: Automattic Partners API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSitePartnersbyPartnerNotifications
    intent: Send a partner notification
    question: How do I send a notification to a partner on a site?
  - id: putWpcomV2SitesbyWpcomSitePartnersbyPartnerNotifications
    intent: Replace a partner's notifications
    question: How do I overwrite all notifications a partner has on a site?
  - id: patchWpcomV2SitesbyWpcomSitePartnersbyPartnerNotifications
    intent: Update a partner's notifications
    question: How do I change just one notification a partner has?
  phrasing_ops: 3
  slug: automattic-partners-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The pattern-assembler API from Automattic — 6 operation(s) for pattern-assembler.
  name: Automattic Pattern Assembler API
  phrasing_intents:
  - id: postWpcomV2PatternAssemblerAiCustomGptGenerate
    intent: Generate a site from a custom GPT prompt
    question: Can I generate a whole site from a custom GPT prompt with my own header and footer patterns?
  - id: getWpcomV2PatternAssemblerAiCustomGptGetSchema
    intent: Get the custom GPT prompt schema
    question: What fields does the custom GPT prompt schema expect?
  - id: getWpcomV2PatternAssemblerAiCustomGptPatterns
    intent: List custom GPT prompt patterns
    question: Which custom GPT prompt patterns are available for site generation?
  - id: getWpcomV2PatternAssemblerAiCustomGptStyles
    intent: List custom GPT prompt styles
    question: What visual styles can I pick for a custom GPT prompt site?
  - id: postWpcomV2PatternAssemblerAiLatestGenerate
    intent: Generate a site from the latest AI prompt
    question: Can I generate a site from the latest AI prompt with a description?
  - id: postWpcomV2PatternAssemblerAiV5Generate
    intent: Generate a site from the v5 AI prompt
    question: Can I generate a site from the v5 AI prompt with a description?
  phrasing_ops: 6
  slug: automattic-pattern-assembler-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The pattern-directory API from Automattic — 1 operation(s) for pattern-directory.
  name: Automattic Pattern Directory API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSitePatternDirectoryPatterns
    intent: List a site's pattern directory patterns
    question: Which WordPress.com patterns are available for my site?
  phrasing_ops: 1
  slug: automattic-pattern-directory-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The pending-blog-subscriptions API from Automattic — 3 operation(s) for pending-blog-subscriptions.
  name: Automattic Pending Blog Subscriptions API
  phrasing_intents:
  - id: getWpcomV2PendingBlogSubscriptions
    intent: List pending blog subscriptions
    question: Which blog subscriptions are still pending approval?
  - id: postWpcomV2PendingBlogSubscriptionsbyKeyConfirm
    intent: Confirm a pending blog subscription (POST)
    question: Can I confirm a pending blog subscription with a POST request?
  - id: putWpcomV2PendingBlogSubscriptionsbyKeyConfirm
    intent: Confirm a pending blog subscription (PUT)
    question: How do I confirm a pending blog subscription with a PUT request?
  - id: patchWpcomV2PendingBlogSubscriptionsbyKeyConfirm
    intent: Confirm a pending blog subscription (PATCH)
    question: Can I confirm a pending blog subscription with a PATCH request?
  - id: postWpcomV2PendingBlogSubscriptionsbySubscriptionIdDelete
    intent: Delete a pending blog subscription (POST)
    question: Can I delete a pending blog subscription with a POST request?
  - id: putWpcomV2PendingBlogSubscriptionsbySubscriptionIdDelete
    intent: Delete a pending blog subscription (PUT)
    question: How do I delete a pending blog subscription with a PUT request?
  - id: patchWpcomV2PendingBlogSubscriptionsbySubscriptionIdDelete
    intent: Delete a pending blog subscription (PATCH)
    question: Can I delete a pending blog subscription with a PATCH request?
  phrasing_ops: 7
  slug: automattic-pending-blog-subscriptions-api
- baseURL: https://public-api.wordpress.com/rest/v1.1
  baseurl_source: declared
  description: The people API from Automattic — 2 operation(s) for people.
  name: Automattic People API
  phrasing_intents:
  - id: getSitesBySiteFollowers
    intent: List a site's followers
    question: Who follows a particular WordPress.com site?
  - id: getSitesBySiteFollowersBySubscriberId
    intent: Get one follower of a site
    question: What are the details of a single follower on a site?
  phrasing_ops: 2
  slug: automattic-people-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The photodna API from Automattic — 1 operation(s) for photodna.
  name: Automattic Photodna API
  phrasing_intents:
  - id: postWpcomV2Photodna
    intent: Report a photo for copyright review
    question: How do I report an image that is being used on my site without permission?
  phrasing_ops: 1
  slug: automattic-photodna-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The pigeon API from Automattic — 2 operation(s) for pigeon.
  name: Automattic Pigeon API
  phrasing_intents:
  - id: getWpcomV2PigeonConfirm
    intent: Confirm a newsletter subscription
    question: How do I confirm a newsletter signup with a nonce?
  - id: postWpcomV2PigeonSubscribe
    intent: Subscribe an email to a newsletter
    question: How do I subscribe someone to a newsletter from a signup form?
  phrasing_ops: 2
  slug: automattic-pigeon-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The plans API from Automattic — 4 operation(s) for plans.
  name: Automattic Plans API
  phrasing_intents:
  - id: getWpcomV2Plans
    intent: List WordPress.com plans
    question: What plans are available to users in a given country?
  - id: getWpcomV2PlansDetails
    intent: Get plan details
    question: What does each plan include, in a given locale?
  - id: getWpcomV2PlansFeatures
    intent: List plan features
    question: Which features come with each WordPress.com plan?
  - id: getWpcomV2PlansMobile
    intent: Get mobile app plans
    question: Which plans are available to users on the mobile app?
  phrasing_ops: 4
  slug: automattic-plans-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The playground API from Automattic — 2 operation(s) for playground.
  name: Automattic Playground API
  phrasing_intents:
  - id: postWpcomV2PlaygroundAiBlueprint
    intent: Generate a site blueprint from a prompt
    question: Can I get a new site blueprint generated from a description?
  - id: postWpcomV2PlaygroundDeclarativeAiBlueprint
    intent: Generate a site blueprint from a prompt
    question: Can I get a WordPress.com site blueprint with a description instead of a full prompt?
  phrasing_ops: 2
  slug: automattic-playground-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The plugins API from Automattic — 4 operation(s) for plugins.
  name: Automattic Plugins API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSitePlugins
    intent: List a site's plugins
    question: Which plugins are installed on my WordPress.com site?
  - id: postWpV2SitesbyWpcomSitePlugins
    intent: Install a WordPress.org plugin
    question: How do I install a plugin from the WordPress.org directory on my site?
  - id: getWpV2SitesbyWpcomSitePluginsbyPlugin
    intent: Get a site plugin
    question: Is a particular plugin installed on my site?
  - id: postWpV2SitesbyWpcomSitePluginsbyPlugin
    intent: Activate a site plugin
    question: How do I activate a plugin on my site without installing it?
  - id: putWpV2SitesbyWpcomSitePluginsbyPlugin
    intent: Activate or deactivate a site plugin
    question: How do I activate a plugin on my WordPress.com site?
  - id: patchWpV2SitesbyWpcomSitePluginsbyPlugin
    intent: Change a site plugin's status
    question: Can I change a plugin's activation status on my site?
  - id: deleteWpV2SitesbyWpcomSitePluginsbyPlugin
    intent: Deactivate a plugin on a site
    question: Can I deactivate a single plugin on my WordPress.com site?
  - id: getWpcomV2PluginsFeatured
    intent: List featured plugins
    question: What plugins are featured on WordPress.org?
  phrasing_ops: 9
  slug: automattic-plugins-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The podcast API from Automattic — 1 operation(s) for podcast.
  name: Automattic Podcast API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSitePodcastSettings
    intent: Get a site's podcast settings
    question: What title, summary and category does my site's podcast use?
  - id: postWpcomV2SitesbyWpcomSitePodcastSettings
    intent: Create podcast settings for a site
    question: How do I set up podcast settings for a new site?
  - id: putWpcomV2SitesbyWpcomSitePodcastSettings
    intent: Set a site's podcast settings
    question: How do I set the podcast title and talent name for my site?
  - id: patchWpcomV2SitesbyWpcomSitePodcastSettings
    intent: Update a site's podcast settings
    question: Can I change just the podcast category or copyright on a site?
  phrasing_ops: 4
  slug: automattic-podcast-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The podcast-distribution API from Automattic — 1 operation(s) for podcast-distribution.
  name: Automattic Podcast Distribution API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSitePodcastDistributionPocketCastsSubmit
    intent: Submit a podcast feed to Pocket Casts
    question: How do I get my WordPress.com podcast listed in Pocket Casts?
  phrasing_ops: 1
  slug: automattic-podcast-distribution-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The podcast-player API from Automattic — 2 operation(s) for podcast-player.
  name: Automattic Podcast Player API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSitePodcastPlayer
    intent: Get a podcast player for a site
    question: How do I get the podcast player for a site?
  - id: getWpcomV2SitesbyWpcomSitePodcastPlayerTrackQuantity
    intent: Count tracks in a site's podcast player
    question: How many tracks does a site's podcast player have?
  phrasing_ops: 2
  slug: automattic-podcast-player-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The podcast-stats API from Automattic — 4 operation(s) for podcast-stats.
  name: Automattic Podcast Stats API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSitePodcastStats
    intent: Get a podcast's stats for a date range
    question: How many plays did my podcast get between two dates?
  - id: getWpcomV2SitesbyWpcomSitePodcastStatsEpisodeTotals
    intent: Get total plays for specific podcast episodes
    question: What are the total plays for a list of my podcast episodes?
  - id: getWpcomV2SitesbyWpcomSitePodcastStatsEpisodebyPostId
    intent: Get stats for one podcast episode
    question: How many plays did a single podcast episode get?
  - id: getWpcomV2SitesbyWpcomSitePodcastStatsOverview
    intent: Get a podcast's overall stats
    question: What are the overall stats for my podcast?
  phrasing_ops: 4
  slug: automattic-podcast-stats-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The portfolio-dashboard-agent API from Automattic — 2 operation(s) for portfolio-dashboard-agent.
  name: Automattic Portfolio Dashboard Agent API
  phrasing_intents:
  - id: postWpcomV2PortfolioDashboardAgentRun
    intent: Run the portfolio dashboard agent
    question: Can I ask the portfolio dashboard agent to score my portfolio's health?
  - id: postWpcomV2PortfolioDashboardAgentRunStream
    intent: Stream the dashboard agent's response
    question: Can I stream the dashboard agent's answer to a prompt?
  phrasing_ops: 2
  slug: automattic-portfolio-dashboard-agent-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The post-comment-subscriptions API from Automattic — 4 operation(s) for post-comment-subscriptions.
  name: Automattic Post Comment Subscriptions API
  phrasing_intents:
  - id: getWpcomV2PostCommentSubscriptions
    intent: List comment subscriptions
    question: Which comment subscriptions exist for my site?
  - id: postWpcomV2PostCommentSubscriptionsbySubscriptionIdConfirm
    intent: Confirm a comment subscription
    question: Can I confirm a comment subscription with a POST request?
  - id: putWpcomV2PostCommentSubscriptionsbySubscriptionIdConfirm
    intent: Confirm a comment subscription
    question: How do I confirm a comment subscription I received an email for?
  - id: patchWpcomV2PostCommentSubscriptionsbySubscriptionIdConfirm
    intent: Confirm a comment subscription
    question: Can I confirm a comment subscription with a PATCH request?
  - id: postWpcomV2PostCommentSubscriptionsbySubscriptionIdDelete
    intent: Delete a comment subscription
    question: Can I delete a comment subscription with a POST request?
  - id: putWpcomV2PostCommentSubscriptionsbySubscriptionIdDelete
    intent: Delete a comment subscription
    question: How do I delete a comment subscription I no longer want?
  - id: patchWpcomV2PostCommentSubscriptionsbySubscriptionIdDelete
    intent: Delete a comment subscription
    question: Can I delete a comment subscription with a PATCH request?
  - id: postWpcomV2PostCommentSubscriptionsbySubscriptionIdUpdate
    intent: Update a comment subscription
    question: Can I update a comment subscription with a POST request?
  phrasing_ops: 10
  slug: automattic-post-comment-subscriptions-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The post-counts API from Automattic — 1 operation(s) for post-counts.
  name: Automattic Post Counts API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSitePostCountsbyType
    intent: Get a post count for a site
    question: How many posts of a given type does a site have?
  phrasing_ops: 1
  slug: automattic-post-counts-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The post-types API from Automattic — 1 operation(s) for post-types.
  name: Automattic Post Types API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSitePostTypes
    intent: List custom post types on a site
    question: Which custom post types are registered on my WordPress.com site?
  phrasing_ops: 1
  slug: automattic-post-types-api
- baseURL: https://public-api.wordpress.com/rest/v1.1
  baseurl_source: declared
  description: The posts API from Automattic — 34 operation(s) for posts.
  name: Automattic Posts API
  phrasing_intents:
  - id: getMePosts
    intent: List posts across all my sites
    question: How do I list every post across all my WordPress sites in one call?
  - id: getSitesBySiteDropdownPages
    intent: List pages for a select dropdown
    question: How do I get the pages of one site to populate a dropdown menu?
  - id: getSitesBySitePosts
    intent: List posts on one site
    question: How do I list the posts on a single site?
  - id: postSitesBySitePostsDelete
    intent: Delete or trash multiple posts
    question: How do I delete several posts from a site at once?
  - id: postSitesBySitePostsNew
    intent: Create a post
    question: How do I create a new blog post on my site?
  - id: postSitesBySitePostsRestore
    intent: Restore multiple posts
    question: How do I restore posts I deleted from a site?
  - id: getSitesBySitePostsSlugPostSlug
    intent: Get a post by slug
    question: How do I fetch a single post when I only know its slug?
  - id: getSitesBySitePostsByPostId
    intent: Get a post by ID
    question: How do I fetch one post by its ID?
  phrasing_ops: 42
  slug: automattic-posts-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The posts-to-podcast API from Automattic — 4 operation(s) for posts-to-podcast.
  name: Automattic Posts To Podcast API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSitePostsToPodcast
    intent: List posts-to-podcast episodes
    question: Which posts-to-podcast episodes have been generated for my site?
  - id: postWpcomV2SitesbyWpcomSitePostsToPodcast
    intent: Generate a posts-to-podcast episode
    question: How do I turn a blog post into a podcast episode?
  - id: getWpcomV2SitesbyWpcomSitePostsToPodcastEpisodes
    intent: Browse generated podcast episodes page by page
    question: How do I see the podcast episodes WordPress.com generated from my posts, one page at a time?
  - id: getWpcomV2SitesbyWpcomSitePostsToPodcastJobsbyJobId
    intent: Check a posts-to-podcast job
    question: Is my posts-to-podcast episode still processing?
  - id: postWpcomV2SitesbyWpcomSitePostsToPodcastPostPublishPromoDismiss
    intent: Dismiss the posts-to-podcast promo
    question: How do I stop the posts-to-podcast promo from appearing?
  phrasing_ops: 5
  slug: automattic-posts-to-podcast-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The presales API from Automattic — 1 operation(s) for presales.
  name: Automattic Presales API
  phrasing_intents:
  - id: getWpcomV2PresalesChat
    intent: Check presales chat availability
    question: Is presales chat available for a particular group?
  phrasing_ops: 1
  slug: automattic-presales-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The preview-links API from Automattic — 2 operation(s) for preview-links.
  name: Automattic Preview Links API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSitePreviewLinks
    intent: List a site's preview links
    question: Which preview links have been issued for a site?
  - id: postWpcomV2SitesbyWpcomSitePreviewLinks
    intent: Create a preview link for a site
    question: How do I generate a temporary preview link for a site?
  - id: deleteWpcomV2SitesbyWpcomSitePreviewLinksbyCode
    intent: Revoke a preview link
    question: How do I revoke a preview link I issued?
  phrasing_ops: 3
  slug: automattic-preview-links-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The pricing-dashboard API from Automattic — 5 operation(s) for pricing-dashboard.
  name: Automattic Pricing Dashboard API
  phrasing_intents:
  - id: getWpcomV2PricingDashboardCurrencies
    intent: List currencies available for pricing
    question: Which currencies does the pricing dashboard support?
  - id: getWpcomV2PricingDashboardJetpackProducts
    intent: List Jetpack products and prices
    question: What Jetpack products and their prices are available?
  - id: getWpcomV2PricingDashboardPrices
    intent: Get prices for products in an environment
    question: What are the prices of my products in staging?
  - id: postWpcomV2PricingDashboardPrices
    intent: Set pricing dashboard prices
    question: How do I set prices in the pricing dashboard?
  - id: postWpcomV2PricingDashboardProdSync
    intent: Sync pricing dashboard to production
    question: How do I push pricing dashboard changes to production?
  - id: getWpcomV2PricingDashboardStagingProdDiff
    intent: Compare staging and production pricing
    question: What's different between staging and production pricing?
  phrasing_ops: 6
  slug: automattic-pricing-dashboard-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The privacy-policy API from Automattic — 2 operation(s) for privacy-policy.
  name: Automattic Privacy Policy API
  phrasing_intents:
  - id: getWpcomV2PrivacyPolicy
    intent: Get the site privacy policy
    question: What privacy policy does WordPress.com follow?
  - id: getWpcomV2PrivacyPolicybyEntity
    intent: Get the privacy policy for an entity
    question: What privacy policy applies to a specific entity?
  phrasing_ops: 2
  slug: automattic-privacy-policy-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The private API from Automattic — 1 operation(s) for private.
  name: Automattic Private API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSitePrivateMediabyJwtDownload
    intent: Download a private media file
    question: How do I download a private media file from a site?
  phrasing_ops: 1
  slug: automattic-private-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The private-podcasts API from Automattic — 4 operation(s) for private-podcasts.
  name: Automattic Private Podcasts API
  phrasing_intents:
  - id: getWpcomV2PrivatePodcastsAuth
    intent: Get private podcast auth
    question: How do I get an auth token for private podcasts?
  - id: getWpcomV2PrivatePodcastsFeed
    intent: Get the private podcasts feed
    question: Can I fetch the private podcasts feed with an OAuth code?
  - id: getWpcomV2PrivatePodcastsFile
    intent: Download a private podcast file
    question: How do I download a private podcast episode?
  - id: getWpcomV2PrivatePodcastsToken
    intent: Exchange an OAuth code for a private podcast token
    question: How do I turn an OAuth code into a private podcast token?
  phrasing_ops: 4
  slug: automattic-private-podcasts-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The products API from Automattic — 1 operation(s) for products.
  name: Automattic Products API
  phrasing_intents:
  - id: getWpcomV2Products
    intent: List WordPress.com products
    question: Which WordPress.com products are available for purchase?
  phrasing_ops: 1
  slug: automattic-products-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The profile API from Automattic — 1 operation(s) for profile.
  name: Automattic Profile API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteProfile
    intent: Get a site's profile
    question: What profile information is stored for a site on WordPress.com?
  phrasing_ops: 1
  slug: automattic-profile-api
- baseURL: https://public-api.wordpress.com/rest/v1.1
  baseurl_source: declared
  description: The protect API from Automattic — 3 operation(s) for protect.
  name: Automattic Protect API
  phrasing_intents:
  - id: postSitesBySiteProtectRecoveryConfirm
    intent: Confirm a user's recovery bypass
    question: How does a user confirm they can bypass Jetpack to log in?
  - id: postSitesBySiteProtectRecoveryRequest
    intent: Request a login recovery email
    question: How can a user get a recovery link to bypass a Protect block?
  - id: getSitesBySiteProtectRecoveryValidateByUserId
    intent: Validate a recovery link
    question: Is the recovery link a user received valid?
  phrasing_ops: 3
  slug: automattic-protect-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The publicize API from Automattic — 15 operation(s) for publicize.
  name: Automattic Publicize API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSitePublicizeConnectionTestResults
    intent: Test social connections for Publicize
    question: Are my social media connections for Publicize working?
  - id: getWpcomV2SitesbyWpcomSitePublicizeConnections
    intent: List social connections for Publicize
    question: Which social media accounts are connected to Publicize?
  - id: postWpcomV2SitesbyWpcomSitePublicizeConnections
    intent: Connect a social account to Publicize
    question: How do I connect a new social media account to Publicize?
  - id: postWpcomV2SitesbyWpcomSitePublicizeConnectionsbyConnectionId
    intent: Re-share a Publicize connection
    question: Can I re-share a Publicize connection I already connected?
  - id: putWpcomV2SitesbyWpcomSitePublicizeConnectionsbyConnectionId
    intent: Share a Publicize connection
    question: Can I make a Publicize connection shared with other users?
  - id: patchWpcomV2SitesbyWpcomSitePublicizeConnectionsbyConnectionId
    intent: Edit a Publicize connection
    question: Can I change the sharing setting of an existing Publicize connection?
  - id: deleteWpcomV2SitesbyWpcomSitePublicizeConnectionsbyConnectionId
    intent: Disconnect a social account from Publicize
    question: How do I disconnect a social media account from Publicize?
  - id: getWpcomV2SitesbyWpcomSitePublicizeKeyringResult
    intent: Check a Publicize connection request
    question: Is my Publicize connection request still pending?
  phrasing_ops: 24
  slug: automattic-publicize-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The push-notifications API from Automattic — 1 operation(s) for push-notifications.
  name: Automattic Push Notifications API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSitePushNotifications
    intent: Send a push notification to a site
    question: How do I push a store order or review notification to a WordPress.com site?
  phrasing_ops: 1
  slug: automattic-push-notifications-api
- baseURL: https://public-api.wordpress.com/rest/v1.1
  baseurl_source: declared
  description: The read API from Automattic — 52 operation(s) for read.
  name: Automattic Read API
  phrasing_intents:
  - id: getReadEmailSettings
    intent: Get the email settings for the Reader
    question: What email settings does the Reader use for my blog?
  - id: postReadEmailSettings
    intent: Update the email settings for the Reader
    question: How do I change the email format the Reader sends me?
  - id: getReadFeed
    intent: Find RSS feed IDs for a site
    question: How do I get the feed ID for a blog URL?
  - id: getReadFeedByFeedUrlOrId
    intent: Get details about a feed
    question: What are the details of a feed I already found?
  - id: getReadFollowing
    intent: Read posts from blogs I follow
    question: How do I read the latest posts from blogs I follow?
  - id: getReadFollowingMine
    intent: List the blogs I follow
    question: Which blogs am I currently following?
  - id: postReadFollowingMineDelete
    intent: Unfollow a blog
    question: How do I unfollow a blog I no longer read?
  - id: postReadFollowingMineNew
    intent: Follow a blog
    question: How do I start reading a new blog?
  phrasing_ops: 55
  slug: automattic-read-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The reader API from Automattic — 106 operation(s) for reader.
  name: Automattic Reader API
  phrasing_intents:
  - id: getWpcomV2ReaderAtmosphereConnections
    intent: List Atmosphere connections
    question: Which Atmosphere connections exist for my reader account?
  - id: postWpcomV2ReaderAtmosphereConnections
    intent: Connect an Atmosphere account
    question: How do I connect my WordPress.com reader account to an Atmosphere connection?
  - id: getWpcomV2ReaderAtmosphereConnectionsbyId
    intent: Get an Atmosphere connection
    question: What are the details of one Atmosphere connection?
  - id: deleteWpcomV2ReaderAtmosphereConnectionsbyId
    intent: Disconnect an Atmosphere connection
    question: How do I disconnect an Atmosphere connection from my reader account?
  - id: postWpcomV2ReaderAtmosphereConnectionsbyIdBlobs
    intent: Send a blob to an Atmosphere connection
    question: Can I send a blob of data to an Atmosphere connection?
  - id: postWpcomV2ReaderAtmosphereConnectionsbyIdFollows
    intent: Follow a subject on Atmosphere
    question: How do I follow a subject on Atmosphere from my reader account?
  - id: deleteWpcomV2ReaderAtmosphereConnectionsbyIdFollowsbyRkey
    intent: Unfollow a subject on Atmosphere
    question: How do I unfollow a subject on Atmosphere?
  - id: postWpcomV2ReaderAtmosphereConnectionsbyIdLikes
    intent: Like a post on Atmosphere
    question: How do I like a post on Atmosphere from my reader account?
  phrasing_ops: 117
  slug: automattic-reader-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The reader-chat-settings API from Automattic — 1 operation(s) for reader-chat-settings.
  name: Automattic Reader Chat Settings API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteReaderChatSettings
    intent: Get the reader chat setting for a site
    question: Is reader chat enabled on my site?
  - id: postWpcomV2SitesbyWpcomSiteReaderChatSettings
    intent: Enable reader chat on a site
    question: How do I turn on reader chat for my site?
  phrasing_ops: 2
  slug: automattic-reader-chat-settings-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The recovery-mode-status API from Automattic — 1 operation(s) for recovery-mode-status.
  name: Automattic Recovery Mode Status API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteRecoveryModeStatus
    intent: Record recovery mode status for a site
    question: How do I record when a site's recovery mode session started or ended?
  phrasing_ops: 1
  slug: automattic-recovery-mode-status-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The related-posts API from Automattic — 3 operation(s) for related-posts.
  name: Automattic Related Posts API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteRelatedPosts
    intent: List a site's related posts settings
    question: What related posts settings does my site have?
  - id: postWpcomV2SitesbyWpcomSiteRelatedPostsEnable
    intent: Enable related posts on a site
    question: How do I turn on related posts for my site?
  - id: getWpcomV2SitesbyWpcomSiteRelatedPostsbyId
    intent: Get one related posts setting
    question: What are the details of a specific related posts setting?
  phrasing_ops: 3
  slug: automattic-related-posts-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The reset-migration API from Automattic — 1 operation(s) for reset-migration.
  name: Automattic Reset Migration API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteResetMigration
    intent: Reset a site's migration
    question: How do I reset a site's migration so I can start over?
  phrasing_ops: 1
  slug: automattic-reset-migration-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The reset-site API from Automattic — 3 operation(s) for reset-site.
  name: Automattic Reset Site API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteResetSite
    intent: Reset a site to a clean state
    question: How do I wipe a WordPress.com site back to a blank slate?
  - id: getWpcomV2SitesbyWpcomSiteResetSiteContentSummary
    intent: Preview what a site reset would remove
    question: What will be deleted if I reset my site?
  - id: getWpcomV2SitesbyWpcomSiteResetSiteStatus
    intent: Check a site reset's status
    question: Has my site reset finished?
  phrasing_ops: 3
  slug: automattic-reset-site-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The restore-site API from Automattic — 1 operation(s) for restore-site.
  name: Automattic Restore Site API
  phrasing_intents:
  - id: putWpcomV2RestoreSite
    intent: Restore a deleted site
    question: How do I bring back a site I deleted from WordPress.com?
  phrasing_ops: 1
  slug: automattic-restore-site-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The rewind API from Automattic — 34 operation(s) for rewind.
  name: Automattic Rewind API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteRewind
    intent: Get the Rewind backup status for a site
    question: Is Rewind enabled and what is its status for my site?
  - id: getWpcomV2SitesbyWpcomSiteRewindAbspath
    intent: Get a Rewind backup path for a file
    question: Can I get the absolute path Rewind uses for a file in a backup?
  - id: postWpcomV2SitesbyWpcomSiteRewindBackupFilteredPrepare
    intent: Prepare a filtered Rewind backup
    question: How do I prepare a filtered Rewind backup for a data type?
  - id: postWpcomV2SitesbyWpcomSiteRewindBackupFilteredStatus
    intent: Check a filtered Rewind backup's status
    question: Is my filtered Rewind backup ready?
  - id: postWpcomV2SitesbyWpcomSiteRewindBackupLs
    intent: List files in a site backup
    question: Which files are in one of my site's backups?
  - id: postWpcomV2SitesbyWpcomSiteRewindBackupPathInfo
    intent: Get file info for a Rewind backup path
    question: Can I get file info for a path in a Rewind backup?
  - id: getWpcomV2SitesbyWpcomSiteRewindBackupbyBackupIdExtensionbyExtensionTypeStream
    intent: Stream a backed-up plugin or theme file
    question: How do I download a plugin that was backed up on my site?
  - id: postWpcomV2SitesbyWpcomSiteRewindBackupbyBackupIdExtensionbyExtensionTypeUrl
    intent: Get a download URL for a backed-up plugin or theme file
    question: Can I get a secure download link for a backed-up plugin?
  phrasing_ops: 43
  slug: automattic-rewind-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The rtc API from Automattic — 2 operation(s) for rtc.
  name: Automattic Rtc API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteRtcConnectionLog
    intent: Send an RTC connection event
    question: How do I log a WebRTC connection event for my site?
  - id: postWpcomV2SitesbyWpcomSiteRtcPinghubToken
    intent: Request a PingHub token for RTC
    question: How do I get a PingHub token for WebRTC on my site?
  phrasing_ops: 2
  slug: automattic-rtc-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The rtc-notices API from Automattic — 3 operation(s) for rtc-notices.
  name: Automattic Rtc Notices API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteRtcNoticesJoinRequest
    intent: Request a reader to join a post
    question: How do I invite a reader to join a post for a live chat?
  - id: getWpcomV2SitesbyWpcomSiteRtcNoticesJoinRequests
    intent: List pending reader join requests
    question: Which readers have asked to join a post for a live chat?
  - id: postWpcomV2SitesbyWpcomSiteRtcNoticesJoinRequestsClear
    intent: Clear pending reader join requests
    question: How do I clear all pending reader join requests on a post?
  phrasing_ops: 3
  slug: automattic-rtc-notices-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The scan API from Automattic — 5 operation(s) for scan.
  name: Automattic Scan API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteScan
    intent: Get a site's malware scan
    question: Has my site been scanned for malware?
  - id: getWpcomV2SitesbyWpcomSiteScanCounts
    intent: Count malware scan findings
    question: How many malware threats has my site found in total?
  - id: postWpcomV2SitesbyWpcomSiteScanEnqueue
    intent: Queue a malware scan
    question: How do I trigger a new malware scan on my site?
  - id: getWpcomV2SitesbyWpcomSiteScanHistory
    intent: List malware scan history
    question: What has my site's malware scan history looked like over time?
  - id: getWpcomV2SitesbyWpcomSiteScanThreatbyThreatid
    intent: Get one malware threat
    question: What is a specific malware threat found on my site?
  phrasing_ops: 5
  slug: automattic-scan-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The scheduled-updates API from Automattic — 2 operation(s) for scheduled-updates.
  name: Automattic Scheduled Updates API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteScheduledUpdatesNotifications
    intent: Get scheduled update notifications for a site
    question: How do I see whether my scheduled update notifications are on?
  - id: postWpcomV2SitesbyWpcomSiteScheduledUpdatesNotifications
    intent: Enable scheduled update notifications for a site
    question: How do I enable scheduled update notifications for a site for the first time?
  - id: putWpcomV2SitesbyWpcomSiteScheduledUpdatesNotifications
    intent: Set scheduled update notifications for a site
    question: How do I turn on scheduled update notifications for a site?
  - id: patchWpcomV2SitesbyWpcomSiteScheduledUpdatesNotifications
    intent: Toggle scheduled update notifications for a site
    question: How do I turn off only the failure scheduled update notification?
  - id: getWpcomV2SitesbyWpcomSiteScheduledUpdatesVerifyPathStatus
    intent: Check if a path is available for scheduled updates
    question: Is a given path available to schedule updates on?
  phrasing_ops: 5
  slug: automattic-scheduled-updates-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The search API from Automattic — 1 operation(s) for search.
  name: Automattic Search API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteSearch
    intent: Search a site's content
    question: How do I search a WordPress.com site for posts matching a keyword?
  phrasing_ops: 1
  slug: automattic-search-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The search-stats API from Automattic — 1 operation(s) for search-stats.
  name: Automattic Search Stats API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteSearchStats
    intent: Get search stats for a site
    question: What search terms are driving traffic to my site?
  phrasing_ops: 1
  slug: automattic-search-stats-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The search-suggestions API from Automattic — 1 operation(s) for search-suggestions.
  name: Automattic Search Suggestions API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteSearchSuggestions
    intent: Get search suggestions for a site
    question: What search suggestions does WordPress.com return for a site?
  phrasing_ops: 1
  slug: automattic-search-suggestions-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The seen-posts API from Automattic — 6 operation(s) for seen-posts.
  name: Automattic Seen Posts API
  phrasing_intents:
  - id: postWpcomV2SeenPostsSeenAllNew
    intent: Mark feed items as seen across all feeds
    question: How do I mark items as seen across every feed in my reader?
  - id: postWpcomV2SeenPostsSeenBlogDelete
    intent: Forget seen posts on a blog
    question: How do I clear the seen status of posts on one blog?
  - id: postWpcomV2SeenPostsSeenBlogNew
    intent: Mark blog posts as seen
    question: How do I mark posts on a single blog as seen?
  - id: postWpcomV2SeenPostsSeenDelete
    intent: Forget seen items in a feed
    question: How do I clear seen items from a feed?
  - id: postWpcomV2SeenPostsSeenNew
    intent: Mark feed items as seen
    question: How do I record that I've viewed certain items in a feed?
  - id: getWpcomV2SeenPostsUnseenStatus
    intent: Check how many unseen items remain
    question: How many unread items are left in my reader?
  phrasing_ops: 6
  slug: automattic-seen-posts-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The segmentation-survey API from Automattic — 4 operation(s) for segmentation-survey.
  name: Automattic Segmentation Survey API
  phrasing_intents:
  - id: postWpcomV2SegmentationSurveyAnswer
    intent: Submit a segmentation survey answer
    question: How do I submit a reader's answers to a segmentation survey?
  - id: putWpcomV2SegmentationSurveyAnswer
    intent: Answer a segmentation survey question
    question: How do I record a reader's answers to a segmentation survey question?
  - id: patchWpcomV2SegmentationSurveyAnswer
    intent: Update a segmentation survey answer
    question: Can I change a reader's answer to a segmentation survey question?
  - id: getWpcomV2SegmentationSurveyAnswers
    intent: List answers to a segmentation survey
    question: What answers have been given to a segmentation survey?
  - id: postWpcomV2SegmentationSurveyAnswersLink
    intent: Create a survey answers link
    question: How do I create a link between a survey and a blog's answers?
  - id: putWpcomV2SegmentationSurveyAnswersLink
    intent: Link a survey to a blog's answers
    question: How do I attach a segmentation survey to a blog's answers?
  - id: patchWpcomV2SegmentationSurveyAnswersLink
    intent: Update a survey answers link
    question: Can I change an existing survey answers link?
  - id: getWpcomV2SegmentationSurveybySurveyKey
    intent: Get a segmentation survey
    question: What questions does a segmentation survey ask?
  phrasing_ops: 8
  slug: automattic-segmentation-survey-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The segments API from Automattic — 1 operation(s) for segments.
  name: Automattic Segments API
  phrasing_intents:
  - id: getWpcomV2Segments
    intent: List all segments
    question: What segments are available for my site?
  phrasing_ops: 1
  slug: automattic-segments-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The seller_footer API from Automattic — 1 operation(s) for seller_footer.
  name: Automattic Seller Footer API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteSellerFooter
    intent: Create a site's seller footer
    question: How do I set a seller footer on a new site?
  - id: putWpcomV2SitesbyWpcomSiteSellerFooter
    intent: Replace a site's seller footer
    question: How do I overwrite the entire seller footer on a site?
  - id: patchWpcomV2SitesbyWpcomSiteSellerFooter
    intent: Update a site's seller footer
    question: How do I change just the text of a site's seller footer?
  phrasing_ops: 3
  slug: automattic-seller-footer-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The send API from Automattic — 3 operation(s) for send.
  name: Automattic Send API
  phrasing_intents:
  - id: postWpcomV2SendPressableHubspotFormNew
    intent: Submit a Pressable HubSpot form
    question: How do I submit a Pressable HubSpot form from my site?
  - id: postWpcomV2SendSpainNewsletterNew
    intent: Subscribe to the Spain newsletter
    question: How do I sign someone up for the Spain newsletter?
  - id: postWpcomV2SendWpcomEducationNew
    intent: Submit an education program inquiry
    question: How do I submit an inquiry about a WordPress.com education program?
  phrasing_ops: 3
  slug: automattic-send-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The send-email-continue-site-build API from Automattic — 1 operation(s) for send-email-continue-site-build.
  name: Automattic Send Email Continue Site Build API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteSendEmailContinueSiteBuild
    intent: Send the email to continue a site build
    question: How do I email a user to continue building their site?
  phrasing_ops: 1
  slug: automattic-send-email-continue-site-build-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The send-email-preview API from Automattic — 1 operation(s) for send-email-preview.
  name: Automattic Send Email Preview API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteSendEmailPreview
    intent: Preview a site email
    question: Can I preview a site email before sending it?
  phrasing_ops: 1
  slug: automattic-send-email-preview-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The service-api-keys API from Automattic — 1 operation(s) for service-api-keys.
  name: Automattic Service API Keys API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteServiceApiKeysbyService
    intent: Get a site's API key for a service
    question: What API key does a site use for a given service?
  - id: postWpcomV2SitesbyWpcomSiteServiceApiKeysbyService
    intent: Create a site's API key for a service
    question: Can I create a new API key for a service on a site?
  - id: putWpcomV2SitesbyWpcomSiteServiceApiKeysbyService
    intent: Replace a site's API key for a service
    question: How do I overwrite a site's API key for a service?
  - id: patchWpcomV2SitesbyWpcomSiteServiceApiKeysbyService
    intent: Update a site's API key for a service
    question: Can I rotate a service API key on a site without replacing it?
  - id: deleteWpcomV2SitesbyWpcomSiteServiceApiKeysbyService
    intent: Revoke a site's API key for a service
    question: How do I revoke a service API key on a site?
  phrasing_ops: 5
  slug: automattic-service-api-keys-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The settings API from Automattic — 1 operation(s) for settings.
  name: Automattic Settings API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteSettings
    intent: Get a site's settings
    question: What timezone, language and date format is set on my site?
  - id: postWpV2SitesbyWpcomSiteSettings
    intent: Create a site's settings
    question: What happens when I create settings for a new site?
  - id: putWpV2SitesbyWpcomSiteSettings
    intent: Replace a site's settings
    question: How do I set the site title and tagline for my site?
  - id: patchWpV2SitesbyWpcomSiteSettings
    intent: Update a site's settings
    question: How do I change just the timezone on my site?
  phrasing_ops: 4
  slug: automattic-settings-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The shares-count API from Automattic — 1 operation(s) for shares-count.
  name: Automattic Shares Count API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteSharesCount
    intent: Get share counts for a site
    question: How many times has each post on my site been shared?
  phrasing_ops: 1
  slug: automattic-shares-count-api
- baseURL: https://public-api.wordpress.com/rest/v1.1
  baseurl_source: declared
  description: The sharing API from Automattic — 15 operation(s) for sharing.
  name: Automattic Sharing API
  phrasing_intents:
  - id: getMeKeyringConnections
    intent: List my social connections
    question: Which social media accounts have I connected to WordPress.com?
  - id: getMeKeyringConnectionsByKeyringConnectionId
    intent: Get one of my social connections
    question: How do I look up a single social connection by its ID?
  - id: postMeKeyringConnectionsByKeyringConnectionIdDelete
    intent: Disconnect a social connection
    question: How do I disconnect a social account from WordPress.com?
  - id: getMePublicizeConnections
    intent: List my publicize connections
    question: Which social accounts do I publish posts to automatically?
  - id: getMePublicizeConnectionsByPublicizeConnectionId
    intent: Get one of my publicize connections
    question: How do I look up a single publicize connection by its ID?
  - id: postMePublicizeConnectionsByPublicizeConnectionId
    intent: Update a publicize connection
    question: How do I change the settings of an existing publicize connection?
  - id: postMePublicizeConnectionsByPublicizeConnectionIdDelete
    intent: Delete a publicize connection
    question: How do I stop publishing to one social account?
  - id: getMetaExternalServices
    intent: List services I can connect to
    question: Which third-party services can I connect my site to?
  phrasing_ops: 17
  slug: automattic-sharing-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The shipstation API from Automattic — 1 operation(s) for shipstation.
  name: Automattic Shipstation API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteShipstationbyRestPath
    intent: Read a ShipStation resource for a site
    question: How do I read a ShipStation resource for my site?
  - id: postWpcomV2SitesbyWpcomSiteShipstationbyRestPath
    intent: Create a ShipStation resource for a site
    question: How do I create a ShipStation resource for my site?
  - id: putWpcomV2SitesbyWpcomSiteShipstationbyRestPath
    intent: Replace a ShipStation resource for a site
    question: How do I replace a ShipStation resource for my site?
  - id: patchWpcomV2SitesbyWpcomSiteShipstationbyRestPath
    intent: Update a ShipStation resource for a site
    question: How do I update a ShipStation resource for my site?
  phrasing_ops: 4
  slug: automattic-shipstation-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The sidebars API from Automattic — 2 operation(s) for sidebars.
  name: Automattic Sidebars API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteSidebars
    intent: List sidebars on a site
    question: Which sidebars exist on my WordPress.com site?
  - id: getWpV2SitesbyWpcomSiteSidebarsbyId
    intent: Get a sidebar
    question: What widgets are in one sidebar?
  - id: postWpV2SitesbyWpcomSiteSidebarsbyId
    intent: Add widgets to a sidebar
    question: Can I add widgets to a sidebar without replacing it?
  - id: putWpV2SitesbyWpcomSiteSidebarsbyId
    intent: Replace a sidebar's widgets
    question: How do I overwrite all widgets in a sidebar?
  - id: patchWpV2SitesbyWpcomSiteSidebarsbyId
    intent: Update a sidebar's widgets
    question: Can I change just some widgets in a sidebar?
  phrasing_ops: 5
  slug: automattic-sidebars-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The simple-payments API from Automattic — 2 operation(s) for simple-payments.
  name: Automattic Simple Payments API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteSimplePaymentsPaypalPayment
    intent: Start a PayPal payment
    question: How do I collect a payment from a customer through PayPal on my site?
  - id: postWpcomV2SitesbyWpcomSiteSimplePaymentsPaypalbyPaymentidExecute
    intent: Capture a PayPal payment
    question: How do I capture a PayPal payment after the customer pays?
  phrasing_ops: 2
  slug: automattic-simple-payments-api
- baseURL: https://public-api.wordpress.com/rest/v1.1
  baseurl_source: declared
  description: The site API from Automattic — 5 operation(s) for site.
  name: Automattic Site API
  phrasing_intents:
  - id: getJetpackBlogs
    intent: List my Jetpack-enabled blogs
    question: Which of my blogs have Jetpack installed?
  - id: getJetpackBlogsByBlogId
    intent: Get Jetpack settings for a blog
    question: What Jetpack settings are configured on one of my blogs?
  - id: postJetpackBlogsByBlogId
    intent: Update Jetpack settings for a blog
    question: How do I turn on Jetpack monitoring for one of my blogs?
  - id: postJetpackBlogsByBlogIdMineDelete
    intent: Disconnect a Jetpack blog from my account
    question: How do I disconnect a Jetpack site from my WordPress.com account?
  - id: getJetpackBlogsByBlogIdTestConnection
    intent: Test the connection of a Jetpack blog
    question: Is my Jetpack site still connected to WordPress.com?
  - id: postJetpackBlogsByDestBlogIdSourceBySourceBlogIdMigrate
    intent: Migrate followers from a WordPress.com blog
    question: How do I move followers from a WordPress.com blog to a Jetpack site?
  phrasing_ops: 6
  slug: automattic-site-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The site-assembler API from Automattic — 1 operation(s) for site-assembler.
  name: Automattic Site Assembler API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteSiteAssembler
    intent: Assemble a site from templates and pages
    question: Can I build a new site from starter templates in one go?
  - id: putWpcomV2SitesbyWpcomSiteSiteAssembler
    intent: Replace a site's templates and pages
    question: How do I overwrite a site's templates and pages in one call?
  - id: patchWpcomV2SitesbyWpcomSiteSiteAssembler
    intent: Update a site's templates and pages
    question: Can I change just the templates or just the pages of an existing site?
  phrasing_ops: 3
  slug: automattic-site-assembler-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The site-goals API from Automattic — 1 operation(s) for site-goals.
  name: Automattic Site Goals API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteSiteGoals
    intent: Get a site's goals
    question: What goals are set for my site?
  - id: postWpcomV2SitesbyWpcomSiteSiteGoals
    intent: Create a site's goals
    question: How do I set goals for a new site?
  - id: putWpcomV2SitesbyWpcomSiteSiteGoals
    intent: Replace a site's goals
    question: How do I overwrite a site's goals completely?
  - id: patchWpcomV2SitesbyWpcomSiteSiteGoals
    intent: Update a site's goals
    question: Can I change just one goal on a site?
  phrasing_ops: 4
  slug: automattic-site-goals-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The site-has-never-published-post API from Automattic — 1 operation(s) for site-has-never-published-post.
  name: Automattic Site Has Never Published Post API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteSiteHasNeverPublishedPost
    intent: Check whether a site has never published
    question: Has this WordPress.com site ever published a post?
  phrasing_ops: 1
  slug: automattic-site-has-never-published-post-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The site-importer API from Automattic — 5 operation(s) for site-importer.
  name: Automattic Site Importer API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteSiteImporterPaidNewsletter
    intent: Start a Substack newsletter import
    question: How do I import a Substack newsletter into my site?
  - id: getWpcomV2SitesbyWpcomSiteSiteImporterPaidNewsletter
    intent: Get a Substack newsletter import progress
    question: What step is my Substack newsletter import at?
  - id: postWpcomV2SitesbyWpcomSiteSiteImporterPaidNewsletterMapStripePlanToProduct
    intent: Map a Stripe plan to a product
    question: How do I link a Stripe subscription plan to a product during import?
  - id: postWpcomV2SitesbyWpcomSiteSiteImporterPaidNewsletterReset
    intent: Reset a Substack importer for a paid newsletter
    question: How do I reset the Substack importer on a paid newsletter on my site?
  - id: postWpcomV2SitesbyWpcomSiteSiteImporterPaidNewsletterSetCompPlan
    intent: Set a competing plan for a newsletter
    question: How do I set a competing subscription plan for a newsletter?
  - id: postWpcomV2SitesbyWpcomSiteSiteImporterPaidNewsletterSubscriberImport
    intent: Import a newsletter's subscribers
    question: How do I bring over a Substack newsletter's subscribers into my site?
  phrasing_ops: 6
  slug: automattic-site-importer-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The site-intent API from Automattic — 1 operation(s) for site-intent.
  name: Automattic Site Intent API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteSiteIntent
    intent: Create a site intent
    question: Can I create a new intent for a site that has none?
  - id: putWpcomV2SitesbyWpcomSiteSiteIntent
    intent: Set a site's intent
    question: How do I set a site's intent to a specific value?
  - id: patchWpcomV2SitesbyWpcomSiteSiteIntent
    intent: Update a site's intent
    question: Can I change just one field of a site's intent?
  - id: getWpcomV2SitesbyWpcomSiteSiteIntent
    intent: Get a site's intent
    question: What is the intent behind a particular site?
  phrasing_ops: 4
  slug: automattic-site-intent-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The site-migration-status-sticker API from Automattic — 1 operation(s) for site-migration-status-sticker.
  name: Automattic Site Migration Status Sticker API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteSiteMigrationStatusSticker
    intent: Set a site migration status sticker
    question: How do I mark a site as migrated with a status sticker?
  - id: deleteWpcomV2SitesbyWpcomSiteSiteMigrationStatusSticker
    intent: Remove a site migration status sticker
    question: How do I clear the migration status sticker from a site?
  phrasing_ops: 2
  slug: automattic-site-migration-status-sticker-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The site-owner-transfer API from Automattic — 3 operation(s) for site-owner-transfer.
  name: Automattic Site Owner Transfer API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteSiteOwnerTransfer
    intent: Transfer site ownership
    question: How do I transfer ownership of a WordPress.com site to someone else?
  - id: postWpcomV2SitesbyWpcomSiteSiteOwnerTransferConfirm
    intent: Confirm a site ownership transfer
    question: How do I accept a site ownership transfer I was invited to?
  - id: postWpcomV2SitesbyWpcomSiteSiteOwnerTransferEligibility
    intent: Check site ownership transfer eligibility
    question: Is a site eligible to be transferred to a new owner?
  phrasing_ops: 3
  slug: automattic-site-owner-transfer-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The site-suggestions API from Automattic — 1 operation(s) for site-suggestions.
  name: Automattic Site Suggestions API
  phrasing_intents:
  - id: getWpcomV2SiteSuggestions
    intent: Suggest site names
    question: Can I get a list of suggested site names?
  phrasing_ops: 1
  slug: automattic-site-suggestions-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The site-type API from Automattic — 1 operation(s) for site-type.
  name: Automattic Site Type API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteSiteType
    intent: Set a site's type
    question: Can I set a site's type with a POST request?
  - id: putWpcomV2SitesbyWpcomSiteSiteType
    intent: Replace a site's type
    question: How do I change a site's type with a PUT request?
  - id: patchWpcomV2SitesbyWpcomSiteSiteType
    intent: Change a site's type
    question: How do I change just a site's type without a full replace?
  phrasing_ops: 3
  slug: automattic-site-type-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The site-vertical API from Automattic — 1 operation(s) for site-vertical.
  name: Automattic Site Vertical API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteSiteVertical
    intent: Create a site vertical
    question: How do I create a vertical for a site?
  - id: putWpcomV2SitesbyWpcomSiteSiteVertical
    intent: Set a site's vertical
    question: How do I change the vertical of a WordPress.com site?
  - id: patchWpcomV2SitesbyWpcomSiteSiteVertical
    intent: Update a site's vertical
    question: How do I change just one field of a site's vertical?
  phrasing_ops: 3
  slug: automattic-site-vertical-api
- baseURL: https://public-api.wordpress.com/rest/v1.1
  baseurl_source: declared
  description: The sites API from Automattic — 25 operation(s) for sites.
  name: Automattic Sites API
  phrasing_intents:
  - id: getMeSites
    intent: List my sites
    question: Which WordPress sites do I have access to on WordPress.com?
  - id: getMeSitesCompact
    intent: List my sites (compact)
    question: Is there a shorter list of my sites with only the most essential fields?
  - id: getMeSitesFeatures
    intent: List the features my sites have
    question: What features are enabled on each of my sites?
  - id: getMeSitesPlugins
    intent: List the plugins my sites have
    question: Which plugins are installed on each of my sites?
  - id: getSitesBySite
    intent: Get information about a site
    question: What information is available about a specific site?
  - id: getSitesBySiteAutomatedTransfersStatus
    intent: Check automated transfer status for a site
    question: Is automated transfer enabled for a site?
  - id: getSitesBySiteEmbeds
    intent: List embeds available on a site
    question: Which embeds can I use on a site?
  - id: getSitesBySiteEmbedsRender
    intent: Render an embed for a site
    question: Can I render a specific embed URL on a site?
  phrasing_ops: 30
  slug: automattic-sites-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The slack API from Automattic — 1 operation(s) for slack.
  name: Automattic Slack API
  phrasing_intents:
  - id: postWpcomV2SlackWebhookIssueCreator
    intent: Create the issue-creator Slack webhook
    question: How do I set up a new webhook that creates issues in Slack?
  - id: putWpcomV2SlackWebhookIssueCreator
    intent: Replace the issue-creator Slack webhook
    question: How do I replace the webhook WordPress.com uses to create issues in Slack?
  - id: patchWpcomV2SlackWebhookIssueCreator
    intent: Update the issue-creator Slack webhook
    question: Can I change the URL of the existing issue-creator webhook?
  phrasing_ops: 3
  slug: automattic-slack-api
- baseURL: https://rest.akismet.com
  baseurl_source: contract
  description: Check for spam, and submit spam or ham (false positives)
  name: Automattic Spam API
  phrasing_intents:
  - id: postCommentCheck
    intent: Check a comment for spam
    question: Is this comment spam according to Akismet?
  - id: postSubmitSpam
    intent: Submit a comment as spam
    question: How do I report a comment as spam so Akismet learns from it?
  - id: postSubmitHam
    intent: Submit a false positive as ham
    question: A real comment was marked as spam — how do I report it as ham?
  phrasing_ops: 3
  slug: automattic-spam-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The ssh-migration API from Automattic — 5 operation(s) for ssh-migration.
  name: Automattic Ssh Migration API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteSshMigration
    intent: Check a site's SSH migration status
    question: Is my site ready to be migrated over SSH?
  - id: postWpcomV2SitesbyWpcomSiteSshMigration
    intent: Start an SSH migration from a source site
    question: How do I migrate my site to WordPress.com over SSH?
  - id: postWpcomV2SitesbyWpcomSiteSshMigrationConfigure
    intent: Configure SSH connection details for a migration
    question: What SSH details do I need to set up an SSH migration?
  - id: postWpcomV2SitesbyWpcomSiteSshMigrationStart
    intent: Start an SSH migration with credentials
    question: How do I kick off an SSH migration with a password or key?
  - id: getWpcomV2SitesbyWpcomSiteSshMigrationStatus
    intent: Get the progress of an SSH migration
    question: How far along is my site's SSH migration?
  - id: postWpcomV2SitesbyWpcomSiteSshMigrationVerifyHost
    intent: Verify an SSH host before migrating
    question: Can I test that an SSH host accepts connections before migrating?
  phrasing_ops: 6
  slug: automattic-ssh-migration-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The staging-site API from Automattic — 7 operation(s) for staging-site.
  name: Automattic Staging Site API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteStagingSite
    intent: Get a site's staging site
    question: Does my site have a staging site set up?
  - id: postWpcomV2SitesbyWpcomSiteStagingSite
    intent: Create a staging site
    question: How do I spin up a staging site for my site?
  - id: getWpcomV2SitesbyWpcomSiteStagingSiteProductionSiteDetails
    intent: Get staging site production details
    question: What does my production site look like from the staging site?
  - id: postWpcomV2SitesbyWpcomSiteStagingSitePullFromStagingbyStagingSiteId
    intent: Pull production changes into a staging site
    question: How do I pull production changes into a staging site?
  - id: postWpcomV2SitesbyWpcomSiteStagingSitePushToStagingbyStagingSiteId
    intent: Push staging changes to production
    question: How do I push changes from staging to production?
  - id: getWpcomV2SitesbyWpcomSiteStagingSiteSyncState
    intent: Check staging site sync state
    question: Is my staging site in sync with production?
  - id: postWpcomV2SitesbyWpcomSiteStagingSiteValidateQuota
    intent: Check staging site quota
    question: Do I have enough staging site quota?
  - id: deleteWpcomV2SitesbyWpcomSiteStagingSitebyStagingSiteId
    intent: Delete a staging site
    question: How do I delete a staging site?
  phrasing_ops: 8
  slug: automattic-staging-site-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The starter-designs API from Automattic — 2 operation(s) for starter-designs.
  name: Automattic Starter Designs API
  phrasing_intents:
  - id: getWpcomV2StarterDesigns
    intent: List starter site designs
    question: What starter site designs are available for a new WordPress.com site?
  - id: getWpcomV2StarterDesignsbySlug
    intent: Get a starter design
    question: How do I look up one starter design by its slug?
  phrasing_ops: 2
  slug: automattic-starter-designs-api
- baseURL: https://public-api.wordpress.com/rest/v1.1
  baseurl_source: declared
  description: The stats API from Automattic — 43 operation(s) for stats.
  name: Automattic Stats API
  phrasing_intents:
  - id: getSitesBySiteStats
    intent: Get a site's stats
    question: What are the overall stats for my site?
  - id: getSitesBySiteStatsArchives
    intent: View a site's archive stats
    question: How many archive views has my site had?
  - id: getSitesBySiteStatsClicks
    intent: View a site's outbound clicks
    question: How many outbound clicks has my site received?
  - id: getSitesBySiteStatsClicksEmailsSummary
    intent: Total email clicks per post
    question: How many email clicks has each post on my site received?
  - id: getSitesBySiteStatsClicksEmailsByPostId
    intent: Email clicks by period for a post
    question: How have email clicks on one post changed over time?
  - id: getSitesBySiteStatsClicksEmailsByPostIdClient
    intent: Email clicks by client for a post
    question: Which email clients have opened my post's links?
  - id: getSitesBySiteStatsClicksEmailsByPostIdCountry
    intent: Email clicks by country for a post
    question: Which countries have opened my post's links by email?
  - id: getSitesBySiteStatsClicksEmailsByPostIdDevice
    intent: Email clicks by device for a post
    question: Which devices have opened my post's links by email?
  phrasing_ops: 43
  slug: automattic-stats-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The statuses API from Automattic — 2 operation(s) for statuses.
  name: Automattic Statuses API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteStatuses
    intent: List a site's statuses
    question: What statuses has a site been in over time?
  - id: getWpV2SitesbyWpcomSiteStatusesbyStatus
    intent: Get one status of a site
    question: How do I check the current status of a site?
  phrasing_ops: 2
  slug: automattic-statuses-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The studio-app API from Automattic — 14 operation(s) for studio-app.
  name: Automattic Studio App API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteStudioAppSyncBackup
    intent: Start a Studio app backup
    question: Can I back up my Studio app site?
  - id: getWpcomV2SitesbyWpcomSiteStudioAppSyncBackup
    intent: Check a Studio app backup
    question: Is my Studio app backup finished?
  - id: getWpcomV2SitesbyWpcomSiteStudioAppSyncGetLatestRewindId
    intent: Get the latest Studio rewind ID
    question: What is the most recent Studio rewind ID for my site?
  - id: postWpcomV2SitesbyWpcomSiteStudioAppSyncImport
    intent: Start a Studio app import
    question: Can I import a Studio app site?
  - id: getWpcomV2SitesbyWpcomSiteStudioAppSyncImport
    intent: Check a Studio app import
    question: Is my Studio app import ready?
  - id: postWpcomV2SitesbyWpcomSiteStudioAppSyncImportInitiate
    intent: Start a Studio app import from an attachment
    question: Can I kick off a Studio import from a Studio site archive?
  - id: postWpcomV2StudioAppAiAssistantChat
    intent: Chat with the Studio AI assistant
    question: Can I ask the Studio AI assistant a question?
  - id: getWpcomV2StudioAppAiAssistantQuota
    intent: Check the Studio AI assistant quota
    question: How many Studio AI assistant requests am I allowed?
  phrasing_ops: 16
  slug: automattic-studio-app-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The subscribers API from Automattic — 19 operation(s) for subscribers.
  name: Automattic Subscribers API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteSubscribers
    intent: List a site's subscribers
    question: Who are the subscribers on my site?
  - id: postWpcomV2SitesbyWpcomSiteSubscribersAdd
    intent: Add subscribers to a site
    question: How do I add new subscribers to my site by email?
  - id: postWpcomV2SitesbyWpcomSiteSubscribersComp
    intent: Subscribe a user to a site plan
    question: How do I subscribe a user to a paid plan on my site?
  - id: getWpcomV2SitesbyWpcomSiteSubscribersCount
    intent: Count a site's subscribers
    question: How many subscribers does my site have?
  - id: getWpcomV2SitesbyWpcomSiteSubscribersCounts
    intent: Get subscriber counts by status
    question: How many subscribers are active versus pending on my site?
  - id: getWpcomV2SitesbyWpcomSiteSubscribersImport
    intent: Check a subscriber import job
    question: Has my subscriber import finished, and what did it find?
  - id: postWpcomV2SitesbyWpcomSiteSubscribersImport
    intent: Import subscribers from a file
    question: How do I import a list of subscribers from a file?
  - id: postWpcomV2SitesbyWpcomSiteSubscribersImportResetState
    intent: Reset a job's import state
    question: How do I clear a failed subscriber import so I can retry it?
  phrasing_ops: 20
  slug: automattic-subscribers-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The subscribers_by_user_type API from Automattic — 1 operation(s) for subscribers_by_user_type.
  name: Automattic Subscribers By User Type API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteSubscribersByUserType
    intent: Count subscribers by user type
    question: How many subscribers of each user type does a site have?
  phrasing_ops: 1
  slug: automattic-subscribers-by-user-type-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The support-interactions API from Automattic — 4 operation(s) for support-interactions.
  name: Automattic Support Interactions API
  phrasing_intents:
  - id: getWpcomV2SupportInteractions
    intent: List support interactions
    question: Which support interactions are still open?
  - id: postWpcomV2SupportInteractions
    intent: Start a support interaction
    question: How do I open a new support interaction from my bot?
  - id: getWpcomV2SupportInteractionsbySupportInteractionId
    intent: Get a support interaction
    question: What is the current status of a support interaction?
  - id: postWpcomV2SupportInteractionsbySupportInteractionIdEvents
    intent: Add an event to a support interaction
    question: How do I log a bot event inside an existing support interaction?
  - id: postWpcomV2SupportInteractionsbySupportInteractionIdStatus
    intent: Record a status change on a support interaction
    question: Can I record a status change on a support interaction with a POST?
  - id: putWpcomV2SupportInteractionsbySupportInteractionIdStatus
    intent: Set a support interaction's status
    question: How do I close a support interaction by setting its status?
  - id: patchWpcomV2SupportInteractionsbySupportInteractionIdStatus
    intent: Change a support interaction's status
    question: How do I change just the status of a support interaction?
  phrasing_ops: 7
  slug: automattic-support-interactions-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The supportforums API from Automattic — 1 operation(s) for supportforums.
  name: Automattic Supportforums API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteSupportforumsTicket
    intent: Open a support forum ticket
    question: How do I open a support ticket in a site's support forums?
  phrasing_ops: 1
  slug: automattic-supportforums-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The sync API from Automattic — 1 operation(s) for sync.
  name: Automattic Sync API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteSyncUpdates
    intent: Send sync updates to a site
    question: How do I push sync updates to a WordPress.com site?
  phrasing_ops: 1
  slug: automattic-sync-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The tags API from Automattic — 3 operation(s) for tags.
  name: Automattic Tags API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteTags
    intent: List tags on a WordPress.com site
    question: What tags are used on a WordPress.com site?
  - id: postWpV2SitesbyWpcomSiteTags
    intent: Create a tag on a WordPress.com site
    question: How do I add a new tag to a WordPress.com site?
  - id: getWpV2SitesbyWpcomSiteTagsbyId
    intent: Get a tag on a WordPress.com site
    question: What is the name and slug of a tag on a WordPress.com site?
  - id: postWpV2SitesbyWpcomSiteTagsbyId
    intent: Update an existing tag on a WordPress.com site
    question: How do I edit the description of a tag I already created on a WordPress.com site?
  - id: putWpV2SitesbyWpcomSiteTagsbyId
    intent: Replace a tag on a WordPress.com site
    question: How do I overwrite a tag's name and slug on a WordPress.com site?
  - id: patchWpV2SitesbyWpcomSiteTagsbyId
    intent: Update a tag on a WordPress.com site
    question: How do I rename an existing tag on a WordPress.com site?
  - id: deleteWpV2SitesbyWpcomSiteTagsbyId
    intent: Delete a tag from a WordPress.com site
    question: How do I delete a tag from a WordPress.com site?
  - id: getWpcomV2TagsRecommended
    intent: Suggest tags for a blog post
    question: What tags would be good for a blog post?
  phrasing_ops: 8
  slug: automattic-tags-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The taxonomies API from Automattic — 2 operation(s) for taxonomies.
  name: Automattic Taxonomies API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteTaxonomies
    intent: List a site's taxonomies
    question: Which taxonomies like categories and tags does my site support?
  - id: getWpV2SitesbyWpcomSiteTaxonomiesbyTaxonomy
    intent: Get a taxonomy
    question: What are the settings of one taxonomy on my site?
  phrasing_ops: 2
  slug: automattic-taxonomies-api
- baseURL: https://public-api.wordpress.com/rest/v1.1
  baseurl_source: declared
  description: The taxonomy API from Automattic — 13 operation(s) for taxonomy.
  name: Automattic Taxonomy API
  phrasing_intents:
  - id: getSitesBySiteCategories
    intent: List a site's categories
    question: What categories are on my WordPress.com site?
  - id: postSitesBySiteCategoriesNew
    intent: Create a category
    question: How do I add a new category to my site?
  - id: getSitesBySiteCategoriesSlugCategory
    intent: Get a category
    question: What are the details of one category on my site?
  - id: postSitesBySiteCategoriesSlugCategory
    intent: Edit a category
    question: How do I rename an existing category?
  - id: postSitesBySiteCategoriesSlugCategoryDelete
    intent: Delete a category
    question: How do I delete a category from my site?
  - id: getSitesBySitePostTypesByPostTypeTaxonomies
    intent: List a post type's taxonomies
    question: Which taxonomies are registered for a post type on my site?
  - id: getSitesBySiteTags
    intent: List a site's tags
    question: What tags have I used across my site?
  - id: postSitesBySiteTagsNew
    intent: Create a tag
    question: How do I create a new tag for my site?
  phrasing_ops: 16
  slug: automattic-taxonomy-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The telegram-bot API from Automattic — 8 operation(s) for telegram-bot.
  name: Automattic Telegram Bot API
  phrasing_intents:
  - id: postWpcomV2TelegramBotAssistantWebhookbyAssistantBot
    intent: Set a Telegram webhook for an assistant bot
    question: How do I point a Telegram bot at the WordPress.com assistant webhook?
  - id: postWpcomV2TelegramBotConnect
    intent: Connect a Telegram user to WordPress.com
    question: How do I link a Telegram user to my WordPress.com site?
  - id: postWpcomV2TelegramBotConnectViaToken
    intent: Connect a Telegram user by token
    question: Can I connect a Telegram user using a token instead of a hash?
  - id: postWpcomV2TelegramBotDisconnect
    intent: Disconnect the Telegram user
    question: How do I unlink the Telegram user from WordPress.com?
  - id: getWpcomV2TelegramBotLocalAgentPoll
    intent: Poll the local Telegram agent
    question: How do I poll the local Telegram agent for messages?
  - id: postWpcomV2TelegramBotLocalAgentRespond
    intent: Respond to a Telegram message
    question: How do I reply to a Telegram message from the local agent?
  - id: getWpcomV2TelegramBotStatus
    intent: Check the Telegram bot status
    question: Is the Telegram bot connected and online?
  - id: postWpcomV2TelegramBotWebhookbyBot
    intent: Set a Telegram bot webhook
    question: How do I send my WordPress.com site's Telegram bot a webhook URL?
  phrasing_ops: 8
  slug: automattic-telegram-bot-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The template-loader API from Automattic — 1 operation(s) for template-loader.
  name: Automattic Template Loader API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteTemplateLoaderbyTemplateType
    intent: Get a site's template loader for a template type
    question: How does WordPress.com load a template for a given template type on my site?
  phrasing_ops: 1
  slug: automattic-template-loader-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The template-parts API from Automattic — 7 operation(s) for template-parts.
  name: Automattic Template Parts API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteTemplateParts
    intent: List a site's template parts
    question: What custom template parts exist on my WordPress.com site?
  - id: postWpV2SitesbyWpcomSiteTemplateParts
    intent: Create a template part
    question: How do I add a reusable template part to my site?
  - id: getWpV2SitesbyWpcomSiteTemplatePartsLookup
    intent: Look up a template part's fallback
    question: Which template part is used when a custom one is missing?
  - id: getWpV2SitesbyWpcomSiteTemplatePartsbyId
    intent: Get a template part
    question: How do I read one template part's content?
  - id: postWpV2SitesbyWpcomSiteTemplatePartsbyId
    intent: Duplicate a template part
    question: How do I duplicate an existing template part?
  - id: putWpV2SitesbyWpcomSiteTemplatePartsbyId
    intent: Replace a template part
    question: How do I overwrite a template part's content in full?
  - id: patchWpV2SitesbyWpcomSiteTemplatePartsbyId
    intent: Update a template part
    question: How do I change the content of an existing template part?
  - id: deleteWpV2SitesbyWpcomSiteTemplatePartsbyId
    intent: Delete a template part
    question: How do I permanently delete a template part?
  phrasing_ops: 14
  slug: automattic-template-parts-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The templates API from Automattic — 7 operation(s) for templates.
  name: Automattic Templates API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteTemplates
    intent: List a site's custom templates
    question: What custom templates are saved on my site?
  - id: postWpV2SitesbyWpcomSiteTemplates
    intent: Create a custom template
    question: How do I save a new custom template on my site?
  - id: getWpV2SitesbyWpcomSiteTemplatesLookup
    intent: Look up a template's fallback
    question: Which template does WordPress fall back to for a given slug?
  - id: getWpV2SitesbyWpcomSiteTemplatesbyId
    intent: Get a custom template
    question: How do I read one custom template by its ID?
  - id: postWpV2SitesbyWpcomSiteTemplatesbyId
    intent: Create a duplicate of a template
    question: How do I duplicate a template with a new slug?
  - id: putWpV2SitesbyWpcomSiteTemplatesbyId
    intent: Replace a custom template
    question: How do I overwrite a custom template's content entirely?
  - id: patchWpV2SitesbyWpcomSiteTemplatesbyId
    intent: Update a custom template
    question: How do I edit the content of an existing custom template?
  - id: deleteWpV2SitesbyWpcomSiteTemplatesbyId
    intent: Delete a custom template
    question: How do I permanently delete a custom template?
  phrasing_ops: 14
  slug: automattic-templates-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The test API from Automattic — 1 operation(s) for test.
  name: Automattic Test API
  phrasing_intents:
  - id: getWpcomV2Test
    intent: Run a test request against the v2 API
    question: Can I ping the wpcom/v2 API to check it's up?
  phrasing_ops: 1
  slug: automattic-test-api
- baseURL: https://public-api.wordpress.com/rest/v1.1
  baseurl_source: declared
  description: The tests API from Automattic — 3 operation(s) for tests.
  name: Automattic Tests API
  phrasing_intents:
  - id: getTestVersionByIdOld
    intent: Get a test version via the old endpoint
    question: Can I fetch a test version using the deprecated old endpoint?
  - id: getTestById
    intent: Get a test object
    question: How do I fetch a test object by ID?
  - id: postTestById
    intent: Post to a test object
    question: How do I send a POST to a test object?
  - id: getTestVersionById
    intent: Get a test version
    question: How do I fetch a test version by ID?
  phrasing_ops: 4
  slug: automattic-tests-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The text-completion API from Automattic — 2 operation(s) for text-completion.
  name: Automattic Text Completion API
  phrasing_intents:
  - id: postWpcomV2TextCompletion
    intent: Complete a text prompt
    question: How do I get a model to finish a prompt I give it?
  - id: getWpcomV2TextCompletionStream
    intent: Stream a text completion
    question: Can I stream a text completion back as it's generated?
  phrasing_ops: 2
  slug: automattic-text-completion-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The theme-headstart API from Automattic — 1 operation(s) for theme-headstart.
  name: Automattic Theme Headstart API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteThemeHeadstart
    intent: Start a theme headstart for a site
    question: How do I kick off a theme headstart for a WordPress.com site?
  phrasing_ops: 1
  slug: automattic-theme-headstart-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The theme-setup API from Automattic — 1 operation(s) for theme-setup.
  name: Automattic Theme Setup API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteThemeSetup
    intent: Set up a theme for a site
    question: How do I install a theme on a WordPress.com site?
  phrasing_ops: 1
  slug: automattic-theme-setup-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The theme-support API from Automattic — 1 operation(s) for theme-support.
  name: Automattic Theme Support API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteThemeSupport
    intent: Get a site's theme support
    question: Which WordPress.com themes does my site support?
  phrasing_ops: 1
  slug: automattic-theme-support-api
- baseURL: https://public-api.wordpress.com/rest/v1.1
  baseurl_source: declared
  description: The themes API from Automattic — 11 operation(s) for themes.
  name: Automattic Themes API
  phrasing_intents:
  - id: getSitesBySiteThemes
    intent: List themes available on a site
    question: Which themes can I install on my WordPress.com site?
  - id: getSitesBySiteThemesMine
    intent: Get the active theme of a site
    question: What theme is currently active on my site?
  - id: postSitesBySiteThemesMine
    intent: Activate a theme on a site
    question: How do I change the theme on my WordPress.com site?
  - id: getThemes
    intent: List all WordPress.com themes
    question: What themes are available on WordPress.com?
  - id: getThemesByThemeSlug
    intent: Get a theme by slug
    question: How do I look up one theme by its slug?
  - id: getWpV2SitesbyWpcomSiteThemes
    intent: List themes assigned to a site (wp/v2)
    question: Which themes are assigned to a site through the wp/v2 endpoint?
  - id: getWpV2SitesbyWpcomSiteThemesbyStylesheet
    intent: Get a site's theme by stylesheet (wp/v2)
    question: How do I find a site's theme by its stylesheet name using wp/v2?
  - id: getWpcomV2SitesbyWpcomSiteThemesActivationHistory
    intent: Get a site's theme activation history
    question: Which themes has my site switched between over time?
  phrasing_ops: 12
  slug: automattic-themes-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The timezones API from Automattic — 1 operation(s) for timezones.
  name: Automattic Timezones API
  phrasing_intents:
  - id: getWpcomV2Timezones
    intent: List timezones
    question: Which timezone names and offsets can I use for my site?
  phrasing_ops: 1
  slug: automattic-timezones-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The titan API from Automattic — 1 operation(s) for titan.
  name: Automattic Titan API
  phrasing_intents:
  - id: getWpcomV2TitanRedirectInfobyMode
    intent: Get redirect info for a Titan mode
    question: What does the Titan redirect info endpoint return for a given mode?
  phrasing_ops: 1
  slug: automattic-titan-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The top-posts API from Automattic — 1 operation(s) for top-posts.
  name: Automattic Top Posts API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteTopPosts
    intent: Get a site's most popular posts
    question: Which posts on my site were most read over a period?
  phrasing_ops: 1
  slug: automattic-top-posts-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The tortuga API from Automattic — 1 operation(s) for tortuga.
  name: Automattic Tortuga API
  phrasing_intents:
  - id: getWpcomV2TortugabyHost
    intent: Get Tortuga data for a host
    question: What does Tortuga return for a given host?
  phrasing_ops: 1
  slug: automattic-tortuga-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The traffic-guide-download API from Automattic — 1 operation(s) for traffic-guide-download.
  name: Automattic Traffic Guide Download API
  phrasing_intents:
  - id: getWpcomV2TrafficGuideDownload
    intent: Download the traffic guide
    question: Where can I download the traffic guide?
  phrasing_ops: 1
  slug: automattic-traffic-guide-download-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The transfer API from Automattic — 1 operation(s) for transfer.
  name: Automattic Transfer API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteTransfer
    intent: Get a site's transfer status
    question: Is my site still in the middle of a transfer?
  - id: postWpcomV2SitesbyWpcomSiteTransfer
    intent: Start a site transfer
    question: How do I begin transferring a site to another user?
  - id: putWpcomV2SitesbyWpcomSiteTransfer
    intent: Replace a site's transfer status
    question: How do I overwrite the transfer status of a site?
  - id: patchWpcomV2SitesbyWpcomSiteTransfer
    intent: Update a site's transfer status
    question: Can I change just one field of a site's transfer status?
  phrasing_ops: 4
  slug: automattic-transfer-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The transients API from Automattic — 1 operation(s) for transients.
  name: Automattic Transients API
  phrasing_intents:
  - id: deleteWpcomV2SitesbyWpcomSiteTransientsbyName
    intent: Delete a site transient
    question: How do I clear a transient from a WordPress.com site?
  phrasing_ops: 1
  slug: automattic-transients-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The trelloCallback API from Automattic — 1 operation(s) for trellocallback.
  name: Automattic Trello Callback API
  phrasing_intents:
  - id: getWpcomV2Trellocallback
    intent: Get the Trello callback settings
    question: Where is the Trello callback URL configured?
  - id: postWpcomV2Trellocallback
    intent: Set the Trello callback URL
    question: How do I point Trello to WordPress.com for webhooks?
  phrasing_ops: 2
  slug: automattic-trellocallback-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The trends-agent API from Automattic — 3 operation(s) for trends-agent.
  name: Automattic Trends Agent API
  phrasing_intents:
  - id: postWpcomV2TrendsAgentIngest
    intent: Ingest new trends data
    question: How do I force the trends agent to re-ingest fresh data?
  - id: postWpcomV2TrendsAgentRunStream
    intent: Run the trends agent on a prompt
    question: Can the trends agent write a trend report from a prompt?
  - id: getWpcomV2TrendsAgentSignals
    intent: List trends signals
    question: What signals does the trends agent use?
  phrasing_ops: 3
  slug: automattic-trends-agent-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The tumblr-smtp API from Automattic — 1 operation(s) for tumblr-smtp.
  name: Automattic Tumblr Smtp API
  phrasing_intents:
  - id: getWpcomV2TumblrSmtpEmailBlockedbyEmail
    intent: Check if an email is blocked from Tumblr SMTP
    question: Is a particular email address blocked from sending through Tumblr SMTP?
  - id: deleteWpcomV2TumblrSmtpEmailBlockedbyEmail
    intent: Unblock an email from Tumblr SMTP
    question: How do I unblock an email address from sending through Tumblr SMTP?
  phrasing_ops: 2
  slug: automattic-tumblr-smtp-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The twilio-notification API from Automattic — 1 operation(s) for twilio-notification.
  name: Automattic Twilio Notification API
  phrasing_intents:
  - id: postWpcomV2TwilioNotification
    intent: Send a Twilio notification
    question: How do I send a text message through Twilio from WordPress.com?
  phrasing_ops: 1
  slug: automattic-twilio-notification-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The twitter API from Automattic — 1 operation(s) for twitter.
  name: Automattic Twitter API
  phrasing_intents:
  - id: getWpcomV2Twitter
    intent: Get a user's Twitter timeline
    question: How do I pull the latest tweets from a Twitter account?
  phrasing_ops: 1
  slug: automattic-twitter-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The typekit-fonts API from Automattic — 5 operation(s) for typekit-fonts.
  name: Automattic Typekit Fonts API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteTypekitFonts
    intent: Create a Typekit kit for a site
    question: How do I add a Typekit kit to my WordPress.com site?
  - id: getWpcomV2SitesbyWpcomSiteTypekitFontsbyDomainPreviewkit
    intent: Preview a Typekit kit for a domain
    question: Can I see how a Typekit kit renders on a specific domain before adding it?
  - id: getWpcomV2SitesbyWpcomSiteTypekitFontsbyFontidFamily
    intent: Get one font family from a Typekit kit
    question: What font families are in a Typekit kit?
  - id: getWpcomV2SitesbyWpcomSiteTypekitFontsbyKitid
    intent: Get a Typekit kit
    question: What families and subset does a Typekit kit use?
  - id: deleteWpcomV2SitesbyWpcomSiteTypekitFontsbyKitid
    intent: Delete a Typekit kit
    question: How do I remove a Typekit kit from my site?
  - id: postWpcomV2SitesbyWpcomSiteTypekitFontsbyKitid
    intent: Update a Typekit kit's domains
    question: Can I change which domains a Typekit kit is served on?
  - id: putWpcomV2SitesbyWpcomSiteTypekitFontsbyKitid
    intent: Replace a Typekit kit
    question: How do I overwrite a Typekit kit's families and subset?
  - id: patchWpcomV2SitesbyWpcomSiteTypekitFontsbyKitid
    intent: Update a Typekit kit's families
    question: Can I change which font families a Typekit kit includes?
  phrasing_ops: 11
  slug: automattic-typekit-fonts-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The types API from Automattic — 2 operation(s) for types.
  name: Automattic Types API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteTypes
    intent: List a site's object types
    question: What object types does a WordPress.com site support?
  - id: getWpV2SitesbyWpcomSiteTypesbyType
    intent: Get a site object type
    question: What does a specific object type on a site define?
  phrasing_ops: 2
  slug: automattic-types-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The ucp API from Automattic — 15 operation(s) for ucp.
  name: Automattic Ucp API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteUcpProxyV1Carts
    intent: Create a UCP cart for a site
    question: How do I create a cart for a site through the UCP proxy?
  - id: getWpcomV2SitesbyWpcomSiteUcpProxyV1CartsbyId
    intent: Get a UCP cart for a site
    question: What is in a UCP cart on a site?
  - id: postWpcomV2SitesbyWpcomSiteUcpProxyV1CartsbyId
    intent: Update a UCP cart for a site
    question: Can I add items to a UCP cart on a site?
  - id: putWpcomV2SitesbyWpcomSiteUcpProxyV1CartsbyId
    intent: Replace a UCP cart for a site
    question: How do I replace all items in a UCP cart on a site?
  - id: patchWpcomV2SitesbyWpcomSiteUcpProxyV1CartsbyId
    intent: Update a UCP cart via the proxy
    question: How do I update a UCP cart through the site's commerce proxy endpoint?
  - id: postWpcomV2SitesbyWpcomSiteUcpProxyV1CartsbyIdCancel
    intent: Cancel a UCP cart for a site
    question: How do I cancel a UCP cart on a site?
  - id: postWpcomV2SitesbyWpcomSiteUcpProxyV1CatalogLookup
    intent: Look up a product in the UCP catalog
    question: How do I look up a product in the UCP catalog for a site?
  - id: postWpcomV2SitesbyWpcomSiteUcpProxyV1CatalogProduct
    intent: Create a product in the UCP catalog
    question: How do I create a product in the UCP catalog for a site?
  phrasing_ops: 24
  slug: automattic-ucp-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The unauth-file-upload API from Automattic — 4 operation(s) for unauth-file-upload.
  name: Automattic Unauth File Upload API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteUnauthFileUpload
    intent: Upload a file to a site without auth
    question: How do I upload a file to a WordPress.com site without logging in?
  - id: postWpcomV2SitesbyWpcomSiteUnauthFileUploadRemove
    intent: Remove an unauthenticated file upload
    question: How do I delete a file from an unauthenticated upload?
  - id: postWpcomV2SitesbyWpcomSiteUnauthFileUploadToken
    intent: Get a temporary upload token for a site
    question: How do I get a JWT upload token for a WordPress.com site?
  - id: getWpcomV2SitesbyWpcomSiteUnauthFileUploadbyFileId
    intent: Check an unauthenticated file upload
    question: Has an unauthenticated file upload finished?
  phrasing_ops: 4
  slug: automattic-unauth-file-upload-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The update-schedules API from Automattic — 5 operation(s) for update-schedules.
  name: Automattic Update Schedules API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteUpdateSchedules
    intent: List update schedules for a site
    question: Which plugins and themes are scheduled to update on my site?
  - id: postWpcomV2SitesbyWpcomSiteUpdateSchedules
    intent: Schedule plugin and theme updates
    question: How do I schedule a plugin update for a site?
  - id: getWpcomV2SitesbyWpcomSiteUpdateSchedulesCapabilities
    intent: Check update schedule capabilities for a site
    question: Which update schedule types can I use on my site?
  - id: getWpcomV2SitesbyWpcomSiteUpdateSchedulesbyScheduleId
    intent: Get one update schedule
    question: What plugins and themes does a specific update schedule cover?
  - id: postWpcomV2SitesbyWpcomSiteUpdateSchedulesbyScheduleId
    intent: Schedule plugins or themes for automatic updates
    question: How do I schedule a theme update for my site?
  - id: putWpcomV2SitesbyWpcomSiteUpdateSchedulesbyScheduleId
    intent: Replace an update schedule
    question: How do I overwrite an existing update schedule?
  - id: patchWpcomV2SitesbyWpcomSiteUpdateSchedulesbyScheduleId
    intent: Change an update schedule
    question: How do I change the plugins on an existing update schedule?
  - id: deleteWpcomV2SitesbyWpcomSiteUpdateSchedulesbyScheduleId
    intent: Delete an update schedule
    question: How do I remove a scheduled update?
  phrasing_ops: 15
  slug: automattic-update-schedules-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The upgrades API from Automattic — 1 operation(s) for upgrades.
  name: Automattic Upgrades API
  phrasing_intents:
  - id: getWpcomV2UpgradesbySubscriptionIdCancelFeatures
    intent: List features a subscription will lose if canceled
    question: Which features would a site lose if I canceled its plan?
  phrasing_ops: 1
  slug: automattic-upgrades-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The user-type API from Automattic — 1 operation(s) for user-type.
  name: Automattic User Type API
  phrasing_intents:
  - id: postWpcomV2SitesbyWpcomSiteUserType
    intent: Create a site's user type
    question: Can I set a user type on a new site?
  - id: putWpcomV2SitesbyWpcomSiteUserType
    intent: Set a site's user type
    question: How do I change a site's user type to a different type?
  - id: patchWpcomV2SitesbyWpcomSiteUserType
    intent: Update a site's user type
    question: How do I change just the user type of an existing site?
  phrasing_ops: 3
  slug: automattic-user-type-api
- baseURL: https://public-api.wordpress.com/rest/v1.1
  baseurl_source: declared
  description: The users API from Automattic — 27 operation(s) for users.
  name: Automattic Users API
  phrasing_intents:
  - id: getMe
    intent: Get my own user profile
    question: How do I see my own user profile on WordPress.com?
  - id: getMeBillingHistory
    intent: View my billing history and upcoming charges
    question: What has my account been charged recently and what is coming up?
  - id: getMeConnectedApplications
    intent: List my connected applications
    question: Which third-party apps have I connected to my account?
  - id: getMeConnectedApplicationsById
    intent: Get one connected application
    question: How do I look up a single connected app by its ID?
  - id: postMeConnectedApplicationsByIdDelete
    intent: Revoke a connected application's access
    question: How do I disconnect an app I no longer use?
  - id: getMeLikes
    intent: List the posts I've liked
    question: Which posts have I liked?
  - id: getMePreferences
    intent: Get my Calypso preferences
    question: What Calypso preferences are set for my account?
  - id: postMePreferences
    intent: Update my Calypso preferences
    question: How do I change my Calypso preferences?
  phrasing_ops: 38
  slug: automattic-users-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The verticals API from Automattic — 5 operation(s) for verticals.
  name: Automattic Verticals API
  phrasing_intents:
  - id: getWpcomV2Verticals
    intent: List site verticals
    question: What verticals are available for a new site?
  - id: getWpcomV2VerticalsPrompt
    intent: Get a vertical prompt
    question: What prompt does a vertical use?
  - id: getWpcomV2VerticalsbyVerticalIdImages
    intent: Get images for a vertical
    question: What images come with a vertical?
  - id: getWpcomV2VerticalsbyVerticalIdTemplates
    intent: List templates for a vertical
    question: Which templates does a vertical offer?
  - id: getWpcomV2VerticalsbyVerticalIdTemplatesbyTemplateSlug
    intent: Get one template of a vertical
    question: Can I fetch a single template by slug?
  phrasing_ops: 5
  slug: automattic-verticals-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The vibehost API from Automattic — 3 operation(s) for vibehost.
  name: Automattic Vibehost API
  phrasing_intents:
  - id: getWpcomV2Vibehost
    intent: Get Vibehost settings
    question: What Vibehost settings are configured for my site?
  - id: postWpcomV2Vibehost
    intent: Validate and apply a Vibehost blueprint
    question: How do I validate a Vibehost blueprint before applying it?
  - id: getWpcomV2VibehostExport
    intent: Export Vibehost site data
    question: How do I export my Vibehost site data?
  - id: postWpcomV2VibehostUpdate
    intent: Validate and apply a Vibehost blueprint update
    question: How do I validate a Vibehost blueprint update?
  phrasing_ops: 4
  slug: automattic-vibehost-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The videopress API from Automattic — 9 operation(s) for videopress.
  name: Automattic Videopress API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteVideopressCaptionTracks
    intent: List caption tracks for a video
    question: What captions are attached to a VideoPress video?
  - id: postWpcomV2SitesbyWpcomSiteVideopressCaptionTracks
    intent: Add a caption track to a video
    question: How do I upload a new caption track to a VideoPress video?
  - id: postWpcomV2SitesbyWpcomSiteVideopressCaptionTracksbyId
    intent: Update a caption track by ID
    question: Can I change the language of a caption track I already uploaded?
  - id: putWpcomV2SitesbyWpcomSiteVideopressCaptionTracksbyId
    intent: Replace a caption track
    question: Can I overwrite an existing caption track on a video?
  - id: patchWpcomV2SitesbyWpcomSiteVideopressCaptionTracksbyId
    intent: Edit a caption track
    question: Can I change the language of a caption track without replacing it?
  - id: deleteWpcomV2SitesbyWpcomSiteVideopressCaptionTracksbyId
    intent: Delete a VideoPress caption track
    question: How do I remove a subtitle track from a VideoPress video?
  - id: postWpcomV2SitesbyWpcomSiteVideopressMeta
    intent: Create video metadata for a video
    question: Can I add a description and caption to a video I just uploaded?
  - id: putWpcomV2SitesbyWpcomSiteVideopressMeta
    intent: Set video metadata for a video
    question: How do I set the title, description and privacy of a VideoPress video?
  phrasing_ops: 27
  slug: automattic-videopress-api
- baseURL: https://public-api.wordpress.com/rest/v1.1
  baseurl_source: declared
  description: The videos API from Automattic — 7 operation(s) for videos.
  name: Automattic Videos API
  phrasing_intents:
  - id: getVideosByGuid
    intent: Get a VideoPress video's metadata
    question: What metadata is stored for a VideoPress video?
  - id: getVideosByGuidChapters
    intent: Get the chapters of a VideoPress video
    question: What chapters are set on a VideoPress video?
  - id: getVideosByGuidPlaylistByFormat
    intent: Get a VideoPress video's playlist
    question: Can I get a VideoPress video's adaptive playlist?
  - id: getVideosByGuidPoster
    intent: Get a VideoPress video's poster image
    question: What is the poster image of a VideoPress video?
  - id: postVideosByGuidPoster
    intent: Upload a poster for a VideoPress video
    question: How do I set a custom thumbnail for a VideoPress video?
  - id: postVideosByGuidTracks
    intent: Upload a subtitle track for a VideoPress video
    question: How do I add subtitles to a VideoPress video?
  - id: postVideosByGuidTracksDelete
    intent: Delete a subtitle track from a VideoPress video
    question: How do I remove subtitles from a VideoPress video?
  - id: postWpcomV2Videos
    intent: Create a VideoPress video
    question: How do I create a new VideoPress video?
  phrasing_ops: 10
  slug: automattic-videos-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The view-config API from Automattic — 1 operation(s) for view-config.
  name: Automattic View Config API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteViewConfig
    intent: Get a site's view configuration
    question: What view settings does a WordPress.com site use?
  phrasing_ops: 1
  slug: automattic-view-config-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The vip API from Automattic — 2 operation(s) for vip.
  name: Automattic Vip API
  phrasing_intents:
  - id: getWpcomV2VipCsServicesPerfEdgeCacheStats
    intent: Get edge cache hit stats for a URL
    question: What percentage of requests to a URL are served from the VIP edge cache?
  - id: getWpcomV2VipCsServicesPerfUpstreamResponseTime
    intent: Get upstream response time for a URL
    question: How long does it take the origin server to respond to a request for a URL?
  phrasing_ops: 2
  slug: automattic-vip-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The vouchers API from Automattic — 3 operation(s) for vouchers.
  name: Automattic Vouchers API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteVouchers
    intent: List a site's vouchers
    question: What gift vouchers have been issued to a site?
  - id: getWpcomV2SitesbyWpcomSiteVouchersbyType
    intent: Get a site's vouchers of one type
    question: Can I see only the gift cards on a site?
  - id: postWpcomV2SitesbyWpcomSiteVouchersbyTypeAssign
    intent: Assign a voucher to a user
    question: How do I assign a gift voucher to a customer?
  - id: putWpcomV2SitesbyWpcomSiteVouchersbyTypeAssign
    intent: Replace a voucher's assigned user
    question: How do I reassign a gift voucher to a different user?
  - id: patchWpcomV2SitesbyWpcomSiteVouchersbyTypeAssign
    intent: Change a voucher's assigned user
    question: Can I change who a gift voucher is assigned to?
  phrasing_ops: 5
  slug: automattic-vouchers-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The waf-rules API from Automattic — 1 operation(s) for waf-rules.
  name: Automattic Waf Rules API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteWafRules
    intent: List a site's WAF rules
    question: What web application firewall rules are configured on my site?
  phrasing_ops: 1
  slug: automattic-waf-rules-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The wc API from Automattic — 20 operation(s) for wc.
  name: Automattic Wc API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteWcMetaConnectionConnect
    intent: Connect a site to a WooCommerce store
    question: How do I connect my WordPress.com site to a WooCommerce store?
  - id: getWpcomV2SitesbyWpcomSiteWcMetaConnectionDisconnect
    intent: Disconnect a WooCommerce store connection
    question: How do I disconnect my site from a WooCommerce store?
  - id: getWpcomV2SitesbyWpcomSiteWcMetaConnectionStatus
    intent: Check a WooCommerce store connection status
    question: Is my site still connected to the WooCommerce store?
  - id: getWpcomV2SitesbyWpcomSiteWcMetaProductsProductsTokenCsv
    intent: Download a WooCommerce product export CSV
    question: How do I export my WooCommerce products as a CSV?
  - id: getWpcomV2SitesbyWpcomSiteWcMetabyServicebyPath
    intent: Read a WooCommerce store API endpoint
    question: Can I read data from my WooCommerce store through the site connection?
  - id: postWpcomV2SitesbyWpcomSiteWcMetabyServicebyPath
    intent: Create WooCommerce store data
    question: How do I create a product or order on my WooCommerce store?
  - id: deleteWpcomV2SitesbyWpcomSiteWcMetabyServicebyPath
    intent: Delete WooCommerce store data
    question: How do I delete an order or product from my WooCommerce store?
  - id: getWpcomV2SitesbyWpcomSiteWcPartnersbyPartnerRemoteSiteStatus
    intent: Check a partner's remote site status
    question: Is a partner's remote site still connected?
  phrasing_ops: 28
  slug: automattic-wc-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The wcai-pa API from Automattic — 6 operation(s) for wcai-pa.
  name: Automattic Wcai Pa API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteWcaiPaOverview
    intent: Get the WCAI content assistant overview
    question: What does the WCAI content assistant see at a glance for my site?
  - id: getWpcomV2SitesbyWpcomSiteWcaiPaSuggestions
    intent: List WCAI content assistant suggestions
    question: What content suggestions has the WCAI assistant made for my site?
  - id: getWpcomV2SitesbyWpcomSiteWcaiPaSuggestionsReviewed
    intent: List WCAI site suggestions reviewed
    question: What site suggestions has WCAI reviewed for my site?
  - id: getWpcomV2SitesbyWpcomSiteWcaiPaSuggestionsbyId
    intent: Get one WCAI content suggestion
    question: What does a specific WCAI content suggestion say?
  - id: postWpcomV2SitesbyWpcomSiteWcaiPaSuggestionsbyId
    intent: Approve or reject a WCAI content suggestion
    question: How do I accept a WCAI content suggestion?
  - id: getWpcomV2SitesbyWpcomSiteWcaiPaToneFeel
    intent: Get the WCAI tone feel setting
    question: What tone feel is the WCAI assistant set to for my site?
  - id: postWpcomV2SitesbyWpcomSiteWcaiPaToneFeel
    intent: Set the WCAI tone feel
    question: How do I change the tone feel the WCAI assistant uses?
  - id: postWpcomV2SitesbyWpcomSiteWcaiPaToneFeelAnalysis
    intent: Analyze sample content for tone feel
    question: How would the WCAI tone feel analyzer rate a sample of my content?
  phrasing_ops: 9
  slug: automattic-wcai-pa-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The wcbazaar API from Automattic — 9 operation(s) for wcbazaar.
  name: Automattic Wcbazaar API
  phrasing_intents:
  - id: getWpcomV2WcbazaarCategoriesConfig
    intent: List product categories for the WCBazaar
    question: What product categories and their configuration does the WCBazaar support?
  - id: getWpcomV2WcbazaarCategory
    intent: List products in a WCBazaar category
    question: How do I browse products in a specific WCBazaar category?
  - id: getWpcomV2WcbazaarDoc
    intent: Get a WCBazaar product listing for a post
    question: How do I get the product listing for a post on my blog?
  - id: getWpcomV2WcbazaarDocs
    intent: Get several WCBazaar product listings by ID
    question: Can I fetch multiple product listings at once by their IDs?
  - id: getWpcomV2WcbazaarRecommendedForYou
    intent: Get products recommended for me
    question: What products does WCBazaar recommend for me?
  - id: getWpcomV2WcbazaarSearch
    intent: Search WCBazaar products
    question: How do I search WCBazaar products by keyword?
  - id: getWpcomV2WcbazaarShowcase
    intent: Show products in a category's showcase
    question: How do I see the products featured in a category's showcase?
  - id: getWpcomV2WcbazaarStores
    intent: List WCBazaar stores
    question: Which stores sell products on WCBazaar?
  phrasing_ops: 9
  slug: automattic-wcbazaar-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The wccom API from Automattic — 4 operation(s) for wccom.
  name: Automattic Wccom API
  phrasing_intents:
  - id: postWpcomV2WccomHappinessRefreshSsr
    intent: Refresh a site's SSR for happiness
    question: How do I force a fresh server-side render of a site for the happiness team?
  - id: getWpcomV2WccomHappinessSsrUrl
    intent: Get a site's SSR URL for happiness
    question: Where can the happiness team get a server-side render of a site?
  - id: getWpcomV2WccomHappinessUserChatToken
    intent: Get a chat token for the happiness team
    question: How does a user get a chat token for the happiness team?
  - id: getWpcomV2WccomHappinessVendors
    intent: List happiness team vendors
    question: Which vendors does the happiness team work with?
  phrasing_ops: 4
  slug: automattic-wccom-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The webhook-airtable-create API from Automattic — 3 operation(s) for webhook-airtable-create.
  name: Automattic Webhook Airtable Create API
  phrasing_intents:
  - id: postWpcomV2WebhookAirtableCreate
    intent: Create a webhook to Airtable
    question: How do I publish a new Airtable webhook?
  - id: postWpcomV2WebhookAirtableCreateCreateWebhook
    intent: Create an Airtable webhook for new records
    question: How do I create a webhook that posts new Airtable records to a URL?
  - id: postWpcomV2WebhookAirtableCreatePatch
    intent: Update Airtable records via a webhook (POST)
    question: Can I POST Airtable record updates through the webhook endpoint?
  - id: putWpcomV2WebhookAirtableCreatePatch
    intent: Update Airtable records via a webhook
    question: How do I update existing Airtable records through the webhook?
  - id: patchWpcomV2WebhookAirtableCreatePatch
    intent: Update Airtable records via a webhook (PATCH)
    question: How do I patch Airtable records through the webhook with a PATCH request?
  phrasing_ops: 5
  slug: automattic-webhook-airtable-create-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The whats-new API from Automattic — 2 operation(s) for whats-new.
  name: Automattic Whats New API
  phrasing_intents:
  - id: getWpcomV2WhatsNewList
    intent: List what's new announcements
    question: What's new in the WordPress.com app?
  - id: getWpcomV2WhatsNewSeenAnnouncementIds
    intent: List announcements I've seen
    question: Which what's new announcements have I already seen?
  - id: postWpcomV2WhatsNewSeenAnnouncementIds
    intent: Mark what's new announcements as seen
    question: How do I mark what's new announcements as seen?
  phrasing_ops: 3
  slug: automattic-whats-new-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The widget-modules API from Automattic — 1 operation(s) for widget-modules.
  name: Automattic Widget Modules API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteWidgetModules
    intent: List widget modules for a site
    question: Which widget modules are available for my site?
  phrasing_ops: 1
  slug: automattic-widget-modules-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The widget-types API from Automattic — 4 operation(s) for widget-types.
  name: Automattic Widget Types API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteWidgetTypes
    intent: List a site's widget types
    question: Which widget types can I add to my WordPress.com site?
  - id: getWpV2SitesbyWpcomSiteWidgetTypesbyId
    intent: Get one widget type
    question: What settings does a specific widget type expect?
  - id: postWpV2SitesbyWpcomSiteWidgetTypesbyIdEncode
    intent: Encode widget form data into instance settings
    question: How do I turn widget form data into instance settings?
  - id: postWpV2SitesbyWpcomSiteWidgetTypesbyIdRender
    intent: Render a widget type instance
    question: Can I preview how a widget type renders with given settings?
  phrasing_ops: 4
  slug: automattic-widget-types-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The widgets API from Automattic — 2 operation(s) for widgets.
  name: Automattic Widgets API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteWidgets
    intent: List widgets on a site
    question: Which widgets are on my WordPress.com site?
  - id: postWpV2SitesbyWpcomSiteWidgets
    intent: Add a widget to a sidebar
    question: How do I add a new widget to a sidebar?
  - id: getWpV2SitesbyWpcomSiteWidgetsbyId
    intent: Get a widget
    question: What type and instance does a specific widget have?
  - id: postWpV2SitesbyWpcomSiteWidgetsbyId
    intent: Update a widget with form data
    question: How do I update a widget that doesn't support instance settings?
  - id: putWpV2SitesbyWpcomSiteWidgetsbyId
    intent: Replace a widget
    question: Can I overwrite a widget's type and settings in one call?
  - id: patchWpV2SitesbyWpcomSiteWidgetsbyId
    intent: Update a widget's instance
    question: Can I change just a widget's instance settings?
  - id: deleteWpV2SitesbyWpcomSiteWidgetsbyId
    intent: Remove a widget
    question: How do I remove a widget from a sidebar?
  phrasing_ops: 7
  slug: automattic-widgets-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The woo API from Automattic — 3 operation(s) for woo.
  name: Automattic Woo API
  phrasing_intents:
  - id: getWpcomV2WooAddressAutocompleteMap
    intent: Get WooCommerce address autocomplete map
    question: Can WooCommerce return autocomplete suggestions for addresses from a token and location list?
  - id: getWpcomV2WooAddressAutocompleteSearch
    intent: Autocomplete an address
    question: How do I suggest addresses as a user types a shipping address?
  - id: getWpcomV2WooAddressAutocompleteSelect
    intent: Select an address from autocomplete suggestions
    question: How do I pick a suggested address once the user selects it?
  phrasing_ops: 3
  slug: automattic-woo-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The woo-mobile-ai API from Automattic — 1 operation(s) for woo-mobile-ai.
  name: Automattic Woo Mobile AI API
  phrasing_intents:
  - id: postWpcomV2WooMobileAiChatCompletions
    intent: Chat with the WooCommerce AI assistant
    question: Can my WooCommerce mobile app send messages to an AI assistant?
  phrasing_ops: 1
  slug: automattic-woo-mobile-ai-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The woocommerce API from Automattic — 5 operation(s) for woocommerce.
  name: Automattic Woocommerce API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteWoocommerceActiveTheme
    intent: Get the active WooCommerce theme
    question: Which WooCommerce theme is active on my site?
  - id: getWpcomV2SitesbyWpcomSiteWoocommercePaymentMethods
    intent: List WooCommerce payment methods
    question: Which payment methods are enabled on my store?
  - id: postWpcomV2SitesbyWpcomSiteWoocommerceStoreApiCheckout
    intent: Complete a Store API checkout
    question: How do I charge a customer through the Store API checkout?
  - id: getWpcomV2WoocommerceCountriesRegions
    intent: List WooCommerce countries and regions
    question: What countries and regions does WooCommerce support?
  - id: getWpcomV2WoocommerceStripeRemoteConfig
    intent: Get Stripe remote config for WooCommerce
    question: What Stripe remote config does WooCommerce use?
  phrasing_ops: 5
  slug: automattic-woocommerce-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The wordads API from Automattic — 5 operation(s) for wordads.
  name: Automattic Wordads API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteWordadsSiteInfo
    intent: Get WordAds site info for a site
    question: How do I see WordAds earnings and settings for my site?
  - id: getWpcomV2WordadsRedirect
    intent: Redirect a WordAds click
    question: How do I track a WordAds click through a redirect?
  - id: postWpcomV2WordadsSendEmail
    intent: Send an email to a WordAds contact
    question: How do I email a WordAds contact from my site?
  - id: postWpcomV2WordadsSendGuidesEmail
    intent: Send a WordAds guides email
    question: How do I send a WordAds guide email to a user?
  - id: postWpcomV2WordadsSendNotification
    intent: Send a WordAds notification
    question: How do I notify a user about a WordAds campaign?
  phrasing_ops: 5
  slug: automattic-wordads-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The wordcamp-coupons API from Automattic — 1 operation(s) for wordcamp-coupons.
  name: Automattic Wordcamp Coupons API
  phrasing_intents:
  - id: postWpcomV2WordcampCoupons
    intent: Redeem a WordCamp coupon
    question: How do I redeem a WordCamp coupon code for an email?
  phrasing_ops: 1
  slug: automattic-wordcamp-coupons-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The work-with-us API from Automattic — 2 operation(s) for work-with-us.
  name: Automattic Work With Us API
  phrasing_intents:
  - id: getWpcomV2WorkWithUs
    intent: List work-with-us form fields
    question: What fields does the WordPress.com work-with-us form have?
  - id: getWpcomV2WorkWithUsNames
    intent: List work-with-us form field names only
    question: Which field names does the work-with-us form use?
  phrasing_ops: 2
  slug: automattic-work-with-us-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The wp-abilities API from Automattic — 5 operation(s) for wp-abilities.
  name: Automattic Wp Abilities API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteWpAbilitiesV1Abilities
    intent: List a site's abilities
    question: What abilities does a WordPress.com site have available?
  - id: getWpV2SitesbyWpcomSiteWpAbilitiesV1AbilitiesbyName
    intent: Get one ability
    question: What does a specific ability on my site do?
  - id: getWpV2SitesbyWpcomSiteWpAbilitiesV1AbilitiesbyNameRun
    intent: Preview running an ability
    question: Can I preview what an ability would return before running it?
  - id: postWpV2SitesbyWpcomSiteWpAbilitiesV1AbilitiesbyNameRun
    intent: Run an ability (POST)
    question: Can I pass input to an ability when I run it?
  - id: putWpV2SitesbyWpcomSiteWpAbilitiesV1AbilitiesbyNameRun
    intent: Run an ability (PUT)
    question: Can I run an ability with a PUT request?
  - id: patchWpV2SitesbyWpcomSiteWpAbilitiesV1AbilitiesbyNameRun
    intent: Update an ability run
    question: Can I change an ability run after it started?
  - id: deleteWpV2SitesbyWpcomSiteWpAbilitiesV1AbilitiesbyNameRun
    intent: Cancel an ability run
    question: Can I cancel an ability that is still running?
  - id: getWpV2SitesbyWpcomSiteWpAbilitiesV1Categories
    intent: List ability categories
    question: What ability categories exist on my site?
  phrasing_ops: 9
  slug: automattic-wp-abilities-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The wp-admin-sidebar API from Automattic — 1 operation(s) for wp-admin-sidebar.
  name: Automattic Wp Admin Sidebar API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteWpAdminSidebarLayout
    intent: Get the admin sidebar layout for a site
    question: What does the WordPress admin sidebar look like for my site?
  - id: postWpcomV2SitesbyWpcomSiteWpAdminSidebarLayout
    intent: Set the admin sidebar layout for a site
    question: How do I change the admin sidebar layout on my site?
  phrasing_ops: 2
  slug: automattic-wp-admin-sidebar-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The wp_guideline_type API from Automattic — 2 operation(s) for wp_guideline_type.
  name: Automattic Wp Guideline Type API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteWpGuidelineType
    intent: List guideline types on a site
    question: What guideline types are defined on my WordPress.com site?
  - id: postWpV2SitesbyWpcomSiteWpGuidelineType
    intent: Create a guideline type on a site
    question: How do I add a new guideline type to a site?
  - id: getWpV2SitesbyWpcomSiteWpGuidelineTypebyId
    intent: Get a guideline type on a site
    question: What is the parent and description of one guideline type?
  - id: postWpV2SitesbyWpcomSiteWpGuidelineTypebyId
    intent: Update a guideline type on a site
    question: Can I change a guideline type's description with a POST?
  - id: putWpV2SitesbyWpcomSiteWpGuidelineTypebyId
    intent: Replace a guideline type on a site
    question: How do I overwrite a guideline type's name and description?
  - id: patchWpV2SitesbyWpcomSiteWpGuidelineTypebyId
    intent: Edit a guideline type on a site
    question: Can I change just the description of a guideline type?
  - id: deleteWpV2SitesbyWpcomSiteWpGuidelineTypebyId
    intent: Delete a guideline type on a site
    question: How do I remove a guideline type from a site?
  phrasing_ops: 7
  slug: automattic-wp-guideline-type-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The wp_knowledge_type API from Automattic — 2 operation(s) for wp_knowledge_type.
  name: Automattic Wp Knowledge Type API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteWpKnowledgeType
    intent: List knowledge type terms on a site
    question: How do I list the knowledge type terms on a WordPress.com site?
  - id: postWpV2SitesbyWpcomSiteWpKnowledgeType
    intent: Create a knowledge type term
    question: How do I add a new knowledge type term to a site?
  - id: getWpV2SitesbyWpcomSiteWpKnowledgeTypebyId
    intent: Get a knowledge type term
    question: How do I look up one knowledge type term by ID?
  - id: postWpV2SitesbyWpcomSiteWpKnowledgeTypebyId
    intent: Update a knowledge type term with a POST
    question: Is there a POST method for updating a knowledge type term?
  - id: putWpV2SitesbyWpcomSiteWpKnowledgeTypebyId
    intent: Replace a knowledge type term
    question: How do I overwrite a knowledge type term's name and description?
  - id: patchWpV2SitesbyWpcomSiteWpKnowledgeTypebyId
    intent: Update a knowledge type term
    question: How do I change just the description of a knowledge type term?
  - id: deleteWpV2SitesbyWpcomSiteWpKnowledgeTypebyId
    intent: Delete a knowledge type term
    question: How do I delete a knowledge type term from a site?
  phrasing_ops: 7
  slug: automattic-wp-knowledge-type-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The wp_pattern_category API from Automattic — 2 operation(s) for wp_pattern_category.
  name: Automattic Wp Pattern Category API
  phrasing_intents:
  - id: getWpV2SitesbyWpcomSiteWpPatternCategory
    intent: List pattern categories on a site
    question: What pattern categories are defined on my WordPress.com site?
  - id: postWpV2SitesbyWpcomSiteWpPatternCategory
    intent: Create a pattern category
    question: How do I create a new pattern category on my site?
  - id: getWpV2SitesbyWpcomSiteWpPatternCategorybyId
    intent: Get a pattern category
    question: What name and slug does a pattern category have?
  - id: postWpV2SitesbyWpcomSiteWpPatternCategorybyId
    intent: Create a pattern category
    question: How do I create a new category for block patterns on my site?
  - id: putWpV2SitesbyWpcomSiteWpPatternCategorybyId
    intent: Replace a pattern category
    question: How do I overwrite a pattern category's name and slug?
  - id: patchWpV2SitesbyWpcomSiteWpPatternCategorybyId
    intent: Update a pattern category
    question: Can I rename an existing pattern category?
  - id: deleteWpV2SitesbyWpcomSiteWpPatternCategorybyId
    intent: Delete a pattern category
    question: How do I delete a pattern category from my site?
  phrasing_ops: 7
  slug: automattic-wp-pattern-category-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The wp-v2 API from Automattic — 2 operation(s) for wp-v2.
  name: Automattic Wp V2 API
  phrasing_intents:
  - id: getWpV2
    intent: List WordPress.com site endpoints
    question: Which endpoints does the WordPress.com REST API expose for my site?
  - id: getWpV2SitesbyWpcomSite
    intent: Get a WordPress.com site's endpoints
    question: What endpoints does a particular WordPress.com site expose?
  phrasing_ops: 2
  slug: automattic-wp-v2-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The Wpcom API from Automattic — 3 operation(s) for wpcom.
  name: Automattic Wpcom API
  phrasing_intents:
  - id: getSites
    intent: List sites with the AI plugin
    question: Which of my sites have the AI plugin enabled?
  - id: getPosts
    intent: List a site's AI-generated posts
    question: What AI-generated posts exist on my site?
  - id: createPost
    intent: Create an AI-generated blog post
    question: How do I generate a blog post with the AI plugin?
  - id: getPost
    intent: Get an AI-generated post
    question: Can I read one AI-generated post by its ID?
  phrasing_ops: 4
  slug: automattic-wpcom-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The wpcom-v2 API from Automattic — 2 operation(s) for wpcom-v2.
  name: Automattic Wpcom V2 API
  phrasing_intents:
  - id: getWpcomV2
    intent: Get the wpcom/v2 root
    question: What does the wpcom/v2 namespace return?
  - id: getWpcomV2SitesbyWpcomSite
    intent: Get a site in the wpcom/v2 namespace
    question: How do I read a site's details through wpcom/v2?
  phrasing_ops: 2
  slug: automattic-wpcom-v2-api
- baseURL: https://public-api.wordpress.com/rest/v1.1
  baseurl_source: declared
  description: The wrangler API from Automattic — 2 operation(s) for wrangler.
  name: Automattic Wrangler API
  phrasing_intents:
  - id: getWranglerData
    intent: Take the data wrangler test
    question: Can I take the data wrangler test?
  - id: postWranglerDataAnswer
    intent: Submit an answer to the data wrangler test
    question: How do I submit my answer to the wrangler test?
  phrasing_ops: 2
  slug: automattic-wrangler-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The xposts API from Automattic — 1 operation(s) for xposts.
  name: Automattic Xposts API
  phrasing_intents:
  - id: getWpcomV2SitesbyWpcomSiteXposts
    intent: List cross-posted content for a site
    question: Which posts have been cross-posted to other sites on my WordPress.com site?
  phrasing_ops: 1
  slug: automattic-xposts-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The zendesk API from Automattic — 1 operation(s) for zendesk.
  name: Automattic Zendesk API
  phrasing_intents:
  - id: postWpcomV2ZendeskTriagebyHandler
    intent: Send a support ticket to a Zendesk handler
    question: How do I route a WordPress.com support ticket to a specific Zendesk handler?
  phrasing_ops: 1
  slug: automattic-zendesk-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The zendesk-notification API from Automattic — 9 operation(s) for zendesk-notification.
  name: Automattic Zendesk Notification API
  phrasing_intents:
  - id: postWpcomV2ZendeskNotificationA8CMessage
    intent: Send a message to A8C Zendesk
    question: How do I send a message to the A8C support team through Zendesk?
  - id: postWpcomV2ZendeskNotificationA8CTicket
    intent: Create an A8C Zendesk ticket
    question: How do I open a new Zendesk ticket for A8C?
  - id: postWpcomV2ZendeskNotificationA8CUserCreated
    intent: Notify A8C Zendesk of a user creation
    question: How do I tell A8C Zendesk a user was created?
  - id: postWpcomV2ZendeskNotificationA8CUserDeleted
    intent: Notify A8C Zendesk of a user deletion
    question: How do I tell A8C Zendesk a user was deleted?
  - id: postWpcomV2ZendeskNotificationA8CUserExternalIdChanged
    intent: Notify A8C Zendesk of a user external ID change
    question: How do I tell A8C Zendesk a user's external ID changed?
  - id: postWpcomV2ZendeskNotificationTumblrMessage
    intent: Notify Zendesk about a Tumblr message
    question: How do I send a notification from WordPress.com to Zendesk about a Tumblr post?
  - id: postWpcomV2ZendeskNotificationTumblrTos
    intent: Notify Tumblr Zendesk of a ToS violation
    question: How do I tell Tumblr Zendesk a user violated the Terms of Service?
  - id: postWpcomV2ZendeskNotificationWoothemesAiReply
    intent: Send an AI reply to a Woothemes Zendesk ticket
    question: How do I send an AI-generated reply to a Woothemes Zendesk ticket?
  phrasing_ops: 9
  slug: automattic-zendesk-notification-api
- baseURL: https://public-api.wordpress.com
  baseurl_source: contract
  description: The zendesk-notification-staging API from Automattic — 1 operation(s) for zendesk-notification-staging.
  name: Automattic Zendesk Notification Staging API
  phrasing_intents:
  - id: postWpcomV2ZendeskNotificationStagingTicket
    intent: Send a Zendesk ticket to staging
    question: Can I send a Zendesk ticket to the staging system for testing?
  phrasing_ops: 1
  slug: automattic-zendesk-notification-staging-api
- baseURL: https://public-api.wordpress.com/wpcom/v2/mcp/v1
  baseurl_source: declared
  description: The oauth2 API from Automattic — 1 operation(s) for oauth2.
  name: Automattic Oauth2 API
  phrasing_intents:
  - id: getWpcomV2Oauth2ClientDatabyClientId
    intent: Get OAuth2 client data
    question: How do I look up an OAuth2 client's data by its client ID?
  phrasing_ops: 1
  slug: automattic-oauth2-api
artifact_total: 408
asyncapis:
- description: ''
  name: Automattic Wordpress Com Webhooks
  slug: automattic-wordpress-com-webhooks
collections:
- collection_type: open
  name: Akismet API
  slug: open-automattic-akismet
- collection_type: open
  name: WordPress.com REST API v1.1
  slug: open-automattic-wordpress-com-rest-v1-1
- collection_type: open
  name: WordPress.com REST API v1.2
  slug: open-automattic-wordpress-com-rest-v1-2
- collection_type: open
  name: WordPress.com REST API v1.3
  slug: open-automattic-wordpress-com-rest-v1-3
- collection_type: open
  name: WordPress.com REST API — wp/v2 namespace
  slug: open-automattic-wordpress-com-wp-v2
- collection_type: open
  name: WordPress.com REST API — wpcom/v2 namespace
  slug: open-automattic-wordpress-com-wpcom-v2
common:
- group: commercial
  href: https://artifacts.apis.io/automattic/plans/automattic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/automattic-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://automattic.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://automattic.com/feed/
- group: other
  href: https://artifacts.apis.io/automattic/overlays/automattic-wordpress-com-rest-v1-1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/automattic-wordpress-com-rest-v1-1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/automattic/overlays/automattic-wordpress-com-rest-v1-2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/automattic-wordpress-com-rest-v1-2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/automattic/overlays/automattic-wordpress-com-rest-v1-3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/automattic-wordpress-com-rest-v1-3-overlay.yaml
- group: other
  href: https://artifacts.apis.io/automattic/overlays/automattic-wordpress-com-wp-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/automattic-wordpress-com-wp-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/automattic/overlays/automattic-wordpress-com-wpcom-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/automattic-wordpress-com-wpcom-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/automattic/overlays/automattic-akismet-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/automattic-akismet-overlay.yaml
- group: other
  href: https://artifacts.apis.io/automattic/overlays/automattic-jetpack-ai-plugin-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/automattic-jetpack-ai-plugin-overlay.yaml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Automattic/akismet-api/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/Automattic/akismet-api/releases
- group: company
  title: ''
  type: Website
  url: https://automattic.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.wordpress.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.wordpress.com/docs/api/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.wordpress.com/docs/api/rest-api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.wordpress.com/docs/api/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://wordpress.com/support/
- group: company
  title: ''
  type: Blog
  url: https://automattic.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Automattic
- group: commercial
  title: ''
  type: Pricing
  url: https://wordpress.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://developer.wordpress.com/apps/new/
- group: start
  title: ''
  type: Login
  url: https://wordpress.com/log-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wordpress.com/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://automattic.com/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://automatticstatus.com/
- group: auth
  title: ''
  type: Security
  url: https://automattic.com/security/
- group: auth
  href: https://artifacts.apis.io/automattic/security/automattic-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/automattic-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://wpvip.com/trust/
- group: auth
  href: https://artifacts.apis.io/automattic/authentication/automattic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/automattic-authentication.yml
- group: auth
  href: https://artifacts.apis.io/automattic/scopes/automattic-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/automattic-scopes.yml
- group: other
  href: https://artifacts.apis.io/automattic/well-known/automattic-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/automattic-openid-configuration.json
- group: agent
  href: https://artifacts.apis.io/automattic/well-known/automattic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/automattic-well-known.yml
- group: auth
  href: https://artifacts.apis.io/automattic/well-known/automattic-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/automattic-security.txt
- group: auth
  href: https://artifacts.apis.io/automattic/security/automattic-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/automattic-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/automattic/security/automattic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/automattic-domain-security.yml
- group: design
  href: https://artifacts.apis.io/automattic/conformance/automattic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/automattic-conformance.yml
- group: design
  href: https://artifacts.apis.io/automattic/conventions/automattic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/automattic-conventions.yml
- group: design
  href: https://artifacts.apis.io/automattic/errors/automattic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/automattic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/automattic/lifecycle/automattic-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/automattic-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/automattic/changelog/automattic-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/automattic-changelog.yml
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://developer.wordpress.com/changelog/
- group: design
  href: https://artifacts.apis.io/automattic/data-model/automattic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/automattic-data-model.yml
- group: build
  href: https://artifacts.apis.io/automattic/packages/automattic-packages.yml
  title: ''
  type: Packages
  url: packages/automattic-packages.yml
- group: build
  href: https://artifacts.apis.io/automattic/packages/automattic-packages.yml
  title: ''
  type: SDKs
  url: packages/automattic-packages.yml
- group: build
  href: https://artifacts.apis.io/automattic/cli/automattic-cli.yml
  title: ''
  type: CLI
  url: cli/automattic-cli.yml
- group: design
  href: https://artifacts.apis.io/automattic/components/automattic-components.yml
  title: ''
  type: Components
  url: components/automattic-components.yml
- group: start
  href: https://artifacts.apis.io/automattic/sandbox/automattic-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/automattic-sandbox.yml
- group: start
  title: ''
  type: Console
  url: https://developer.wordpress.com/docs/api/console/
- group: design
  href: https://artifacts.apis.io/automattic/asyncapi/automattic-wordpress-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/automattic-wordpress-com-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/automattic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/automattic/agentic-access/automattic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/automattic-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/automattic/llms/automattic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/automattic-llms.txt
- group: agent
  href: https://artifacts.apis.io/automattic/mcp/automattic-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/automattic-mcp.yml
- group: build
  href: https://artifacts.apis.io/automattic/mcp/automattic-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/automattic-tool-crosswalk.yml
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://forgeglobal.com/automattic_stock/
- group: commercial
  href: https://artifacts.apis.io/automattic/terms/automattic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/automattic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/automattic/privacy/automattic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/automattic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/automattic/compliance/automattic-compliance.yml
  title: ''
  type: Attestations
  url: compliance/automattic-compliance.yml
- group: other
  href: https://artifacts.apis.io/automattic/eligibility/automattic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/automattic-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/automattic/data-license/automattic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/automattic-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/wordpress-agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/skillsmith
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/design-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/bymilesai-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/wp-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/wordpress-skill-experiments
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/jetpack
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/sensei
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/wordpress-activitypub
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/studio
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/vip-go-mu-plugins-built
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/claude-code-wordpress.com
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/wordpress-atmosphere
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/pressship
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/data-liberation-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/docspress
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/claude-woocommerce-toolkit
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/wordpress-cursor-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/vip-go-mu-plugins-ext
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/cursor-wpcom-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/agentic-analytics
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/studio-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/Agent-Use-Cases
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/wordpress-antigravity-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/grok-jetpack-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/cursor-jetpack-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/vip-agentforce
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/grok-wpcom-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/cloudup-claude-code
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/claude-gutenberg-triage-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/woocommerce-services
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/simplenote-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/wpscan-vulnerability-test-bench
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/design-polish-suite
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/wp-real-time-collaboration
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/wp-ability-evals
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/emulated-testing
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/demo-recorder
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/paypal-payment-buttons-v2
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/automattic/mcp-schema-php
created: '2026-07-31'
description: Automattic is the company behind WordPress.com, Jetpack, WooCommerce, Tumblr, Gravatar, Akismet, WordPress VIP, Pocket Casts, Day One, Beeper and Simplenote. Its developer platform centres on the WordPress.com REST API at public-api.wordpress.com, which serves three parallel namespaces — the WordPress.com-native /rest/v1.x family, the WordPress-core-compatible /wp/v2 family, and the WordPress.com and Jetpack platform extensions in /wpcom/v2 — all behind a single OAuth 2.1 and OpenID Connect authorization server with PKCE, dynamic client registration and resource indicators. Every /rest/ version publishes a machine-readable help document and every /wp/ and /wpcom/ namespace publishes a route index, so the whole surface is self-describing even though Automattic does not ship OpenAPI for it. Automattic also runs a hosted Model Context Protocol server for WordPress.com, publishes OpenAPI for Akismet and for the Jetpack ai-plugin surface, and exposes a GraphQL Platform API for the
  enterprise WordPress VIP product.
finops:
- has_sources: true
  method: derived
  name: Automattic Finops
  primary_unit: site
  service_category: ''
  slug: automattic-finops
  template: false
image: https://automattic.com/wp-content/uploads/2024/11/cropped-automattic-logo-square.png
layout: provider
mcp_servers:
- description: Remote MCP server at public-api.wordpress.com over HTTP; 12 tools listed.
  name: Automattic MCP Server
  slug: wordpress-com
modified: '2026-10-06'
name: Automattic
nav: Providers
network: true
overview: 'Automattic publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 385 APIs, including A8c Lore API, A8cmentorship API, Abilities API, and 382 more. Tagged areas include Company, Content Management, Publishing, Blogging, and Website Hosting.


  The Automattic catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Automattic''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 94 more developer resources.'
plans:
- name: Automattic Plans Pricing
  plan_count: 6
  slug: automattic-plans-pricing
- name: Automattic Price Estimates
  plan_count: 0
  slug: automattic-price-estimates
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Automattic API Rules
  rule_count: 66
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 17
  slug: automattic-rules
scopes:
- name: Automattic Scopes
  scope_count: 21
  slug: automattic-scopes
  summary_line: 21 scopes · authorizationCode/refreshToken/clientCredentials
score:
  band: strong
  composite: 64.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.78
      facet: regulatory
      mean: 15.1
      score: 47.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.38
  coverage:
    artifact_dirs: 43
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 31.8
    contract_quality: 24.5
    developer_ergonomics: 80.8
    discoverability: 75.0
    operational_transparency: 54.8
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
  previous_composite: 64.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 384
      marker_coverage: 99.0
      total: 388
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/automattic/automattic-2026-08-07T161958.png
security:
- kind: authentication
  name: Automattic Authentication
  slug: automattic-authentication
  summary_line: oauth2/openIdConnect/http/apiKey · 6 schemes
- kind: domain-security
  name: Automattic Domain Security
  slug: automattic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Automattic Vulnerability Disclosure
  slug: automattic-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Automattic Trust Center
  slug: automattic-trust-center
  summary_line: FedRAMP Moderate, SOC 2 Type I, ISO 27001, SOC 1, GovRAMP, TX-RAMP
skill_count: 5
skills:
- name: Classify content with Akismet and train the model
  slug: automattic-akismet-spam-check
  url: https://artifacts.apis.io/automattic/skills/automattic-akismet-spam-check.md
- name: Triage and moderate comments
  slug: automattic-moderate-comments
  url: https://artifacts.apis.io/automattic/skills/automattic-moderate-comments.md
- name: Publish a post to a WordPress.com site
  slug: automattic-publish-post
  url: https://artifacts.apis.io/automattic/skills/automattic-publish-post.md
- name: Read a WordPress.com site's traffic stats
  slug: automattic-read-site-stats
  url: https://artifacts.apis.io/automattic/skills/automattic-read-site-stats.md
- name: Upload media and attach it to a post
  slug: automattic-upload-media
  url: https://artifacts.apis.io/automattic/skills/automattic-upload-media.md
slug: automattic
tags:
- Company
- Content Management
- Publishing
- Blogging
- Website Hosting
- Web Publishing
- Content
- Comments
- Spam Filtering
- Media
- Analytics
- Domains
- E-Commerce
- Open Source
- Developer Tools
- MCP
website: https://automattic.com/
---
