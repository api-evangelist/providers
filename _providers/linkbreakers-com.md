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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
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
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 65.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 99
  human_in_the_loop: 1
  name: linkbreakers-com Agentic Access
  operation_count: 173
  slug: linkbreakers-com-agentic-access
  summary_line: 173 operations · 99 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.linkbreakers.com
  baseurl_source: declared
  description: Claiming a workspace an AI agent registered for itself. An agent registers at the authorization server (https://mcp.linkbreakers.com/agent/identity, see https://linkbreakers.com/auth.md) and hands a p
  name: linkbreakers-com Agent Identity API
  phrasing_intents:
  - id: AgentIdentityService_ClaimAgentWorkspace
    intent: Claim an agent's workspace
    question: How do I claim an agent workspace with the code from the claim email?
  - id: AgentIdentityService_GetAgentClaim
    intent: Look up an agent claim link
    question: Which email is an agent claim link bound to?
  phrasing_ops: 2
  slug: linkbreakers-com-agent-identity-api
- baseURL: https://api.linkbreakers.com
  baseurl_source: declared
  description: What the workspace has used of each limit its plan sets, read from the same counters that enforce them.
  name: linkbreakers-com Allowances API
  phrasing_intents:
  - id: AllowancesService_ListAllowances
    intent: List workspace plan limits and usage
    question: How much of each workspace limit have we used this cycle?
  - id: AllowancesService_DismissAllowanceNotice
    intent: Dismiss an over-limit notice
    question: How do I hide the over-limit notice for one workspace limit?
  phrasing_ops: 2
  slug: linkbreakers-com-allowances-api
- baseURL: https://api.linkbreakers.com
  baseurl_source: declared
  description: Endpoints for managing analytics dashboards with flexible, config-driven widgets. Each widget defines its own data source and visualization.
  name: linkbreakers-com Analytics Dashboard API
  phrasing_intents:
  - id: AnalyticsDashboardService_ListDashboards
    intent: List analytics dashboards
    question: Which analytics dashboards exist in my workspace?
  - id: AnalyticsDashboardService_CreateDashboard
    intent: Create an analytics dashboard
    question: How do I create a new analytics dashboard?
  - id: AnalyticsDashboardService_GetWidgetSummary
    intent: Get a widget assistant summary
    question: What did the assistant say about a dashboard widget?
  - id: AnalyticsDashboardService_GenerateWidgetSummary
    intent: Generate a widget assistant summary
    question: How do I get the assistant to analyse a widget's values?
  - id: AnalyticsDashboardService_DeleteDashboard
    intent: Delete an analytics dashboard
    question: How do I delete an analytics dashboard?
  - id: AnalyticsDashboardService_UpdateDashboard
    intent: Update an analytics dashboard
    question: How do I rename an existing analytics dashboard?
  phrasing_ops: 6
  slug: linkbreakers-com-analytics-dashboard-api
- baseURL: https://api.linkbreakers.com
  baseurl_source: declared
  description: Endpoints for retrieving aggregated analytics data for dashboard widgets including geographic breakdown, device distribution, and visitor trends.
  name: linkbreakers-com Analytics Data API
  phrasing_intents:
  - id: AnalyticsDataService_GetAttributeDistribution
    intent: See how visitors split across an attribute's values
    question: How many visitors gave each rating on a link?
  - id: AnalyticsDataService_GetAttributeMetric
    intent: Get count, average and min/max of a visitor attribute
    question: What is the average rating visitors gave a link?
  - id: AnalyticsDataService_GetAttributeValues
    intent: List individual recorded values of an attribute
    question: What exact comments or text responses did visitors leave?
  - id: AnalyticsDataService_GetBreakdown
    intent: Break down events by a dimension
    question: Which browser, platform or device type do my visitors use most?
  - id: AnalyticsDataService_GetDeviceDistribution
    intent: See event distribution across device types
    question: How many of my visitors are on mobile versus desktop?
  - id: AnalyticsDataService_GetStepFunnel
    intent: See workflow step conversion rates
    question: Where do visitors drop off in my workflow?
  - id: AnalyticsDataService_GetGeoBreakdown
    intent: Get where events came from by country or city
    question: Which countries or cities saw the most events on a link?
  - id: AnalyticsDataService_GetHourOfDayDistribution
    intent: See event counts by hour of day
    question: When are my visitors most active each day?
  phrasing_ops: 11
  slug: linkbreakers-com-analytics-data-api
- baseURL: https://api.linkbreakers.com
  baseurl_source: declared
  conformant_ops: 0
  description: The permissions an API token or OAuth grant can hold. Every authenticated endpoint requires exactly one scope, declared on the operation.
  name: linkbreakers-com API Scopes API
  phrasing_intents:
  - id: WorkspaceTokensService_ListApiScopes
    intent: List API scopes an OAuth grant can hold
    question: Which API scopes can an OAuth grant cover?
  phrasing_ops: 1
  slug: linkbreakers-com-api-scopes-api
- baseURL: https://api.linkbreakers.com
  baseurl_source: declared
  description: Context-aware assistant that delegates to specialized sub-assistants based on the resource being edited.
  name: linkbreakers-com Assistant API
  phrasing_intents:
  - id: AssistantService_ClearConversation
    intent: Clear the assistant conversation
    question: How do I clear the assistant chat history for a dashboard?
  - id: AssistantService_GetConversation
    intent: Get the assistant chat history
    question: How do I show the assistant's chat history for a link analytics dashboard?
  - id: AssistantService_MarkConversationRead
    intent: Mark the assistant conversation as read
    question: How do I record that I've seen all assistant replies in a chat?
  - id: AssistantService_UploadFile
    intent: Upload a small file for the assistant
    question: How do I attach a small file to my next assistant message?
  - id: AssistantService_CreateAttachmentUpload
    intent: Start a direct upload of a large file
    question: How do I upload a large file directly to an attachment upload?
  - id: AssistantService_CompleteAttachmentUpload
    intent: Complete a direct attachment upload
    question: How do I finish a large file upload and make the attachment ready?
  phrasing_ops: 6
  slug: linkbreakers-com-assistant-api
- baseURL: https://api.linkbreakers.com
  baseurl_source: declared
  description: Endpoints for handling authentication in Linkbreakers. These endpoints allow you to sign in, request password reset, and reset passwords.
  name: linkbreakers-com Auth API
  phrasing_intents:
  - id: AuthService_RequestEmailVerification
    intent: Send a member an email verification
    question: How do I verify an unverified email address in my workspace?
  phrasing_ops: 1
  slug: linkbreakers-com-auth-api
- baseURL: https://api.linkbreakers.com
  baseurl_source: declared
  description: Endpoints for managing custom domains in Linkbreakers. These endpoints allow you to register, verify, and manage custom domains for your workspace.
  name: linkbreakers-com Custom Domains API
  phrasing_intents:
  - id: CustomDomainsService_List
    intent: List custom domains
    question: Which custom domains are registered in my workspace?
  - id: CustomDomainsService_Create
    intent: Register a custom domain
    question: How do I register a new custom domain for my workspace?
  - id: CustomDomainsService_Delete
    intent: Delete a custom domain
    question: How do I remove a custom domain from my workspace?
  - id: CustomDomainsService_Get
    intent: Get a custom domain's details
    question: What is the verification status of one of my custom domains?
  - id: CustomDomainsService_Update
    intent: Change a custom domain's root destination
    question: How do I change where visitors land when they go to my custom domain without a path?
  - id: CustomDomainsService_Check
    intent: Check a custom domain's DNS and TLS
    question: How do I re-check the DNS records and TLS status of a custom domain?
  - id: CustomDomainsService_GetSetupGuide
    intent: Get DNS setup instructions for a custom domain
    question: What DNS records do I need to add to connect my custom domain?
  - id: CustomDomainsService_ValidationInstructions
    intent: Get instructions to validate a custom domain
    question: How do I validate a custom domain I just added?
  phrasing_ops: 8
  slug: linkbreakers-com-custom-domains-api
- baseURL: https://api.linkbreakers.com
  baseurl_source: declared
  description: Endpoints for managing directories in Linkbreakers. Directories let you organize links and other directories into a hierarchical folder structure.
  name: linkbreakers-com Directories API
  phrasing_intents:
  - id: DirectoriesService_List
    intent: List directories in the workspace
    question: Which directories exist in my workspace?
  - id: DirectoriesService_Create
    intent: Create a directory
    question: How do I create a new folder to organize my links?
  - id: DirectoriesService_Delete
    intent: Delete a directory
    question: How do I delete a directory?
  - id: DirectoriesService_Get
    intent: Get a directory
    question: What are the details of a specific directory?
  - id: DirectoriesService_Update
    intent: Rename or move a directory
    question: Can I rename a directory?
  phrasing_ops: 5
  slug: linkbreakers-com-directories-api
- baseURL: https://api.linkbreakers.com
  baseurl_source: declared
  description: Endpoints for managing events in Linkbreakers. These endpoints allow you to collect data and list events.
  name: linkbreakers-com Events API
  phrasing_intents:
  - id: EventsService_ListEvents
    intent: List events from the event timeline
    question: How do I see every visit to a link in my workspace?
  - id: EventsService_ListEventTraces
    intent: List workflow traces for an event
    question: What did a visitor do after landing on a link, step by step?
  phrasing_ops: 2
  slug: linkbreakers-com-events-api
- baseURL: https://api.linkbreakers.com
  baseurl_source: declared
  description: Connect your Google account to automatically sync form responses from links that redirect to Google Forms.
  name: linkbreakers-com Google Forms Integrations API
  phrasing_intents:
  - id: GoogleFormsIntegrationsService_Delete
    intent: Disconnect Google Forms integration
    question: How do I disconnect Google Forms from my workspace?
  - id: GoogleFormsIntegrationsService_Get
    intent: Get the Google Forms integration
    question: Is Google Forms connected to my workspace?
  - id: GoogleFormsIntegrationsService_Update
    intent: Pause or resume Google Forms syncing
    question: Can I pause the Google Forms sync without disconnecting?
  - id: GoogleFormsIntegrationsService_ListDetectedForms
    intent: List Google Forms detected from links
    question: Which Google Forms were auto-detected from my workspace links?
  - id: GoogleFormsIntegrationsService_GetOAuthURL
    intent: Get the Google OAuth URL for connection
    question: Where do I start connecting Google Forms to my workspace?
  - id: GoogleFormsIntegrationsService_CompleteOAuth
    intent: Complete the Google Forms connection
    question: How do I finish connecting Google Forms after authorizing?
  - id: GoogleFormsIntegrationsService_SyncNow
    intent: Sync Google Forms responses now
    question: Can I pull new Google Forms responses right away?
  phrasing_ops: 7
  slug: linkbreakers-com-google-forms-integrations-api
- baseURL: https://api.linkbreakers.com
  baseurl_source: declared
  description: The IntegrationsService API from linkbreakers-com — 1 operation(s) for integrationsservice.
  name: linkbreakers-com Integrations Service API
  phrasing_intents:
  - id: IntegrationsService_Track
    intent: Track an integration installation attempt
    question: How do I notify Linkbreakers when a customer tries to install an integration?
  phrasing_ops: 1
  slug: linkbreakers-com-integrationsservice-api
- baseURL: https://api.linkbreakers.com
  baseurl_source: declared
  description: Long-running operations. An endpoint that works in the background answers 202 Accepted with a job and a Location header; poll GET /v1/jobs/{id} until the status is JOB_STATUS_SUCCEEDED or JOB_STATUS_F
  name: linkbreakers-com Jobs API
  phrasing_intents:
  - id: JobsService_Get
    intent: Check a long-running job's status
    question: Has my long-running job finished yet?
  phrasing_ops: 1
  slug: linkbreakers-com-jobs-api
- baseURL: https://api.linkbreakers.com
  baseurl_source: declared
  description: Endpoints for managing link-level data collection settings in Linkbreakers.
  name: linkbreakers-com Link Settings API
  phrasing_intents:
  - id: SettingsService_GetLinkSetting
    intent: Get a link's data collection setting
    question: What visitor data collection policy is set on a link?
  - id: SettingsService_UpdateLinkSetting
    intent: Update a link's data collection setting
    question: How do I change the data collection policy on a link?
  phrasing_ops: 2
  slug: linkbreakers-com-link-settings-api
- baseURL: https://api.linkbreakers.com
  baseurl_source: declared
  description: Endpoints for managing shortened links in Linkbreakers. These endpoints allow you to create, retrieve, list, and delete shortened links for your workspace.
  name: linkbreakers-com Links API
  phrasing_intents:
  - id: LinksService_List
    intent: List shortened links
    question: Which shortened links exist in my workspace?
  - id: LinksService_Create
    intent: Create a shortened link
    question: How do I shorten a long URL so people can share it?
  - id: LinksService_CreateBatch
    intent: Create several links in one request
    question: Can I create many shortened links in a single request?
  - id: LinksService_CreateBulk
    intent: Create links in a transactional batch
    question: How do I create a whole set of short links at once so none are saved if one is invalid?
  - id: LinksService_CreateBulkAsync
    intent: Create links in bulk in the background
    question: Can I create links in a background job instead of waiting?
  - id: LinksService_CreateContactLink
    intent: Create a vCard contact link
    question: How do I create a shareable vCard link for a person's contact details?
  - id: LinksService_CreateOpenMediaLink
    intent: Create a media open link
    question: How do I create a link that opens a PDF, image or video from my media library?
  - id: LinksService_ResolveQrcodeImages
    intent: Get signed QR code image URLs
    question: How do I get fresh signed URLs for the QR codes of my links?
  phrasing_ops: 14
  slug: linkbreakers-com-links-api
- baseURL: https://api.linkbreakers.com
  baseurl_source: declared
  description: Endpoints for managing media files in Linkbreakers. These endpoints allow you to upload, retrieve, list, and delete media files for your workspace.
  name: linkbreakers-com Media API
  phrasing_intents:
  - id: MediaService_List
    intent: List media files in the workspace
    question: Which images and documents are ready to use in my workspace?
  - id: MediaService_Create
    intent: Upload a small media file
    question: How do I upload a small image or document under 3 MB?
  - id: MediaService_CreateUpload
    intent: Start a direct upload of a large file
    question: How do I upload a large PDF or video without passing it through the API?
  - id: MediaService_Delete
    intent: Delete a media file
    question: How do I delete a media file and free its storage?
  - id: MediaService_Get
    intent: Get a media file's details and URL
    question: What are the details and download URL of a media file?
  - id: MediaService_CreateReplaceUpload
    intent: Start replacing a media file's content
    question: How do I replace the file behind an existing media item?
  - id: MediaService_CompleteReplace
    intent: Finish replacing a media file
    question: How do I swap in the new file I uploaded for a media item?
  - id: MediaService_ReplaceImport
    intent: Replace a media file from a URL
    question: How do I replace a media file with one fetched from a public URL?
  phrasing_ops: 10
  slug: linkbreakers-com-media-api
- baseURL: https://api.linkbreakers.com
  baseurl_source: declared
  description: Endpoints for managing members in Linkbreakers. These endpoints allow you to invite, retrieve, update, and delete members.
  name: linkbreakers-com Members API
  phrasing_intents:
  - id: MembersService_GetMyself
    intent: Get my own member profile
    question: What profile details are stored for the member who called me?
  - id: MembersService_UpdateMyself
    intent: Update my own profile
    question: How do I change my own email or password?
  - id: MembersService_List
    intent: List members of the workspace
    question: Who are the members of my workspace?
  - id: MembersService_Invite
    intent: Invite a new member to the workspace
    question: How do I invite a teammate to join my workspace?
  - id: MembersService_Delete
    intent: Remove a member from the workspace
    question: How do I permanently remove a teammate from my workspace?
  - id: MembersService_Get
    intent: Get a member by ID
    question: How do I look up one workspace member by their ID?
  - id: MembersService_Update
    intent: Update a member's profile or role
    question: How do I change a teammate's role or language?
  - id: MembersService_AllowAccess
    intent: Restore access for a suspended member
    question: How do I let a suspended teammate back into the workspace?
  phrasing_ops: 13
  slug: linkbreakers-com-members-api
- baseURL: https://api.linkbreakers.com
  baseurl_source: declared
  conformant_ops: 0
  description: Endpoints for managing Page Theme Templates in Linkbreakers. These endpoints allow you to create, retrieve, update, publish, import, and delete reusable page styling.
  name: linkbreakers-com Page Theme Templates API
  phrasing_intents:
  - id: PageThemeTemplatesService_ListPageThemeTemplates
    intent: List my page theme templates
    question: Which page theme templates do I own in my workspace?
  - id: PageThemeTemplatesService_CreatePageThemeTemplate
    intent: Create a page theme template from a page theme
    question: How do I copy a page theme into a new template I can edit?
  - id: PageThemeTemplatesService_ResolvePageThemeTemplateImages
    intent: Get signed URLs for page theme template images
    question: Where do I get fresh signed URLs for a template's thumbnail and cover?
  - id: PageThemeTemplatesService_ImportPageThemeTemplate
    intent: Import a public page theme template
    question: How do I import a public page theme template into my workspace?
  - id: PageThemeTemplatesService_DeletePageThemeTemplate
    intent: Delete a page theme template
    question: How do I delete a page theme template I no longer use?
  - id: PageThemeTemplatesService_GetPageThemeTemplate
    intent: Get a page theme template
    question: What styling does one of my page theme templates have?
  - id: PageThemeTemplatesService_UpdatePageThemeTemplate
    intent: Rename or retag a page theme template
    question: Can I rename a page theme template or change its tags?
  - id: PageThemeTemplatesService_PublishPageThemeTemplate
    intent: Publish a page theme template to the gallery
    question: What do I need before I can publish a page theme template?
  phrasing_ops: 11
  slug: linkbreakers-com-page-theme-templates-api
- baseURL: https://api.linkbreakers.com
  baseurl_source: declared
  description: Endpoints for managing page visual themes. These endpoints allow you to create, read, and update themes for canvas, cover, badge, container, typography, footer logo, and interactive elements.
  name: linkbreakers-com Page Themes API
  phrasing_intents:
  - id: PageThemesService_ListPageThemes
    intent: List page themes in the workspace
    question: What page themes are available in my workspace?
  - id: PageThemesService_ApplyPageThemeTemplate
    intent: Apply a page theme template to a link
    question: How do I copy a template's styling onto a link?
  - id: PageThemeTemplatesService_FindMatchingPageThemeTemplate
    intent: Find a template matching a link's styling
    question: Which template matches the styling of a link?
  - id: PageThemesService_GetPageTheme
    intent: Get a page theme
    question: How do I view one page theme's settings?
  - id: PageThemesService_UpdatePageTheme
    intent: Update a page theme
    question: How do I change the badge or title font on a theme?
  phrasing_ops: 5
  slug: linkbreakers-com-page-themes-api
- baseURL: https://api.linkbreakers.com
  baseurl_source: declared
  conformant_ops: 0
  description: 'Public pricing catalog: the plans, what each costs and what each allows. Prices come from the billing provider and limits from the code that enforces them.'
  name: linkbreakers-com Pricing API
  phrasing_intents:
  - id: PricingService_ListPricingPlans
    intent: List pricing plans
    question: What plans are available and what do they cost?
  phrasing_ops: 1
  slug: linkbreakers-com-pricing-api
- baseURL: https://api.linkbreakers.com
  baseurl_source: declared
  description: Endpoints for managing QR Code Designs in Linkbreakers. These endpoints allow you to create, retrieve, update, and delete QR Code Designs.
  name: linkbreakers-com QR Code Designs API
  phrasing_intents:
  - id: QrcodeDesignService_PublicCreate
    intent: Create a QR code design
    question: How do I create a reusable QR code style preset?
  - id: QrcodeDesignService_ApplyTemplate
    intent: Apply a QR code template to a link
    question: How do I copy a community QR code template onto a link?
  - id: QrcodeDesignService_Delete
    intent: Delete a QR code design
    question: How do I remove a QR code design no link uses?
  - id: QrcodeDesignService_Get
    intent: Get a QR code design
    question: What are the settings of a QR code design?
  - id: QrcodeDesignService_Update
    intent: Update a QR code design
    question: How do I change the central image of an existing QR code design?
  phrasing_ops: 5
  slug: linkbreakers-com-qr-code-designs-api
- baseURL: https://api.linkbreakers.com
  baseurl_source: declared
  conformant_ops: 0
  description: Endpoints for managing QR Code Templates in Linkbreakers. These endpoints allow you to create, retrieve, update, and delete QR Code Templates.
  name: linkbreakers-com QR Code Templates API
  phrasing_intents:
  - id: QrcodeTemplatesService_PublicListQrcodeTemplates
    intent: List public QR code templates
    question: Which QR code designs are available to everyone in the public gallery?
  - id: QrcodeTemplatesService_PublicGetQrcodeTemplate
    intent: Get a public QR code template
    question: How do I fetch one published QR code template by its slug?
  - id: QrcodeTemplatesService_ListQrcodeTemplates
    intent: List my QR code templates
    question: What QR code templates do I own in my workspace?
  - id: QrcodeTemplatesService_CreateQrcodeTemplate
    intent: Create a QR code template
    question: How do I create a new QR code template from a fresh design?
  - id: QrcodeTemplatesService_ResolveQrcodeTemplateImages
    intent: Get thumbnail URLs for QR code templates
    question: How do I get fresh signed thumbnails for several QR code templates?
  - id: QrcodeTemplatesService_ImportQrcodeTemplate
    intent: Import a public QR code template
    question: How do I import a public QR code template into my workspace?
  - id: QrcodeTemplatesService_DeleteQrcodeTemplate
    intent: Delete a workspace QR code template
    question: How do I delete a QR code template from my workspace?
  - id: QrcodeTemplatesService_GetQrcodeTemplate
    intent: Get a workspace QR code template
    question: How do I view one QR code template I own in my workspace?
  phrasing_ops: 10
  slug: linkbreakers-com-qr-code-templates-api
- baseURL: https://api.linkbreakers.com
  baseurl_source: declared
  description: Endpoints for managing the Slack integration. Connect your Slack workspace to receive real-time notifications when events occur on your links.
  name: linkbreakers-com Slack Integrations API
  phrasing_intents:
  - id: SlackIntegrationsService_Delete
    intent: Disconnect the Slack integration
    question: How do I disconnect the Slack integration from my workspace?
  - id: SlackIntegrationsService_Get
    intent: Get the Slack integration config
    question: What Slack channel and triggers does my workspace integration use?
  - id: SlackIntegrationsService_Update
    intent: Update the Slack integration
    question: How do I point the Slack integration at a different channel?
  - id: SlackIntegrationsService_ListChannels
    intent: List channels the Slack bot can notify
    question: Which Slack channels can the bot post to?
  - id: SlackIntegrationsService_GetOAuthURL
    intent: Get the Add to Slack URL
    question: Where do I start the Add to Slack flow?
  - id: SlackIntegrationsService_CompleteOAuth
    intent: Complete the Add to Slack flow
    question: How do I finish the Add to Slack flow with the authorization code?
  - id: SlackIntegrationsService_Test
    intent: Test the Slack integration
    question: How do I verify the Slack integration is working?
  phrasing_ops: 7
  slug: linkbreakers-com-slack-integrations-api
- baseURL: https://api.linkbreakers.com
  baseurl_source: declared
  description: Endpoints for managing tags in Linkbreakers. These endpoints allow you to search for tags in a workspace.
  name: linkbreakers-com Tags API
  phrasing_intents:
  - id: TagsService_Delete
    intent: Delete a tag
    question: How do I remove a tag so it stops appearing on links?
  - id: TagsService_List
    intent: Search tags by name
    question: How do I search my workspace tags by name?
  phrasing_ops: 2
  slug: linkbreakers-com-tags-api
- baseURL: https://api.linkbreakers.com
  baseurl_source: declared
  description: The Time Series API from linkbreakers-com — 1 operation(s) for time series.
  name: linkbreakers-com Time Series API
  phrasing_intents:
  - id: TimeSeriesService_GetEventsTimeSeries
    intent: Get a time series of events
    question: How do I chart how many events happened over time for a link?
  phrasing_ops: 1
  slug: linkbreakers-com-time-series-api
- baseURL: https://api.linkbreakers.com
  baseurl_source: declared
  description: Identify and manage visitors. Accepts system fields like $email, $phone and arbitrary key/value attributes.
  name: linkbreakers-com Visitors API
  phrasing_intents:
  - id: VisitorsService_Identify
    intent: Identify a visitor from an LBID
    question: How do I promote an anonymous visitor to an identified profile?
  - id: VisitorsService_List
    intent: List visitors
    question: Who are the visitors who came through a particular link?
  - id: VisitorsService_ListAttributeKeys
    intent: List visitor attribute keys
    question: Which visitor attributes are available in my workspace?
  - id: VisitorsService_Search
    intent: Search visitors with filters
    question: How do I find visitors whose budget is at least 800k?
  - id: VisitorsService_Delete
    intent: Delete a visitor profile
    question: How do I remove a visitor and their attributes from the workspace?
  - id: VisitorsService_Get
    intent: Get a visitor profile
    question: What attributes are stored on a visitor?
  - id: VisitorsService_Update
    intent: Update a visitor's attributes
    question: How do I change a visitor's email address?
  - id: VisitorsService_DeleteAttribute
    intent: Delete one attribute from a visitor
    question: How do I remove a single attribute from a visitor without deleting the profile?
  phrasing_ops: 8
  slug: linkbreakers-com-visitors-api
- baseURL: https://api.linkbreakers.com
  baseurl_source: declared
  description: Endpoints for managing webhooks in Linkbreakers. These endpoints allow you to create, list, and delete webhooks for event notifications.
  name: linkbreakers-com Webhooks API
  phrasing_intents:
  - id: WebhooksService_List
    intent: List webhooks
    question: Which webhooks are set up in my workspace for event notifications?
  - id: WebhooksService_Create
    intent: Create a webhook
    question: How do I get notified by webhook when a workflow step completes?
  - id: WebhooksService_Delete
    intent: Delete a webhook
    question: How do I stop a webhook from receiving notifications?
  - id: WebhooksService_Get
    intent: Get a webhook
    question: What URL and triggers does a particular webhook use?
  - id: WebhooksService_Update
    intent: Update a webhook
    question: Can I change the URL a webhook posts to?
  phrasing_ops: 5
  slug: linkbreakers-com-webhooks-api
- baseURL: https://api.linkbreakers.com
  baseurl_source: declared
  description: Endpoints for managing workflow steps in Linkbreakers. Workflow steps define the behavior of links, such as redirection destinations and data collection flows.
  name: linkbreakers-com Workflow Steps API
  phrasing_intents:
  - id: WorkflowStepsService_List
    intent: List the steps of a link's workflow
    question: What steps make up a link's workflow?
  - id: WorkflowStepsService_Create
    intent: Add a step to a link's workflow
    question: How do I add a redirect or form step to a link's workflow?
  - id: WorkflowStepsService_AutoLayoutWorkflow
    intent: Auto-layout a link's workflow
    question: Can I arrange a link's workflow steps in a clean left-to-right layout?
  - id: WorkflowStepsService_ValidateWorkflow
    intent: Validate a link's workflow steps
    question: Is a link's workflow valid?
  - id: WorkflowStepsService_Delete
    intent: Delete a workflow step
    question: How do I remove a step from a link's workflow?
  - id: WorkflowStepsService_Get
    intent: Get a workflow step
    question: What does a specific step in a link's workflow do?
  - id: WorkflowStepsService_Update
    intent: Update a workflow step
    question: How do I change the destination of an existing workflow step?
  - id: WorkflowStepsService_DisconnectStep
    intent: Clear a workflow step's exit connection
    question: How do I disconnect a workflow step's exit without deleting it?
  phrasing_ops: 10
  slug: linkbreakers-com-workflow-steps-api
- baseURL: https://api.linkbreakers.com
  baseurl_source: declared
  description: Endpoints for analyzing workspace activity within Linkbreakers, covering rolling event totals, audience reach, and calendar heatmaps.
  name: linkbreakers-com Workspace Metrics API
  phrasing_intents:
  - id: MetricsService_GetEventsMetric
    intent: Get aggregated event analytics for a time window
    question: How many visits did my links get last month?
  - id: MetricsService_GetWorkspaceMetric
    intent: Get workspace totals for members, links and activity
    question: What are my workspace's member, link and activity totals?
  - id: MetricsService_GetWorkspaceInsight
    intent: Get usage insights for the workspace
    question: Which link type do people prefer to create?
  phrasing_ops: 3
  slug: linkbreakers-com-workspace-metrics-api
- baseURL: https://api.linkbreakers.com
  baseurl_source: declared
  description: Endpoints for managing workspace tokens in Linkbreakers. These endpoints allow you to create, list, and delete workspace tokens for authentication.
  name: linkbreakers-com Workspace Tokens API
  phrasing_intents:
  - id: WorkspaceTokensService_List
    intent: List active workspace tokens
    question: Which long-lived API tokens are active in my workspace?
  - id: WorkspaceTokensService_Create
    intent: Create a long-lived workspace token
    question: How do I generate a long-lived API token for my workspace?
  - id: WorkspaceTokensService_Delete
    intent: Revoke a workspace token
    question: How do I revoke a leaked workspace token?
  - id: WorkspaceTokensService_Get
    intent: Get a workspace token's metadata
    question: What scopes does a specific workspace token have?
  - id: WorkspaceTokensService_Update
    intent: Rename or change a workspace token's scopes
    question: Can I rename a workspace token?
  phrasing_ops: 5
  slug: linkbreakers-com-workspace-tokens-api
- baseURL: https://api.linkbreakers.com
  baseurl_source: declared
  description: Endpoints for managing workspaces in Linkbreakers. These endpoints allow you to update and get workspaces.
  name: linkbreakers-com Workspaces API
  phrasing_intents:
  - id: WorkspacesService_PublicGetWorkspace
    intent: Look up a published workspace by slug
    question: How do I get the public details of a workspace from its slug?
  - id: WorkspacesService_Delete
    intent: Delete my workspace
    question: Can I delete my workspace?
  - id: WorkspacesService_GetMyWorkspace
    intent: Get my workspace
    question: Which workspace is my current session associated with?
  - id: WorkspacesService_Update
    intent: Update my workspace settings
    question: How do I change my workspace's name or website?
  - id: WorkspacesService_UpdateOriginInquiry
    intent: Record how my workspace discovered Linkbreakers
    question: How do I tell Linkbreakers where my workspace came from?
  - id: WorkspacesService_UpdateOriginPurpose
    intent: Record what my workspace wants to build
    question: How do I tell Linkbreakers what my workspace wants to build?
  - id: WorkspacesService_RequestEnrollment
    intent: Request enrollment for my workspace
    question: How do I request enrollment for my workspace?
  - id: WorkspacesService_GetWorkspace
    intent: Get a workspace by ID
    question: How do I fetch a workspace's details by its ID?
  phrasing_ops: 8
  slug: linkbreakers-com-workspaces-api
artifact_total: 113
common:
- group: other
  href: https://artifacts.apis.io/linkbreakers-com/capabilities/linkbreakers-com-capability-edges.yml
  title: linkbreakers-com Business Capability Map
  type: CapabilityMap
  url: capabilities/linkbreakers-com-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/linkbreakers-com/well-known/linkbreakers-com-crates-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/linkbreakers-com-crates-security.txt
- group: agent
  href: https://artifacts.apis.io/linkbreakers-com/agentic-access/linkbreakers-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/linkbreakers-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/linkbreakers-com/rate-limits/linkbreakers-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/linkbreakers-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/linkbreakers-com/plans/linkbreakers-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linkbreakers-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/linkbreakers-com/rules/linkbreakers-com-rules.yml
  title: ''
  type: Spectral
  url: rules/linkbreakers-com-rules.yml
- group: design
  href: https://artifacts.apis.io/linkbreakers-com/json-ld/linkbreakers-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/linkbreakers-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/linkbreakers-com/vocabulary/linkbreakers-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/linkbreakers-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/linkbreakers-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/linkbreakers-com/data-model/linkbreakers-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/linkbreakers-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/linkbreakers-com/cli/linkbreakers-com-cli.yml
  title: ''
  type: CLI
  url: cli/linkbreakers-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/linkbreakers-com/changelog/linkbreakers-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/linkbreakers-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/linkbreakers-com/conventions/linkbreakers-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/linkbreakers-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/linkbreakers-com/conventions/linkbreakers-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/linkbreakers-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/linkbreakers-com/security/linkbreakers-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/linkbreakers-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/linkbreakers-com/authentication/linkbreakers-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/linkbreakers-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/linkbreakers-com/scopes/linkbreakers-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/linkbreakers-com-scopes.yml
- group: operate
  href: https://artifacts.apis.io/linkbreakers-com/lifecycle/linkbreakers-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/linkbreakers-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/linkbreakers-com/lifecycle/linkbreakers-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/linkbreakers-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/linkbreakers-com/errors/linkbreakers-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/linkbreakers-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/linkbreakers-com/conformance/linkbreakers-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/linkbreakers-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/linkbreakers-com/llms/linkbreakers-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linkbreakers-com-llms.txt
- group: build
  href: https://artifacts.apis.io/linkbreakers-com/mcp/linkbreakers-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/linkbreakers-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/linkbreakers-com/mcp/linkbreakers-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/linkbreakers-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/linkbreakers-com/well-known/linkbreakers-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/linkbreakers-com-security.txt
- group: agent
  href: https://artifacts.apis.io/linkbreakers-com/well-known/linkbreakers-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/linkbreakers-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/linkbreakers-com/hosts/linkbreakers-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/linkbreakers-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/linkbreakers-com/vendors/linkbreakers-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/linkbreakers-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/linkbreakers-com/packages/linkbreakers-com-packages.yml
  title: ''
  type: Packages
  url: packages/linkbreakers-com-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://linkbreakers.com/help/api/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://linkbreakers.com/terms
- group: build
  title: ''
  type: SDKs
  url: https://linkbreakers.com/sdk/go
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://linkbreakers.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/linkbreakers-com/linkbreakers-cli/releases/tag/v1.185.0
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.linkbreakers.com</code
- group: auth
  href: https://artifacts.apis.io/linkbreakers-com/security/linkbreakers-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/linkbreakers-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/linkbreakers-com/security/linkbreakers-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linkbreakers-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://linkbreakers.com/
- group: docs
  title: ''
  type: Documentation
  url: https://linkbreakers.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://linkbreakers.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://linkbreakers.com/developers
- group: operate
  title: ''
  type: Support
  url: https://linkbreakers.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/linkbreakers-com
- group: commercial
  title: ''
  type: Pricing
  url: https://linkbreakers.com/pricing.md
- group: commercial
  href: https://artifacts.apis.io/linkbreakers-com/terms/linkbreakers-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/linkbreakers-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/linkbreakers-com/privacy/linkbreakers-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/linkbreakers-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/linkbreakers-com/eligibility/linkbreakers-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/linkbreakers-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/linkbreakers-com/ai-preferences/linkbreakers-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/linkbreakers-com-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/linkbreakers-com/agent-skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://linkbreakers.com/.well-known/agent-skills/index.json
created: '2026-10-30'
description: Linkbreakers provides a RESTful API that enables developers to generate dynamic QR codes, create and manage short links, receive real‑time scan webhooks, and access analytics. The platform offers SDKs for multiple languages, a Managed Compute Platform (MCP) for AI agents, and a free tier with no credit‑card required. It targets businesses seeking lead capture and workflow automation through QR code interactions.
finops:
- has_sources: true
  method: derived
  name: linkbreakers-com Finops
  primary_unit: subscription
  service_category: ''
  slug: linkbreakers-com-finops
  template: false
image: https://linkbreakers.com/linkbreakers-symbol.svg
json_schemas:
- name: AgentClaim
  property_count: 5
  slug: linkbreakers-com-agent-claim
- name: AnalyticsDashboardServiceGenerateWidgetSummaryBody
  property_count: 1
  slug: linkbreakers-com-analytics-dashboard-service-generate-widget-summary-body
- name: AnalyticsDashboardServiceUpdateDashboardBody
  property_count: 2
  slug: linkbreakers-com-analytics-dashboard-service-update-dashboard-body
- name: The completed attachment
  property_count: 4
  slug: linkbreakers-com-assistant-complete-attachment-upload-response
- name: Request to start a direct attachment upload
  property_count: 3
  slug: linkbreakers-com-assistant-create-attachment-upload-request
- name: A reserved attachment and where to upload its file
  property_count: 5
  slug: linkbreakers-com-assistant-create-attachment-upload-response
- name: AssistantGetConversationResponse contains the display-ready messages
  property_count: 2
  slug: linkbreakers-com-assistant-get-conversation-response
- name: AssistantUploadFileRequest uploads a file for assistant chat attachment
  property_count: 3
  slug: linkbreakers-com-assistant-upload-file-request
- name: AssistantUploadFileResponse returns the temporary file reference
  property_count: 3
  slug: linkbreakers-com-assistant-upload-file-response
- name: Response containing the status of a custom domain
  property_count: 1
  slug: linkbreakers-com-check-custom-domain-response
- name: Request to claim an agent's workspace
  property_count: 4
  slug: linkbreakers-com-claim-agent-workspace-request
- name: CompleteGoogleFormsOAuthRequest
  property_count: 2
  slug: linkbreakers-com-complete-google-forms-oauth-request
- name: CompleteGoogleFormsOAuthResponse
  property_count: 1
  slug: linkbreakers-com-complete-google-forms-oauth-response
- name: CreateContactLinkRequest
  property_count: 16
  slug: linkbreakers-com-create-contact-link-request
- name: Request to create a new custom domain
  property_count: 1
  slug: linkbreakers-com-create-custom-domain-request
- name: CreateDashboardRequest
  property_count: 5
  slug: linkbreakers-com-create-dashboard-request
- name: CreateDashboardResponse
  property_count: 1
  slug: linkbreakers-com-create-dashboard-response
- name: Request to create a new directory
  property_count: 2
  slug: linkbreakers-com-create-directory-request
- name: Response containing the created directory
  property_count: 1
  slug: linkbreakers-com-create-directory-response
- name: A reserved replacement and where to upload the new file
  property_count: 7
  slug: linkbreakers-com-create-media-replace-upload-response
- name: Request to create a new media file
  property_count: 6
  slug: linkbreakers-com-create-media-request
- name: Request to start a direct upload
  property_count: 7
  slug: linkbreakers-com-create-media-upload-request
- name: CreateMyWorkspaceResponse
  property_count: 4
  slug: linkbreakers-com-create-my-workspace-response
- name: CreateThankYouLinkRequest
  property_count: 16
  slug: linkbreakers-com-create-thank-you-link-request
- name: CreateWorkspaceTokenRequest represents the request to create a new workspace token
  property_count: 3
  slug: linkbreakers-com-create-workspace-token-request
- name: Request to update a custom domain
  property_count: 1
  slug: linkbreakers-com-custom-domains-service-update-body
- name: Request to update a directory
  property_count: 3
  slug: linkbreakers-com-directories-service-update-body
- name: Request to stop showing the over-limit notice for one limit until its next cycle
  property_count: 1
  slug: linkbreakers-com-dismiss-allowance-notice-request
- name: Request to read a claim link
  property_count: 1
  slug: linkbreakers-com-get-agent-claim-request
- name: GetAttributeMetricRequest
  property_count: 7
  slug: linkbreakers-com-get-attribute-metric-request
- name: GetAttributeValuesRequest
  property_count: 8
  slug: linkbreakers-com-get-attribute-values-request
- name: GetBreakdownRequest retrieves a ranked breakdown of events by any dimension
  property_count: 8
  slug: linkbreakers-com-get-breakdown-request
- name: Response containing the setup guide of a custom domain
  property_count: 1
  slug: linkbreakers-com-get-custom-domain-setup-guide-response
- name: Response containing the directory details
  property_count: 1
  slug: linkbreakers-com-get-directory-response
- name: GetGeoBreakdownRequest retrieves geographic distribution of events
  property_count: 8
  slug: linkbreakers-com-get-geo-breakdown-request
- name: GetGoogleFormsIntegrationResponse
  property_count: 1
  slug: linkbreakers-com-get-google-forms-integration-response
- name: GetGroupedTimeSeriesRequest fetches time-bucketed event data grouped by a dimension
  property_count: 9
  slug: linkbreakers-com-get-grouped-time-series-request
- name: GetLinkSettingResponse
  property_count: 1
  slug: linkbreakers-com-get-link-setting-response
- name: GetVisitorTrendsRequest retrieves new vs returning visitor trends
  property_count: 7
  slug: linkbreakers-com-get-visitor-trends-request
- name: GetWidgetSummaryResponse
  property_count: 1
  slug: linkbreakers-com-get-widget-summary-response
- name: Request to import a media file
  property_count: 4
  slug: linkbreakers-com-import-media-request
- name: Job
  property_count: 9
  slug: linkbreakers-com-job
- name: The workspace's allowances
  property_count: 3
  slug: linkbreakers-com-list-allowances-response
- name: ListApiScopesResponse
  property_count: 1
  slug: linkbreakers-com-list-api-scopes-response
- name: Response containing a list of custom domains
  property_count: 3
  slug: linkbreakers-com-list-custom-domains-response
- name: ListDashboardsResponse
  property_count: 3
  slug: linkbreakers-com-list-dashboards-response
- name: ListDetectedGoogleFormsResponse
  property_count: 1
  slug: linkbreakers-com-list-detected-google-forms-response
- name: Response containing a list of directories
  property_count: 3
  slug: linkbreakers-com-list-directories-response
- name: ListResponse
  property_count: 3
  slug: linkbreakers-com-list-response
- name: Request to start replacing a media item's file
  property_count: 4
  slug: linkbreakers-com-media-service-create-replace-upload-body
- name: Request to replace a media item's file with one fetched server-side
  property_count: 3
  slug: linkbreakers-com-media-service-replace-import-body
- name: Member
  property_count: 17
  slug: linkbreakers-com-member
- name: MembersServiceUpdateBody
  property_count: 5
  slug: linkbreakers-com-members-service-update-body
- name: PageThemeTemplate
  property_count: 22
  slug: linkbreakers-com-page-theme-template
- name: RequestEmailVerificationRequest
  property_count: 1
  slug: linkbreakers-com-request-email-verification-request
- name: SettingsServiceUpdateLinkSettingBody
  property_count: 1
  slug: linkbreakers-com-settings-service-update-link-setting-body
- name: SwitchWorkspaceResponse
  property_count: 4
  slug: linkbreakers-com-switch-workspace-response
- name: SyncGoogleFormsResponse
  property_count: 2
  slug: linkbreakers-com-sync-google-forms-response
- name: Response containing the updated directory
  property_count: 1
  slug: linkbreakers-com-update-directory-response
- name: UpdateGoogleFormsIntegrationRequest
  property_count: 1
  slug: linkbreakers-com-update-google-forms-integration-request
- name: UpdateLinkSettingResponse
  property_count: 1
  slug: linkbreakers-com-update-link-setting-response
- name: UpdateMeRequest
  property_count: 4
  slug: linkbreakers-com-update-me-request
- name: Response containing the status of a custom domain
  property_count: 1
  slug: linkbreakers-com-validation-instructions-custom-domain-response
- name: Request to create a new workflow step
  property_count: 7
  slug: linkbreakers-com-workflow-steps-service-create-body
- name: Workspace
  property_count: 22
  slug: linkbreakers-com-workspace
- name: WorkspaceTokensServiceUpdateBody
  property_count: 3
  slug: linkbreakers-com-workspace-tokens-service-update-body
jsonld:
- class_count: 120
  name: Linkbreakers Com Context
  property_count: 214
  slug: linkbreakers-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.linkbreakers.com requiring OAuth.
  name: linkbreakers-com MCP Server
  slug: linkbreakers-com-mcp-yml
modified: '2026-10-30'
name: linkbreakers-com
nav: Providers
network: true
overview: 'linkbreakers-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Agent Identity API, Allowances API, Analytics Dashboard API, and 28 more. Tagged areas include QR Codes, Lead Capture, Webhook, and SDK.


  The linkbreakers-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  linkbreakers-com''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, support, and 43 more developer resources.'
plans:
- name: linkbreakers-com Plans Pricing
  plan_count: 2
  slug: linkbreakers-com-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 3
  name: linkbreakers-com Rate Limits
  slug: linkbreakers-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 118
  extends:
  - spectral:oas
  name: linkbreakers-com API Rules
  rule_count: 77
  severity_counts:
    error: 61
    hint: 0
    info: 3
    warn: 13
  slug: linkbreakers-com-rules
scopes:
- name: linkbreakers-com Scopes
  scope_count: 30
  slug: linkbreakers-com-scopes
  summary_line: 30 scopes
score:
  band: exemplar
  composite: 73.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 66.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.14
  coverage:
    artifact_dirs: 44
    catalog_earned: 80.8
    catalog_earned_first_party: 20.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 73.4
    developer_ergonomics: 71.4
    discoverability: 76.7
    operational_transparency: 71.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 73.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 31
    mcp: first-party
    skills: unknown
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
    score: 38.9
screenshot: https://apis.io/screenshots/linkbreakers-com/linkbreakers-com-2026-11-03T134913.png
security:
- kind: authentication
  name: linkbreakers-com Authentication
  slug: linkbreakers-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: linkbreakers-com Domain Security
  slug: linkbreakers-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: linkbreakers-com Vulnerability Disclosure
  slug: linkbreakers-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: create-link
  slug: linkbreakers-com-create-link
  url: https://artifacts.apis.io/linkbreakers-com/skills/linkbreakers-com-create-link.md
- name: create-workflow-step
  slug: linkbreakers-com-create-workflow-step
  url: https://artifacts.apis.io/linkbreakers-com/skills/linkbreakers-com-create-workflow-step.md
- name: list-events
  slug: linkbreakers-com-list-events
  url: https://artifacts.apis.io/linkbreakers-com/skills/linkbreakers-com-list-events.md
- name: list-visitors
  slug: linkbreakers-com-list-visitors
  url: https://artifacts.apis.io/linkbreakers-com/skills/linkbreakers-com-list-visitors.md
- name: update-qrcode-design
  slug: linkbreakers-com-update-qrcode-design
  url: https://artifacts.apis.io/linkbreakers-com/skills/linkbreakers-com-update-qrcode-design.md
slug: linkbreakers-com
tags:
- QR Codes
- Lead Capture
- Webhook
- SDK
website: https://linkbreakers.com/
---
