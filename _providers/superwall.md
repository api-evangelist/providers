---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 159
  human_in_the_loop: 5
  name: Superwall Agentic Access
  operation_count: 285
  slug: superwall-agentic-access
  summary_line: 285 operations · 159 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: CRUD for organization-scoped App Store Connect API key configurations. Pairs with the transparent proxy at `/app-store-connect/proxy/:team_id/*`.
  name: Superwall App Store Connect Configurations V2 API
  phrasing_intents:
  - id: appStoreConnectV2.listAscConfigurations
    intent: List App Store Connect configurations
    question: Which App Store Connect configurations exist for my organization?
  - id: appStoreConnectV2.createAscConfiguration
    intent: Create an App Store Connect configuration
    question: How do I connect my App Store Connect team to Superwall?
  - id: appStoreConnectV2.getAscConfiguration
    intent: Get an App Store Connect configuration
    question: What key and team ID does a given App Store Connect configuration use?
  - id: appStoreConnectV2.updateAscConfiguration
    intent: Update an App Store Connect configuration
    question: Can I rotate the private key on an existing App Store Connect configuration?
  - id: appStoreConnectV2.deleteAscConfiguration
    intent: Delete an App Store Connect configuration
    question: How do I disconnect an App Store Connect team?
  phrasing_ops: 5
  slug: superwall-app-store-connect-configurations-v2-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: Request, track and cancel the erasure of an end user's data (GDPR Art. 17).
  name: Superwall App User Erasures V2 API
  phrasing_intents:
  - id: appUserErasuresv2.listAppUserErasures
    intent: List user erasure requests
    question: Which users have requested their data be erased across my apps?
  - id: appUserErasuresv2.createAppUserErasure
    intent: Request erasure of an app user
    question: How do I erase a user's data across all apps in my project?
  - id: appUserErasuresv2.retrieveAppUserErasure
    intent: Get one user erasure request
    question: What is the status of a specific erasure request?
  - id: appUserErasuresv2.cancelAppUserErasure
    intent: Cancel a scheduled user erasure
    question: Can I stop an erasure request before it runs?
  phrasing_ops: 4
  slug: superwall-app-user-erasures-v2-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: Manage the browser-origin allowlist used to authorize WEBAPP checkout for an application.
  name: Superwall Application Webapp Origins V2 API
  phrasing_intents:
  - id: applicationWebappOriginsv2.listWebappOrigins
    intent: List allowed webapp origins
    question: Which browser origins are allowed for my web app?
  - id: applicationWebappOriginsv2.createWebappOrigin
    intent: Add a webapp origin to the allowlist
    question: How do I allow a browser origin for my web app?
  - id: applicationWebappOriginsv2.deleteWebappOrigin
    intent: Remove a webapp origin from the allowlist
    question: How do I block a browser origin for my web app?
  phrasing_ops: 3
  slug: superwall-application-webapp-origins-v2-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: Manage media assets (images and videos) for reuse across paywalls.
  name: Superwall Assets V2 API
  phrasing_intents:
  - id: assetsv2.listAssets
    intent: List an application's assets
    question: What images and videos are stored for my application?
  - id: assetsv2.createAsset
    intent: Create or update an asset
    question: How do I upload a new image or video for paywalls?
  - id: assetsv2.retrieveAsset
    intent: Get an asset
    question: How do I fetch one asset by ID?
  - id: assetsv2.deleteAsset
    intent: Delete an asset
    question: How do I delete an asset I no longer need?
  - id: assetsv2.generateUploadUrl
    intent: Get a presigned upload URL
    question: How do I upload a file before creating an asset record?
  - id: assetsv2.discoverAssets
    intent: Scan paywalls for images and create assets
    question: How do I import all images found in my paywalls into assets?
  phrasing_ops: 6
  slug: superwall-assets-v2-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: 'Query the V2 API audit log. Each entry records one served request: the caller, endpoint, outcome, and any auth/authz failure. Scoped to an organization.'
  name: Superwall Audit Logs V2 API
  phrasing_intents:
  - id: auditlogsv2.listAuditLogs
    intent: List audit log entries
    question: Who made changes to my organization's settings and when?
  - id: auditlogsv2.retrieveAuditLog
    intent: Get one audit log entry
    question: Who changed a billing setting recently?
  phrasing_ops: 2
  slug: superwall-audit-logs-v2-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: Manage campaigns, placements, and audiences. A Campaign controls when and to whom paywalls are displayed. Campaigns are scoped to a specific application (per-platform) since triggers and audience rule
  name: Superwall Campaigns V2 API
  phrasing_intents:
  - id: campaignsv2.listCampaigns
    intent: List message campaigns
    question: Which message campaigns are set up on my app?
  - id: campaignsv2.createCampaign
    intent: Create a campaign
    question: How do I create a new campaign for my application?
  - id: campaignsv2.getCampaignOverviewStats
    intent: Get campaign overview stats
    question: How many users and conversions did my campaigns get?
  - id: campaignsv2.getEventProperties
    intent: List event properties for campaign rules
    question: What property keys can I use in a campaign targeting rule?
  - id: campaignsv2.listWebPaywallDomains
    intent: List web paywall domains
    question: What subdomain and base domain does my web paywall use?
  - id: campaignsv2.retrieveCampaign
    intent: Get a campaign
    question: How do I look up one campaign by ID?
  - id: campaignsv2.updateCampaign
    intent: Update a campaign's description or notes
    question: Can I change a campaign's description?
  - id: campaignsv2.getCampaignAssignmentCounts
    intent: Count viewers per campaign audience
    question: How many users saw each treatment in my campaign?
  phrasing_ops: 34
  slug: superwall-campaigns-v2-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: Annotations mark what happened on an application's timeline, such as a release, a feature by the App Store or a marketing campaign. Every time-series chart for the application draws them, for everyone
  name: Superwall Chart Annotations API
  phrasing_intents:
  - id: chartannotationsv2.listChartAnnotations
    intent: List chart annotations
    question: What annotations have been added to my application's charts?
  - id: chartannotationsv2.createChartAnnotation
    intent: Add a chart annotation
    question: How do I mark an event on every chart with a label?
  - id: chartannotationsv2.retrieveChartAnnotation
    intent: Get a chart annotation
    question: What label and time does a specific chart annotation have?
  - id: chartannotationsv2.updateChartAnnotation
    intent: Edit a chart annotation
    question: Can I change the label or time of an existing chart annotation?
  - id: chartannotationsv2.deleteChartAnnotation
    intent: Remove a chart annotation
    question: How do I remove an annotation from every chart permanently?
  phrasing_ops: 5
  slug: superwall-chart-annotations-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: Query chart data for analytics and reporting. Includes revenue metrics, subscription data, user analytics, and paywall performance. Chart data is read-only; annotations drawn on charts are managed wit
  name: Superwall Charts V2 API
  phrasing_intents:
  - id: chartsv2.getChartData
    intent: Query chart data for an application
    question: How do I chart revenue per day for my app?
  - id: chartsv2.getChartDefinitions
    intent: List chart definitions for an application
    question: Which metrics and dimensions can I chart for my app?
  - id: chartsv2.getFilterValues
    intent: Get selectable values for a chart filter
    question: Which countries or placements can I filter a chart by?
  - id: chartsv2.getAcquisitionCohortReport
    intent: Report acquisition cohorts by campaign or country
    question: How do I measure install-to-trial and revenue for my ad campaigns?
  phrasing_ops: 4
  slug: superwall-charts-v2-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: Hosted, spend-capped AI inference for the Superwall CLI when no local coding agent is available.
  name: Superwall CLI Agent V2 API
  phrasing_intents:
  - id: cliAgent.getStatus
    intent: Check CLI agent credit status
    question: How many CLI agent credits are left on my account?
  - id: cliAgent.createCompletion
    intent: Run a CLI agent chat completion
    question: Can I send a chat message to the CLI agent and get a completion back?
  phrasing_ops: 2
  slug: superwall-cli-agent-v2-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: Report subscription lifecycle events from a custom store's own billing system.
  name: Superwall Custom Store Events API
  phrasing_intents:
  - id: customStoreEvents.ingestCustomStoreEvents
    intent: Report custom store subscription events
    question: How do I report a purchase from my own in-app store?
  phrasing_ops: 1
  slug: superwall-custom-store-events-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: 'Manage the custom stores of a project: stores that sell through the customer''s own checkout.'
  name: Superwall Custom Stores API
  phrasing_intents:
  - id: customStores.listCustomStores
    intent: List custom stores in a project
    question: Which custom stores exist in my project?
  - id: customStores.createCustomStore
    intent: Create a custom store
    question: How do I add a custom store to a project?
  - id: customStores.updateCustomStore
    intent: Rename or move a custom store's reporting start date
    question: Can I change the name of a custom store?
  - id: customStores.deleteCustomStore
    intent: Delete a custom store
    question: Can I delete a custom store that still has products?
  - id: customStores.getCustomStoreCheckoutEndpoint
    intent: Get a custom store's checkout endpoint
    question: Where does Superwall send checkout URLs for a custom store?
  - id: customStores.putCustomStoreCheckoutEndpoint
    intent: Set a custom store's checkout endpoint
    question: How do I have Superwall call my endpoint for a custom store's checkouts?
  - id: customStores.deleteCustomStoreCheckoutEndpoint
    intent: Remove a custom store's checkout endpoint
    question: How do I stop Superwall calling my endpoint for a custom store?
  - id: customStores.rotateCustomStoreCheckoutSecret
    intent: Rotate a custom store's checkout signing secret
    question: How do I rotate the signing secret on a custom store's checkout endpoint?
  phrasing_ops: 8
  slug: superwall-custom-stores-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: Demand Score analytics used by the dashboard. Requires charts:read scope.
  name: Superwall Demand Score V2 API
  phrasing_intents:
  - id: demandScorev2.queryDemandScore
    intent: Query Demand Score data
    question: How do I pull Demand Score data for my app?
  - id: demandScorev2.generateDemandScoreReport
    intent: Generate a Demand Score AI report
    question: Can I get an AI report of Demand Score data for a date range?
  - id: demandScorev2.launchDemandScoreExperiment
    intent: Create a Demand Score audience
    question: How do I create a Demand Score audience for an app?
  phrasing_ops: 3
  slug: superwall-demand-score-v2-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: Manage entitlements and manual grants. An Entitlement represents a feature or capability that can be unlocked for users through product purchases or manual grants. Entitlements are scoped to a project
  name: Superwall Entitlements V2 API
  phrasing_intents:
  - id: entitlementsv2.listEntitlements
    intent: List entitlements in a project
    question: Which entitlements are defined in my Superwall project?
  - id: entitlementsv2.createEntitlement
    intent: Create an entitlement
    question: How do I define a new entitlement for a product?
  - id: entitlementsv2.retrieveEntitlement
    intent: Get an entitlement
    question: What products and metadata does a given entitlement have?
  - id: entitlementsv2.updateEntitlement
    intent: Update an entitlement
    question: Can I rename an existing entitlement or change its products?
  - id: entitlementsv2.deleteEntitlement
    intent: Delete an entitlement
    question: How do I remove an entitlement I no longer offer?
  - id: entitlementsv2.listGrants
    intent: List manual grants of an entitlement
    question: Which users have been manually granted a particular entitlement?
  - id: entitlementsv2.createGrant
    intent: Grant an entitlement to a device
    question: How do I give a user a one-time entitlement on their device?
  - id: entitlementsv2.revokeGrant
    intent: Revoke a manual entitlement grant
    question: How do I take back an entitlement I granted by mistake?
  phrasing_ops: 8
  slug: superwall-entitlements-v2-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: View event logs and retry failed event deliveries. Events represent messages sent to webhook endpoints.
  name: Superwall Events V2 API
  phrasing_intents:
  - id: eventsv2.listEvents
    intent: List webhook events for a project
    question: What webhook events has Superwall received for my project?
  - id: eventsv2.retrieveEvent
    intent: Get a webhook event
    question: How do I see the payload of one webhook event?
  - id: eventsv2.listEventAttempts
    intent: List delivery attempts for a webhook event
    question: Did my webhook endpoint fail to receive a particular event?
  - id: eventsv2.retryEvent
    intent: Retry delivering a webhook event to an endpoint
    question: How do I resend a webhook event to a specific endpoint?
  phrasing_ops: 4
  slug: superwall-events-v2-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: Configure an application's Google Play service-account credentials and Real-Time Developer Notification delivery.
  name: Superwall Google Play V2 API
  phrasing_intents:
  - id: googleplayv2.getGooglePlayConfiguration
    intent: Get the Google Play configuration
    question: What Google Play credentials are stored for my app?
  - id: googleplayv2.saveGooglePlayConfiguration
    intent: Save Google Play credentials
    question: How do I connect my Android app to Google Play notifications?
  - id: googleplayv2.deleteGooglePlayConfiguration
    intent: Delete Google Play credentials
    question: How do I disconnect Google Play notifications from my app?
  - id: googleplayv2.validateGooglePlayConfiguration
    intent: Validate Google Play credentials
    question: Can I check a service account key against Google before saving it?
  - id: googleplayv2.listGooglePlayPubsubTopics
    intent: List topics the app can publish to
    question: Which Pub/Sub topics can Google Play publish to?
  - id: googleplayv2.createGooglePlayPubsubTopic
    intent: Create a Google Play notifications topic
    question: How do I create a Pub/Sub topic for Google Play notifications?
  - id: googleplayv2.setGooglePlayPubsubSubscription
    intent: Set the Google Play subscription
    question: How do I point Google Play notifications at my topic?
  - id: googleplayv2.getGooglePlayEventDiagnostics
    intent: Check Google Play notification traffic
    question: Are Google Play notifications actually reaching my app?
  phrasing_ops: 8
  slug: superwall-google-play-v2-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: Query manual entitlement grants by device or user.
  name: Superwall Grants V2 API
  phrasing_intents:
  - id: grantsv2.listGrantsByDevice
    intent: List manual grants for a device
    question: Which manual grants have been issued to a particular device?
  phrasing_ops: 1
  slug: superwall-grants-v2-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: Bulk import of users, aliases, attributes and subscription history into the subscriptions source of truth.
  name: Superwall Imports API
  phrasing_intents:
  - id: imports.importUsers
    intent: Import users and their subscription history
    question: How do I load a batch of users and their subscription history into the subscriptions store?
  phrasing_ops: 1
  slug: superwall-imports-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: 'Custom event names for one project/integration pair, read by integration-router on the webhook ingestion path. Authenticated with the internal service token as Authorization: Bearer <token>.'
  name: Superwall Integration Event Names (Service) API
  phrasing_intents:
  - id: integrationeventnamesv2.getEventNameMappings
    intent: Get custom event name mappings for an integration
    question: What custom event names are configured for my project and integration?
  phrasing_ops: 1
  slug: superwall-integration-event-names-service-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: User-centric endpoints. These endpoints only require user authentication and do not require organization context.
  name: Superwall Me V2 API
  phrasing_intents:
  - id: me.getSelf
    intent: Get my own profile
    question: What is my own Superwall profile?
  - id: me.listOrganizations
    intent: List organizations I'm in
    question: Which organizations am I a member of?
  - id: me.createOrganization
    intent: Create an organization
    question: How do I create a new organization as owner?
  - id: me.createAgentToken
    intent: Exchange a WorkOS token for an agent token
    question: How do I turn my WorkOS access token into a short-lived agent token?
  - id: me.refreshEmailVerification
    intent: Repair my email verification state
    question: How do I fix my email verification state if it drifted?
  phrasing_ops: 5
  slug: superwall-me-v2-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: Onboarding milestone state for an application. Read-only; aggregates SDK events, product, and paywall signals for the dashboard quickstart guide.
  name: Superwall Onboarding V2 API
  phrasing_intents:
  - id: onboardingv2.getOnboardingContext
    intent: Check onboarding milestones for an app
    question: Which onboarding steps has my application completed?
  phrasing_ops: 1
  slug: superwall-onboarding-v2-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: Manage dashboard member project access and organization API key project restrictions.
  name: Superwall Organization Access V2 API
  phrasing_intents:
  - id: accessv2.listMembers
    intent: List members of an organization
    question: Who are the members of my organization?
  - id: accessv2.inviteMember
    intent: Invite a member to an organization
    question: How do I add a new person to my organization?
  - id: accessv2.updateMember
    intent: Change a member's role or access mode
    question: Can I change a member's role in my organization?
  - id: accessv2.removeMember
    intent: Remove a member from an organization
    question: How do I remove someone from my organization?
  - id: accessv2.replaceMemberProjects
    intent: Replace a member's project assignments
    question: How do I replace the projects a member has access to?
  - id: accessv2.revokeInvitation
    intent: Revoke a pending organization invitation
    question: How do I cancel an invitation that hasn't been accepted yet?
  - id: accessv2.listApiKeys
    intent: List an organization's API keys
    question: What organization API keys exist for my account?
  - id: accessv2.createApiKey
    intent: Create an organization API key
    question: How do I generate a new API key scoped to certain projects?
  phrasing_ops: 11
  slug: superwall-organization-access-v2-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: Manage organization settings.
  name: Superwall Organizations V2 API
  phrasing_intents:
  - id: organizationsv2.getOrganization
    intent: Get an organization's settings
    question: What are the settings of a Superwall organization?
  - id: organizationsv2.updateOrganization
    intent: Rename an organization
    question: How do I rename an organization?
  phrasing_ops: 2
  slug: superwall-organizations-v2-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: 'Resolve a numeric paywall id to its identifier. Authenticated with a preview capability (sat_ or API-minted pvt_) from the debugger deep link, sent as Authorization: Bearer <token>.'
  name: Superwall Paywall Resolver (Public) API
  phrasing_intents:
  - id: paywallresolvev2.resolvePaywall
    intent: Look up a paywall by ID
    question: How do I get the name of a paywall from its ID?
  - id: paywallresolvev2.listPreviewPaywalls
    intent: List paywalls available for preview
    question: Which paywalls can I preview in the paywall picker?
  phrasing_ops: 2
  slug: superwall-paywall-resolver-public-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  conformant_ops: 1
  description: Browse the global paywall template catalog. This endpoint is public and returns only globally-available templates.
  name: Superwall Paywall Templates (Public) API
  phrasing_intents:
  - id: paywalltemplatesv2.listTemplates
    intent: List public paywall templates
    question: What paywall templates are available to embed?
  phrasing_ops: 1
  slug: superwall-paywall-templates-public-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: Manage paywalls and paywall templates. A Paywall is a monetization screen shown to users. Paywalls are scoped to a specific application (per-platform) since their design and behavior are platform-spec
  name: Superwall Paywalls V2 API
  phrasing_intents:
  - id: paywallsv2.listPaywalls
    intent: List paywalls in an application
    question: Which paywalls exist in my application?
  - id: paywallsv2.createPaywall
    intent: Create a paywall
    question: How do I create a paywall from a template?
  - id: paywallsv2.retrieveTemplate
    intent: Get a paywall template
    question: What does a specific paywall template contain?
  - id: paywallsv2.createPreviewToken
    intent: Create a device preview token
    question: How do I preview a paywall on a device?
  - id: paywallsv2.retrievePreviewImages
    intent: Get preview images of a paywall
    question: What does my paywall look like in a preview?
  - id: paywallsv2.retrievePaywall
    intent: Get a paywall
    question: What are the settings of a specific paywall?
  - id: paywallsv2.updatePaywall
    intent: Update a paywall
    question: How do I change the presentation style of a paywall?
  - id: paywallsv2.publishPaywall
    intent: Publish a paywall's draft
    question: How do I publish the latest draft of a paywall?
  phrasing_ops: 17
  slug: superwall-paywalls-v2-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: 'Manage products (in-app purchases and subscriptions). A Product represents a purchasable item shown on paywalls. Products are scoped to a project (cross-platform) rather than a single application, so '
  name: Superwall Products V2 API
  phrasing_intents:
  - id: productsv2.listProducts
    intent: List a project's products
    question: Which products are set up in my project?
  - id: productsv2.createProduct
    intent: Create a product
    question: How do I add a new product to an application?
  - id: productsv2.getAppStoreConnectProducts
    intent: Check App Store Connect sync status
    question: Are my App Store Connect products imported yet?
  - id: productsv2.getGooglePlayProducts
    intent: Check Google Play sync status
    question: Are my Google Play products imported yet?
  - id: productsv2.listStoreProducts
    intent: List store products for import
    question: Which Stripe or Google Play products can I import?
  - id: productsv2.listStoreProductPrices
    intent: List prices for a store product
    question: What prices and billing plans does a store product offer?
  - id: productsv2.importStoreProduct
    intent: Import a store product
    question: How do I import a Stripe or Google Play product into my project?
  - id: productsv2.getProductDeleteImpact
    intent: Check what prevents a product from being deleted
    question: Why can't I delete a product?
  phrasing_ops: 11
  slug: superwall-products-v2-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: The Project Transfers V2 API from Superwall — 6 operation(s) for project transfers v2.
  name: Superwall Project Transfers V2 API
  phrasing_intents:
  - id: projectTransfersV2.createProjectTransfer
    intent: Transfer a project to an organization
    question: How do I hand a project over to another organization?
  - id: projectTransfersV2.getProjectTransfer
    intent: Check a project transfer
    question: Has the transfer of a project to another organization gone through?
  - id: projectTransfersV2.resendProjectTransfer
    intent: Resend a project transfer email
    question: Can I resend the transfer invite email?
  - id: projectTransfersV2.cancelProjectTransfer
    intent: Cancel a project transfer
    question: Can I cancel a project transfer before it's accepted?
  - id: projectTransfersV2.resolveProjectTransfer
    intent: Resolve a project transfer token
    question: How do I accept a project transfer using its token?
  - id: projectTransfersV2.acceptProjectTransfer
    intent: Accept a project transfer
    question: How do I accept a project transfer I received?
  - id: projectTransfersV2.declineProjectTransfer
    intent: Decline a project transfer
    question: Can I turn down a project transfer?
  phrasing_ops: 7
  slug: superwall-project-transfers-v2-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: Manage projects for cross-platform app grouping. A Project groups multiple Applications (one per platform) for unified management.
  name: Superwall Projects V2 API
  phrasing_intents:
  - id: projectsv2.listProjects
    intent: List projects in an organization
    question: Which projects belong to my organization?
  - id: projectsv2.createProject
    intent: Create a project
    question: How do I create a new project?
  - id: projectsv2.convertApplicationToProject
    intent: Convert a standalone app into a project
    question: Can I turn an existing standalone application into a project?
  - id: projectsv2.retrieveApplication
    intent: Get a standalone application
    question: What are the details of a standalone application?
  - id: projectsv2.retrieveProject
    intent: Get a project
    question: How do I look up a project by ID?
  - id: projectsv2.updateProject
    intent: Rename or update project metadata
    question: Can I rename a project?
  - id: projectsv2.archiveProject
    intent: Archive a project
    question: How do I archive a project?
  - id: projectsv2.unarchiveProject
    intent: Unarchive a project
    question: Can I bring an archived project back?
  phrasing_ops: 24
  slug: superwall-projects-v2-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: Proxy ClickHouse queries scoped to an organization. Compatible with the clickhouse-client CLI via --url flag.
  name: Superwall Query V2 API
  phrasing_intents:
  - id: queryv2.queryClickhousePost
    intent: Run a ClickHouse query via POST
    question: Can I POST a long SQL query to ClickHouse instead of passing it in the URL?
  - id: queryv2.queryClickhouseGet
    intent: Run a ClickHouse query via GET
    question: Can I run a raw SQL query against ClickHouse through the API?
  phrasing_ops: 2
  slug: superwall-query-v2-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: Manage retention configurations used by the realtime worker. Configurations are stored in Superwall and are not synced to Apple default-message APIs.
  name: Superwall Retention Configurations V2 API
  phrasing_intents:
  - id: retentionConfigurationsV2.listRetentionConfigurations
    intent: List retention configurations for an app
    question: Which retention configurations exist for my app's in-app purchase?
  - id: retentionConfigurationsV2.createRetentionConfiguration
    intent: Create a retention configuration
    question: How do I show a retention message to users who leave my app?
  - id: retentionConfigurationsV2.listRetentionConfigurationGroups
    intent: List retention configuration groups
    question: What logical groups of retention configurations exist for my app?
  - id: retentionConfigurationsV2.createRetentionConfigurationGroup
    intent: Create a group of retention configurations
    question: Can I deploy retention configurations for several products and locales in one workflow?
  - id: retentionConfigurationsV2.listRetentionPromotionalOfferOptions
    intent: List promotional offers for an offer product
    question: Which promotional offers can I use for a given offer product?
  - id: retentionConfigurationsV2.getRetentionSubscriptionGroupMap
    intent: Map subscription groups to products
    question: Which App Store Connect subscription group does each product belong to?
  - id: retentionConfigurationsV2.deleteRetentionConfigurationGroup
    intent: Delete a retention configuration group
    question: How do I remove a whole group of retention configurations at once?
  - id: retentionConfigurationsV2.updateRetentionConfigurationGroup
    intent: Update a retention configuration group
    question: Can I rename a retention configuration group?
  phrasing_ops: 12
  slug: superwall-retention-configurations-v2-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: Manage Apple default message mappings by environment, product, and locale.
  name: Superwall Retention Default Messages V2 API
  phrasing_intents:
  - id: retentionDefaultMessagesV2.listRetentionDefaultMessageGroups
    intent: List retention default message groups
    question: Which logical groups of default retention messages exist for my app?
  - id: retentionDefaultMessagesV2.createRetentionDefaultMessageGroup
    intent: Create a retention default message group
    question: How do I group default retention messages by product and locale?
  - id: retentionDefaultMessagesV2.syncRetentionDefaultMessageGroup
    intent: Sync a retention default message group to Apple
    question: How do I push unsynced retention default mappings to Apple?
  - id: retentionDefaultMessagesV2.updateRetentionDefaultMessageGroup
    intent: Rename or update a retention default message group
    question: Can I rename a retention default message group?
  - id: retentionDefaultMessagesV2.deleteRetentionDefaultMessageGroup
    intent: Delete a retention default message group
    question: How do I delete a retention default message group and its mappings?
  - id: retentionDefaultMessagesV2.createRetentionDefaultMessagesForProducts
    intent: Create default messages for several products at once
    question: Can I set the same default retention message across multiple products in one call?
  - id: retentionDefaultMessagesV2.listRetentionDefaultMessages
    intent: List retention default message mappings
    question: Which default retention message mappings exist for my app?
  - id: retentionDefaultMessagesV2.createRetentionDefaultMessage
    intent: Create a retention default message mapping
    question: How do I set a default retention message for one product and locale?
  phrasing_ops: 9
  slug: superwall-retention-default-messages-v2-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: Manage retention messages for Apple subscription win-back. Messages are stored locally and uploaded to Apple for review.
  name: Superwall Retention Messages V2 API
  phrasing_intents:
  - id: retentionMessagesV2.listRetentionMessages
    intent: List retention messages for an app
    question: Which retention messages are set up for my app?
  - id: retentionMessagesV2.createRetentionMessage
    intent: Create a retention message
    question: How do I add a retention message for a specific locale?
  - id: retentionMessagesV2.listRetentionMessageGroups
    intent: List retention message groups
    question: What logical groups of retention messages exist?
  - id: retentionMessagesV2.createRetentionMessageGroup
    intent: Create a logical retention message group
    question: How do I group several retention messages together?
  - id: retentionMessagesV2.createRetentionMessageGroupFromMessage
    intent: Wrap a message in a group
    question: How do I put a single retention message into a group?
  - id: retentionMessagesV2.createRetentionMessageGroupFromMessages
    intent: Group existing messages together
    question: How do I group several ungrouped retention messages?
  - id: retentionMessagesV2.uploadRetentionMessageGroup
    intent: Upload a message group to Apple
    question: How do I upload the variants of a message group to Apple?
  - id: retentionMessagesV2.updateRetentionMessageGroup
    intent: Update a retention message group
    question: How do I change which messages belong to a group?
  phrasing_ops: 11
  slug: superwall-retention-messages-v2-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: Dashboard onboarding actions for Apple retention messaging setup.
  name: Superwall Retention Messaging Onboarding V2 API
  phrasing_intents:
  - id: retentionOnboardingV2.getRetentionOnboardingStatus
    intent: Check an app's retention messaging onboarding status
    question: Has my app finished the retention messaging onboarding?
  - id: retentionOnboardingV2.checkRetentionAppleAccess
    intent: Check Apple retention messaging access
    question: Do I have access to Apple's retention messaging for an app?
  - id: retentionOnboardingV2.configureRetentionSandboxRealtimeUrl
    intent: Set the sandbox retention realtime URL
    question: How do I point sandbox retention messaging at my own server?
  - id: retentionOnboardingV2.findRetentionSandboxSubscription
    intent: Find the active sandbox subscription
    question: Which sandbox subscription is active for my app?
  - id: retentionOnboardingV2.startRetentionSandboxPerformanceTest
    intent: Start a sandbox retention performance test
    question: How do I run a sandbox performance test for retention messaging?
  - id: retentionOnboardingV2.checkRetentionSandboxPerformanceTest
    intent: Check a sandbox retention performance test result
    question: Has my sandbox retention performance test finished?
  - id: retentionOnboardingV2.configureRetentionProductionRealtimeUrl
    intent: Set the production retention realtime URL
    question: How do I point production retention messaging at my own server?
  - id: retentionOnboardingV2.checkRetentionProductionRealtimeUrl
    intent: Check the production retention realtime URL
    question: Is my production retention realtime URL reachable?
  phrasing_ops: 8
  slug: superwall-retention-messaging-onboarding-v2-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: The retentionCampaignsV2 API from Superwall — 7 operation(s) for retentioncampaignsv2.
  name: Superwall Retention Campaigns V2 API
  phrasing_intents:
  - id: retentionCampaignsV2.createRetentionCampaignConfiguration
    intent: Create a retention campaign configuration
    question: How do I set up a retention offer for a message group?
  - id: retentionCampaignsV2.listRetentionCampaigns
    intent: List retention campaigns
    question: Which retention campaigns are running for my app?
  - id: retentionCampaignsV2.createRetentionCampaign
    intent: Create a retention campaign
    question: Can I ask Superwall to push a retention campaign to my users?
  - id: retentionCampaignsV2.listRetentionPlacementOwners
    intent: List owners of retention placements
    question: Who owns each retention placement in my app?
  - id: retentionCampaignsV2.retrieveRetentionCampaign
    intent: Get a retention campaign
    question: What placements and audiences does a retention campaign use?
  - id: retentionCampaignsV2.updateRetentionCampaign
    intent: Update a retention campaign
    question: Can I change the placements of an existing retention campaign?
  - id: retentionCampaignsV2.syncRetentionCampaign
    intent: Sync a retention campaign
    question: How do I sync a retention campaign after editing its configuration?
  - id: retentionCampaignsV2.activateRetentionCampaign
    intent: Activate a retention campaign
    question: How do I turn on a retention campaign?
  phrasing_ops: 9
  slug: superwall-retentioncampaignsv2-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: 'RevenueCat v1 API-compatible, read-only subscriber view backed by the subscription source of truth: the subscriber object with its entitlements, subscriptions, non-subscriptions, and attributes.'
  name: Superwall RevenueCat V1 (compatible) API
  phrasing_intents:
  - id: revenuecatv1.getSubscriber
    intent: Get a subscriber with entitlements
    question: What entitlements and subscriptions does a user have?
  phrasing_ops: 1
  slug: superwall-revenuecat-v1-compatible-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: 'RevenueCat v2 API-compatible, read-only customer views backed by the subscription source of truth: the customer object, their subscriptions, active entitlements, and identity-group aliases.'
  name: Superwall RevenueCat V2 (compatible) API
  phrasing_intents:
  - id: revenuecatv2.getCustomer
    intent: Get a customer with active entitlements
    question: Which subscriptions and entitlements does a customer currently have?
  - id: revenuecatv2.listCustomerSubscriptions
    intent: List a customer's active subscriptions
    question: What subscriptions is a customer currently paying for?
  - id: revenuecatv2.listCustomerActiveEntitlements
    intent: List a customer's active entitlements
    question: Which features is a customer currently entitled to?
  - id: revenuecatv2.listCustomerAliases
    intent: List a customer's identity aliases
    question: What identifiers belong to a customer's identity group?
  phrasing_ops: 4
  slug: superwall-revenuecat-v2-compatible-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: Manage surveys shown to users after paywall interactions. Surveys collect user feedback such as why they chose not to subscribe. Surveys are scoped to a specific application.
  name: Superwall Surveys V2 API
  phrasing_intents:
  - id: surveysv2.listSurveys
    intent: List non-archived surveys
    question: Which surveys are still live in my application?
  - id: surveysv2.createSurvey
    intent: Create a survey
    question: How do I add a new survey to my application?
  - id: surveysv2.retrieveSurvey
    intent: Get a survey
    question: What are the details of one survey?
  - id: surveysv2.updateSurvey
    intent: Update a survey
    question: Can I change the wording of an existing survey?
  - id: surveysv2.archiveSurvey
    intent: Archive a survey
    question: How do I retire a survey I no longer need?
  - id: surveysv2.duplicateSurvey
    intent: Copy a survey
    question: How do I make a copy of a survey?
  - id: surveysv2.resetAssignments
    intent: Reset user assignments for a survey
    question: Can I let users who already responded to a survey answer again?
  - id: surveysv2.listSurveyPaywalls
    intent: List paywalls using a survey
    question: Which paywalls show a particular survey?
  phrasing_ops: 12
  slug: superwall-surveys-v2-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: Manage users, user attributes, events, and diagnostics for an application.
  name: Superwall Users V2 API
  phrasing_intents:
  - id: usersv2.resolveUser
    intent: Resolve a user ID from an app user ID
    question: How do I turn an app user ID into a Superwall user ID?
  - id: usersv2.getDevicePropertiesSample
    intent: Preview device properties for a paywall
    question: What device properties would a paywall see for a user?
  - id: usersv2.getUserPropertiesSample
    intent: Preview user attributes for a paywall
    question: What user attributes would a paywall see for a user?
  - id: usersv2.getUserAttributes
    intent: Get a user's attributes
    question: What attributes has a user set in the app?
  - id: usersv2.getUserDeviceAttributes
    intent: Get a user's device attributes
    question: Which devices has a particular user logged in from?
  - id: usersv2.listUserEvents
    intent: List a user's events
    question: What events has a user triggered in the app?
  - id: usersv2.retrieveUserEvent
    intent: Get a single user event
    question: How do I look up one event a user triggered?
  - id: usersv2.listUserEventNames
    intent: List user event names
    question: What event names are available for user events?
  phrasing_ops: 14
  slug: superwall-users-v2-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: Alias-aware user subscriptions, aliases, and synced attributes sourced from the subscriptions store.
  name: Superwall Users V3 API
  phrasing_intents:
  - id: usersv3.getUserSubscriptions
    intent: Get a user's subscription history
    question: How do I see a user's full subscription history with aliases?
  - id: usersv3.getUserAliases
    intent: List a user's identity aliases
    question: What identifiers belong to a user's identity group?
  - id: usersv3.getUserAttributes
    intent: Get a user's synced attributes
    question: What attributes are synced for a user?
  - id: usersv3.setUserAttributes
    intent: Set a user's synced attributes
    question: How do I set attributes on a user so they sync to subscriptions and analytics?
  phrasing_ops: 4
  slug: superwall-users-v3-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: Manage head script integrations for web2app paywall pages. Supports Facebook Pixel, Google Tag Manager, Console Logger, and custom scripts.
  name: Superwall Web2App Integrations V2 API
  phrasing_intents:
  - id: web2appintegrationsv2.listWeb2AppIntegrations
    intent: List web-to-app integrations
    question: Which web-to-app integrations are set up in my project?
  - id: web2appintegrationsv2.createWeb2AppIntegration
    intent: Create a web-to-app integration
    question: How do I send web events to my mobile app with a Facebook Pixel integration?
  - id: web2appintegrationsv2.retrieveWeb2AppIntegration
    intent: Get a web-to-app integration
    question: What type and config does one web2app integration have?
  - id: web2appintegrationsv2.updateWeb2AppIntegration
    intent: Update a web-to-app integration
    question: Can I change the config of an existing web2app integration?
  - id: web2appintegrationsv2.deleteWeb2AppIntegration
    intent: Delete a web2app integration
    question: How do I remove a web2app integration from my project?
  phrasing_ops: 5
  slug: superwall-web2app-integrations-v2-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: 'Manage webhook endpoints for receiving real-time event notifications. Delivery formats use dedicated Svix applications: `superwall` (default) and `superwall_v2`. Note: Webhook endpoints use iterator-b'
  name: Superwall Webhooks V2 API
  phrasing_intents:
  - id: webhooksv2.listWebhookEndpoints
    intent: List a project's webhook endpoints
    question: Which URLs am I sending Superwall webhook events to?
  - id: webhooksv2.createWebhookEndpoint
    intent: Create a webhook endpoint
    question: How do I start receiving Superwall events at my own URL?
  - id: webhooksv2.retrieveWebhookEndpoint
    intent: Get a webhook endpoint
    question: What URL and filter does a specific webhook endpoint use?
  - id: webhooksv2.updateWebhookEndpoint
    intent: Update a webhook endpoint
    question: How do I change the URL a webhook endpoint posts to?
  - id: webhooksv2.deleteWebhookEndpoint
    intent: Delete a webhook endpoint
    question: How do I stop sending webhook events to a URL?
  - id: webhooksv2.rotateWebhookSecret
    intent: Rotate a webhook endpoint's signing secret
    question: How do I rotate the signing secret on a webhook endpoint?
  - id: webhooksv2.listWebhookEndpointAttempts
    intent: List delivery attempts for a webhook endpoint
    question: Did my webhook endpoint receive a particular event?
  - id: webhooksv2.getWebhookEndpointStats
    intent: Get delivery statistics for a webhook endpoint
    question: What is the delivery success rate of my webhook endpoint?
  phrasing_ops: 12
  slug: superwall-webhooks-v2-api
- baseURL: https://api.superwall.com
  baseurl_source: declared
  description: Mint WorkOS Admin Portal links for organization administrators to self-configure SSO, Directory Sync, audit log streaming, and domain verification.
  name: Superwall WorkOS Organization Admin API
  phrasing_intents:
  - id: workosv2.createAdminPortalLink
    intent: Generate a WorkOS admin portal link
    question: How do I let an IT admin set up SSO for my organization?
  phrasing_ops: 1
  slug: superwall-workos-organization-admin-api
artifact_total: 59
common:
- group: other
  href: https://artifacts.apis.io/superwall/capabilities/superwall-capability-edges.yml
  title: Superwall Business Capability Map
  type: CapabilityMap
  url: capabilities/superwall-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/superwall/agentic-access/superwall-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/superwall-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/superwall/plans/superwall-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/superwall-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/superwall/rules/superwall-rules.yml
  title: ''
  type: Spectral
  url: rules/superwall-rules.yml
- group: design
  href: https://artifacts.apis.io/superwall/json-ld/superwall-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/superwall-context.jsonld
- group: design
  href: https://artifacts.apis.io/superwall/vocabulary/superwall-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/superwall-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/superwall/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/superwall/data-model/superwall-data-model.yml
  title: ''
  type: DataModel
  url: data-model/superwall-data-model.yml
- group: design
  href: https://artifacts.apis.io/superwall/components/superwall-components.yml
  title: ''
  type: Components
  url: components/superwall-components.yml
- group: build
  href: https://artifacts.apis.io/superwall/cli/superwall-cli.yml
  title: ''
  type: CLI
  url: cli/superwall-cli.yml
- group: operate
  href: https://artifacts.apis.io/superwall/changelog/superwall-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/superwall-changelog.yml
- group: design
  href: https://artifacts.apis.io/superwall/conventions/superwall-conventions.yml
  title: ''
  type: Conventions
  url: conventions/superwall-conventions.yml
- group: auth
  href: https://artifacts.apis.io/superwall/authentication/superwall-authentication.yml
  title: ''
  type: Authentication
  url: authentication/superwall-authentication.yml
- group: design
  href: https://artifacts.apis.io/superwall/errors/superwall-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/superwall-problem-types.yml
- group: design
  href: https://artifacts.apis.io/superwall/conformance/superwall-conformance.yml
  title: ''
  type: Conformance
  url: conformance/superwall-conformance.yml
- group: agent
  href: https://artifacts.apis.io/superwall/llms/superwall-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/superwall-llms.txt
- group: other
  href: https://artifacts.apis.io/superwall/hosts/superwall-hosts.yml
  title: ''
  type: Hosts
  url: hosts/superwall-hosts.yml
- group: other
  href: https://artifacts.apis.io/superwall/vendors/superwall-vendors.yml
  title: ''
  type: Vendors
  url: vendors/superwall-vendors.yml
- group: build
  href: https://artifacts.apis.io/superwall/packages/superwall-packages.yml
  title: ''
  type: SDKs
  url: packages/superwall-packages.yml
- group: build
  href: https://artifacts.apis.io/superwall/packages/superwall-packages.yml
  title: ''
  type: Packages
  url: packages/superwall-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://superwall.com/integrations/webhooks
- group: operate
  title: ''
  type: StatusPage
  url: https://status.superwall.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://superwall.com/case-studies/rizz-god
- group: auth
  href: https://artifacts.apis.io/superwall/security/superwall-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superwall-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://superwall.com/
- group: docs
  title: ''
  type: Documentation
  url: https://superwall.com/docs/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://superwall.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://superwall.com/docs/
- group: operate
  title: ''
  type: Support
  url: https://superwall.com/docs/support
- group: company
  title: ''
  type: Blog
  url: https://superwall.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://superwall.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://superwall.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://superwall.com/legal/privacy-policy
- group: operate
  title: ''
  type: Changelog
  url: https://superwall.com/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/superwall
- group: start
  title: ''
  type: SignUp
  url: https://superwall.com/signup
- group: start
  title: ''
  type: Login
  url: https://superwall.com/login
- group: commercial
  href: https://artifacts.apis.io/superwall/terms/superwall-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/superwall-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/superwall/privacy/superwall-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/superwall-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/superwall/eligibility/superwall-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/superwall-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/superwall/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/superwall/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/superwall/cli
created: '2026-10-28'
description: Superwall is a remote paywall platform for mobile apps, offering AI‑powered monetization tools that let developers build, A/B test, and optimize in‑app paywalls and subscription experiences without shipping an app update. It provides SDKs for iOS, Android, and Web, along with analytics, audience targeting, and flexible pricing plans to help apps grow revenue.
finops:
- has_sources: true
  method: derived
  name: Superwall Finops
  primary_unit: ''
  service_category: ''
  slug: superwall-finops
  template: true
image: https://superwall.com/assets/og/default.png
json_schemas:
- name: AuditLogEntryWithActor
  property_count: 32
  slug: superwall-audit-log-entry-with-actor
- name: AuditLogList
  property_count: 5
  slug: superwall-audit-log-list
- name: CustomStoreEvent
  property_count: 15
  slug: superwall-custom-store-event
- name: DoctorReport
  property_count: 6
  slug: superwall-doctor-report
- name: Rule Conditions
  property_count: 3
  slug: superwall-rule-conditions-1
- name: Rule Conditions
  property_count: 3
  slug: superwall-rule-conditions
- name: _superwall_api-schema_v2_JsonObject
  property_count: 0
  slug: superwall-superwall-api-schema-v2-json-object
- name: _superwall_api-schema_v2_JsonValue
  property_count: 0
  slug: superwall-superwall-api-schema-v2-json-value
jsonld:
- class_count: 12
  name: Superwall Context
  property_count: 79
  slug: superwall-context
layout: provider
modified: '2026-10-28'
name: Superwall
nav: Providers
network: true
overview: 'Superwall publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including App Store Connect Configurations V2 API, App User Erasures V2 API, Application Webapp Origins V2 API, and 39 more. Tagged areas include Company, Monetization, Mobile, SDK, and Payments.


  The Superwall catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Superwall''s developer surface includes CLI, changelog, authentication, getting-started guide, documentation, API reference, support, and 36 more developer resources.'
plans:
- name: Superwall Plans Pricing
  plan_count: 4
  slug: superwall-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Superwall Rate Limits
  slug: superwall-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Superwall API Rules
  rule_count: 14
  severity_counts:
    error: 8
    hint: 0
    info: 2
    warn: 4
  slug: superwall-rules
score:
  band: strong
  composite: 63.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 63.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.32
  coverage:
    artifact_dirs: 41
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 35.6
    contract_quality: 64.5
    developer_ergonomics: 78.4
    discoverability: 73.2
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 63.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 42
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/superwall/superwall-2026-11-03T144049.png
security:
- kind: authentication
  name: Superwall Authentication
  slug: superwall-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Superwall Domain Security
  slug: superwall-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: create-project
  slug: superwall-create-project
  url: https://artifacts.apis.io/superwall/skills/superwall-create-project.md
slug: superwall
tags:
- Company
- Monetization
- Mobile
- SDK
- Payments
- Analytics
website: https://superwall.com/
---
