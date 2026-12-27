---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 141
  human_in_the_loop: 4
  name: Dream Sports Agentic Access
  operation_count: 232
  slug: dream-sports-agentic-access
  summary_line: 232 operations · 141 acting · 4 human-in-the-loop
api_count: 8
apis:
- description: First-party Model Context Protocol server (stdio transport) published by Dream Horizon that exposes Odin — Dream Sports' internal developer platform — to agents. It adapts 45 documented tools onto the
  name: Odin MCP Server
  slug: odin-mcp-server
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: The Access Keys API from Dream Sports — 2 operation(s) for access keys.
  name: Dream Sports Access Keys API
  phrasing_intents:
  - id: getAccessKeys
    intent: List my API access keys
    question: Which API keys are set up for my account?
  - id: postAccessKeys
    intent: Create an API access key
    question: How do I get an API key to authenticate my own scripts?
  - id: getAccessKeysByAccessKeyName
    intent: Get an access key
    question: What scope and expiry does a particular access key have?
  - id: patchAccessKeysByAccessKeyName
    intent: Update an access key
    question: Can I rotate the scope of an existing access key?
  - id: deleteAccessKeysByAccessKeyName
    intent: Revoke an access key
    question: How do I revoke an access key I no longer use?
  phrasing_ops: 5
  slug: dream-sports-access-keys-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: The Account API from Dream Sports — 4 operation(s) for account.
  name: Dream Sports Account API
  phrasing_intents:
  - id: getAccount
    intent: Get my account details
    question: How do I see the account details for the user I'm signed in as?
  - id: postAccount
    intent: Create an account (internal)
    question: Can I create a new account through the API for internal use?
  - id: getAccountOwnerTermsStatus
    intent: Check terms acceptance status
    question: Has the owner of my account accepted the latest terms and conditions?
  - id: postAccountAcceptTerms
    intent: Accept the terms and conditions
    question: How do I record that I accepted the latest terms?
  - id: getAccountByaccessKeyName
    intent: Look up an account by access key name
    question: Can I find an account using only its access key name?
  phrasing_ops: 5
  slug: dream-sports-account-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: The Acquisition API from Dream Sports — 6 operation(s) for acquisition.
  name: Dream Sports Acquisition API
  phrasing_intents:
  - id: getUpdateCheck
    intent: Check for over-the-air updates
    question: How does the client SDK check whether a new OTA update is available?
  - id: getV01PublicCodepushUpdateCheck
    intent: Check for updates (legacy v0.1)
    question: Is there a legacy v0.1 endpoint that checks for updates?
  - id: postReportStatusDeploy
    intent: Report an OTA deployment install
    question: How does the client SDK report that an OTA update was installed?
  - id: postV01PublicCodepushReportStatusDeploy
    intent: Report a CodePush deployment status (v0.1)
    question: How do I report the CodePush deployment status for an OTA update?
  - id: postReportStatusDownload
    intent: Report an OTA package download
    question: How does the client SDK report that an OTA package was downloaded?
  - id: postV01PublicCodepushReportStatusDownload
    intent: Report a CodePush download (v0.1)
    question: How do I report a CodePush download from the v0.1 API?
  phrasing_ops: 6
  slug: dream-sports-acquisition-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: The Admin API from Dream Sports — 1 operation(s) for admin.
  name: Dream Sports Admin API
  phrasing_intents:
  - id: postV1AdminLogout
    intent: Log out an admin user
    question: How do I log out an administrator from the admin portal?
  phrasing_ops: 1
  slug: dream-sports-admin-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: Admin-only console user operations — user onboarding and updates that include project IDs (stored in Firebase custom claims). Requires appropriate admin authorization at the gateway.
  name: Dream Sports Admin - Console Users API
  phrasing_intents:
  - id: adminOnboardConsoleUser
    intent: Onboard a console user
    question: How do I add a new admin console user?
  - id: adminUpdateConsoleUserByUid
    intent: Update a console user by uid
    question: How do I change a console user's display name or photo?
  - id: adminUpdateConsoleUserByEmail
    intent: Update a console user looked up by email
    question: How do I edit a console user's profile when I only know their email address?
  phrasing_ops: 3
  slug: dream-sports-admin-console-users-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: The Apps API from Dream Sports — 10 operation(s) for apps.
  name: Dream Sports Apps API
  phrasing_intents:
  - id: getApps
    intent: List over-the-air apps
    question: Which React Native apps does my account have over-the-air updates set up for?
  - id: postApps
    intent: Create an over-the-air app
    question: How do I set up a new React Native app for OTA updates?
  - id: getAppsByAppName
    intent: Get an over-the-air app
    question: What are the details of one over-the-air app?
  - id: patchAppsByAppName
    intent: Update an over-the-air app
    question: Can I change an existing OTA app's properties?
  - id: deleteAppsByAppName
    intent: Delete an over-the-air app
    question: How do I remove an OTA app and all its deployments?
  - id: postAppsByAppNameTransferByEmail
    intent: Transfer over-the-air app ownership
    question: How do I hand an OTA app over to another developer?
  phrasing_ops: 6
  slug: dream-sports-apps-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: Authentication operations — Google login and token refresh
  name: Dream Sports Auth API
  phrasing_intents:
  - id: googleLogin
    intent: Log in with a Google ID token
    question: How do I sign a user in with their Google ID token?
  - id: refreshToken
    intent: Refresh an access token
    question: How do I get a new access token from a refresh token?
  phrasing_ops: 2
  slug: dream-sports-auth-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: The Authentication API from Dream Sports — 7 operation(s) for authentication.
  name: Dream Sports Authentication API
  phrasing_intents:
  - id: getAuthLogin
    intent: Show the login page
    question: How do I get a user to sign in to the OTA server?
  - id: getAuthRegister
    intent: Show the registration page
    question: How do I let a user sign up for the OTA server?
  - id: getAuthLink
    intent: Link an additional OAuth provider
    question: How can a user add another login provider to their account?
  - id: getAuthLoginByProvider
    intent: Start OAuth login with a provider
    question: How do I send a user to a specific OAuth provider to log in?
  - id: getAuthRegisterByProvider
    intent: Start OAuth registration with a provider
    question: How do I create a new account through a specific OAuth provider?
  - id: getAuthLinkByProvider
    intent: Link an OAuth provider to an account
    question: How do I attach an additional OAuth account to a user?
  - id: getAuthCallbackByProvider
    intent: Handle an OAuth provider callback
    question: What happens after a user finishes OAuth login?
  phrasing_ops: 7
  slug: dream-sports-authentication-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: APIs for managing Behaviour Tags. Behaviour Tags define user segments and their exposure rules for CTAs. They control which CTAs are shown or hidden to specific user groups based on session limits, ti
  name: Dream Sports Behaviour Tags API
  phrasing_intents:
  - id: listBehaviourTags
    intent: List Behaviour Tags
    question: What Behaviour Tags exist for my tenant?
  - id: createBehaviourTag
    intent: Create a Behaviour Tag
    question: How do I define a new user segment with its own CTA exposure rules?
  - id: updateBehaviourTag
    intent: Update a Behaviour Tag
    question: Can I change the frequency limit on an existing Behaviour Tag?
  - id: getBehaviourTag
    intent: Get a Behaviour Tag
    question: What exposure rules and CTAs does a Behaviour Tag have?
  phrasing_ops: 4
  slug: dream-sports-behaviour-tags-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: The Cache Management API from Dream Sports — 1 operation(s) for cache management.
  name: Dream Sports Cache Management API
  phrasing_intents:
  - id: postCacheClear
    intent: Clear all caches
    question: How do I wipe every cached entry in Guardian?
  phrasing_ops: 1
  slug: dream-sports-cache-management-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: Client SDK operations — endpoints consumed by the SDK for active journeys and state machine snapshots
  name: Dream Sports Client SDK API
  phrasing_intents:
  - id: getNudgePreviewSdk
    intent: Get a nudge preview template
    question: How does the client SDK fetch a nudge template by its ID?
  - id: getActiveJourneysSdk
    intent: List active journeys for a user
    question: Which journeys and behaviour tags are active for a logged-in user?
  - id: syncJourneyState
    intent: Save a user's journey state delta
    question: How do I send a user's journey state changes back to the server?
  - id: sdkUserIdentify
    intent: Identify a user from the SDK
    question: How does the SDK create or update a user profile?
  - id: sdkDeviceTokenRegister
    intent: Register a user's push token
    question: How does the SDK register a device push token?
  - id: sdkUserPreferencesUpsert
    intent: Save a user's notification preferences
    question: How do I save a user's notification preferences from the SDK?
  phrasing_ops: 6
  slug: dream-sports-client-sdk-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: The Collaborators API from Dream Sports — 2 operation(s) for collaborators.
  name: Dream Sports Collaborators API
  phrasing_intents:
  - id: getAppsByAppNameCollaborators
    intent: List an app's collaborators
    question: Who has access to my app?
  - id: postAppsByAppNameCollaboratorsByEmail
    intent: Add a collaborator to an app
    question: How do I invite a teammate to an app?
  - id: patchAppsByAppNameCollaboratorsByEmail
    intent: Change a collaborator's role
    question: How do I change a collaborator's role?
  - id: deleteAppsByAppNameCollaboratorsByEmail
    intent: Remove a collaborator from an app
    question: How do I remove someone from an app?
  phrasing_ops: 4
  slug: dream-sports-collaborators-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: The Communication API from Dream Sports — 2 operation(s) for communication.
  name: Dream Sports Communication API
  phrasing_intents:
  - id: postSendEmail
    intent: Send an email using a template
    question: How does Guardian send a one-time password to a user by email?
  - id: postSendSms
    intent: Send an SMS using a template
    question: How does Guardian send a one-time password to a user by text message?
  phrasing_ops: 2
  slug: dream-sports-communication-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: System configuration endpoints (labels, priorities, platforms, etc.)
  name: Dream Sports Configuration API
  phrasing_intents:
  - id: getApiV1Labels
    intent: List a project's labels
    question: What labels exist in my project?
  - id: postApiV1ProjectAddLabels
    intent: Create a label in a project
    question: How do I add a new label to a project?
  - id: getApiV1ProjectSquads
    intent: List a project's squads
    question: Which squads are in my project?
  - id: postApiV1ProjectAddSquads
    intent: Create a squad in a project
    question: How do I add a new squad to a project?
  - id: getApiV1ProjectSections
    intent: List a project's sections
    question: What sections are in my project?
  - id: postApiV1ProjectAddSection
    intent: Create a section in a project
    question: How do I add a new section to a project?
  - id: putApiV1ProjectEditSection
    intent: Rename a section
    question: How do I rename an existing section?
  - id: getApiV1Priority
    intent: List an organization's priorities
    question: What priorities are available in my organization?
  phrasing_ops: 12
  slug: dream-sports-configuration-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: Console user management via Firebase Admin SDK
  name: Dream Sports Console Users API
  phrasing_intents:
  - id: listConsoleUsers
    intent: List console users
    question: Which console users exist in my tenant?
  - id: createConsoleUser
    intent: Create a console user
    question: How do I add a new console user?
  - id: getConsoleUserByUid
    intent: Get a console user by UID
    question: What are the details of a console user?
  - id: updateConsoleUserByUid
    intent: Update a console user by UID
    question: How do I change a console user's display name?
  - id: deleteConsoleUserByUid
    intent: Delete a console user by UID
    question: How do I remove a console user?
  - id: getConsoleUserByEmail
    intent: Look up a console user by email
    question: Can I find the console user account behind a given email address?
  - id: updateConsoleUserByEmail
    intent: Update a console user by email
    question: How do I change a console user's photo URL?
  - id: deleteConsoleUserByEmail
    intent: Delete a console user by email
    question: How do I remove a console user from the console when I know their email?
  phrasing_ops: 8
  slug: dream-sports-console-users-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: 'APIs for managing CTA lifecycle status transitions. CTAs move through states: DRAFT → SCHEDULED → LIVE → PAUSED → CONCLUDED/TERMINATED.'
  name: Dream Sports CTA Status API
  phrasing_intents:
  - id: concludeCTA
    intent: Conclude a CTA
    question: How do I mark a CTA as concluded?
  - id: activateCTA
    intent: Activate a CTA
    question: How do I make a scheduled CTA live?
  - id: pauseCTA
    intent: Pause a CTA
    question: How do I pause a live CTA?
  - id: scheduleCTA
    intent: Schedule a CTA
    question: How do I schedule a CTA to go live automatically?
  - id: terminateCTA
    intent: Terminate a CTA
    question: How do I permanently stop a CTA?
  phrasing_ops: 5
  slug: dream-sports-cta-status-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: APIs for managing Call-to-Actions (CTAs). Includes CRUD operations for creating, updating, retrieving, and listing CTAs with filtering and pagination support.
  name: Dream Sports CT As API
  phrasing_intents:
  - id: listCTAs
    intent: List call-to-action buttons
    question: Which call-to-action buttons are set up in Thunder?
  - id: createCTA
    intent: Create a call-to-action button
    question: How do I create a new call-to-action button?
  - id: updateCTA
    intent: Update a call-to-action button
    question: Can I change the rule on an existing CTA?
  - id: getCTA
    intent: Get a call-to-action button
    question: What are the details of one call-to-action button?
  phrasing_ops: 4
  slug: dream-sports-ctas-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: The Deployments API from Dream Sports — 2 operation(s) for deployments.
  name: Dream Sports Deployments API
  phrasing_intents:
  - id: getAppsByAppNameDeployments
    intent: List an app's deployment environments
    question: Which deployment environments exist for my React Native app?
  - id: postAppsByAppNameDeployments
    intent: Create a deployment environment
    question: How do I set up a staging environment for my app?
  - id: getAppsByAppNameDeploymentsByDeploymentName
    intent: Get a deployment environment
    question: What are the details of one deployment environment?
  - id: patchAppsByAppNameDeploymentsByDeploymentName
    intent: Update a deployment environment
    question: Can I change the properties of an existing deployment?
  - id: deleteAppsByAppNameDeploymentsByDeploymentName
    intent: Delete a deployment environment
    question: How do I remove a deployment environment I no longer use?
  phrasing_ops: 5
  slug: dream-sports-deployments-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: The Device-Bound Authentication API from Dream Sports — 2 operation(s) for device-bound authentication.
  name: Dream Sports Device-Bound Authentication API
  phrasing_intents:
  - id: postV2BiometricChallenge
    intent: Request a biometric authentication challenge
    question: How do I start a biometric login challenge for a refresh token?
  - id: postV2BiometricComplete
    intent: Complete biometric authentication
    question: How do I finish biometric login with a signature?
  phrasing_ops: 2
  slug: dream-sports-device-bound-authentication-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: 'APIs for managing Events. Events define the structure and properties of user actions that can trigger CTAs. Events include event names and their associated properties with types, expected values, and '
  name: Dream Sports Events API
  phrasing_intents:
  - id: upsertEvents
    intent: Create or update user action events
    question: How do I define a new user action event?
  - id: getAllEvents
    intent: List all user action events
    question: What user action events have been defined for my tenant?
  - id: getAllEventNames
    intent: List user action event names
    question: Which event names are defined for my tenant?
  - id: patchEvent
    intent: Update an event's properties
    question: Can I change just some properties of an existing event?
  - id: getEvent
    intent: Get a user action event
    question: What properties does a specific event have?
  - id: deleteEvent
    intent: Delete a user action event
    question: How do I delete an event I no longer use?
  phrasing_ops: 6
  slug: dream-sports-events-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: Event schema management — create, update, and manage event definitions and their properties
  name: Dream Sports Events Catalog API
  phrasing_intents:
  - id: listEvents
    intent: List Thunder events
    question: What events are defined for my project?
  - id: upsertEvents
    intent: Create or update Thunder events
    question: How do I add new events to Thunder?
  - id: getAllEventNames
    intent: List all event names
    question: Which event names exist in the project?
  - id: getEvent
    intent: Get a Thunder event definition
    question: What properties does a specific Thunder event have?
  - id: patchEvent
    intent: Update an event's properties
    question: How do I change the properties of an existing event?
  - id: deleteEvent
    intent: Delete a Thunder event
    question: How do I remove an event from Thunder?
  phrasing_ops: 6
  slug: dream-sports-events-catalog-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: APIs for retrieving filter values used in the admin UI. Provides available options for tags, teams, statuses, behaviour tags, and creators.
  name: Dream Sports Filters API
  phrasing_intents:
  - id: getFilters
    intent: Get filter values for CTAs
    question: Which tags, teams and statuses can I filter CTAs by?
  phrasing_ops: 1
  slug: dream-sports-filters-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: The Guest Authentication API from Dream Sports — 1 operation(s) for guest authentication.
  name: Dream Sports Guest Authentication API
  phrasing_intents:
  - id: postV1GuestLogin
    intent: Log in a guest user with a shared secret
    question: How do I start a guest session using a shared secret key?
  phrasing_ops: 1
  slug: dream-sports-guest-authentication-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: The Health API from Dream Sports — 2 operation(s) for health.
  name: Dream Sports Health API
  phrasing_intents:
  - id: getRoot
    intent: Get the welcome message
    question: What does the Dream Sports API welcome message say?
  - id: getHealthcheck
    intent: Check storage and Redis health
    question: Are storage and Redis connections healthy?
  phrasing_ops: 2
  slug: dream-sports-health-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: Journey behaviour tag management — define and manage behaviour tags linked to journeys
  name: Dream Sports Journey Behaviour API
  phrasing_intents:
  - id: listBehaviourTags
    intent: List journey behaviour tags
    question: What journey behaviour tags are defined for my project?
  - id: createBehaviourTag
    intent: Create a journey behaviour tag
    question: How do I define a new tag that triggers journey behaviour?
  - id: getBehaviourTag
    intent: Get a journey behaviour tag
    question: What exposure rule and linked call-to-actions does a journey behaviour tag have?
  - id: updateBehaviourTag
    intent: Update a journey behaviour tag
    question: Can I change the exposure rule of an existing journey behaviour tag?
  - id: deleteBehaviourTag
    intent: Delete a journey behaviour tag
    question: How do I remove a journey behaviour tag I no longer use?
  phrasing_ops: 5
  slug: dream-sports-journey-behaviour-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: 'Journey lifecycle status transitions. Journeys move through states: DRAFT -> SCHEDULED -> LIVE -> PAUSED -> CONCLUDED/TERMINATED. Each status transition has its own dedicated endpoint.'
  name: Dream Sports Journey Lifecycle API
  phrasing_intents:
  - id: activateJourney
    intent: Activate a scheduled journey
    question: How do I turn a scheduled journey live?
  - id: pauseJourney
    intent: Pause a live journey
    question: How do I pause a journey that is already live?
  - id: scheduleJourney
    intent: Schedule a draft journey
    question: How do I schedule a journey to start at a future time?
  - id: concludeJourney
    intent: Conclude a live or paused journey
    question: How do I mark a journey as concluded?
  - id: terminateJourney
    intent: Terminate a journey early
    question: How do I end a journey before it concludes?
  phrasing_ops: 5
  slug: dream-sports-journey-lifecycle-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: Test journey operations — create and remove test journeys for validating behaviour before going live
  name: Dream Sports Journey Test API
  phrasing_intents:
  - id: createTestJourney
    intent: Create a test journey for users
    question: How do I create a test journey for specific users?
  - id: removeTestJourney
    intent: Delete a test journey
    question: How do I delete a test journey I created?
  phrasing_ops: 2
  slug: dream-sports-journey-test-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: Journey management operations — create, read, update, and delete journeys
  name: Dream Sports Journeys API
  phrasing_intents:
  - id: getFilters
    intent: List journey filter options
    question: What filter options are available for journeys?
  - id: listJourneys
    intent: List journeys
    question: Which journeys are running or paused?
  - id: createJourney
    intent: Create a journey
    question: How do I create a journey that starts and ends in the future?
  - id: getJourney
    intent: Get a journey
    question: How do I look up a journey by its ID?
  - id: updateJourney
    intent: Update a journey
    question: Can I change a journey's rule or end time?
  phrasing_ops: 5
  slug: dream-sports-journeys-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: The Key Management API from Dream Sports — 1 operation(s) for key management.
  name: Dream Sports Key Management API
  phrasing_intents:
  - id: postV1KeysGenerate
    intent: Generate a new RSA key pair for signing
    question: How do I rotate the RSA key used to sign tokens?
  phrasing_ops: 1
  slug: dream-sports-key-management-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: The Metrics API from Dream Sports — 1 operation(s) for metrics.
  name: Dream Sports Metrics API
  phrasing_intents:
  - id: getAppsByAppNameDeploymentsByDeploymentNameMetrics
    intent: Get installation and usage metrics for a deployment
    question: How many users installed a particular deployment?
  phrasing_ops: 1
  slug: dream-sports-metrics-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: Nudge preview management — create, update, and retrieve nudge preview templates with TTL configuration
  name: Dream Sports Nudge Preview API
  phrasing_intents:
  - id: createOrUpdateNudgePreview
    intent: Create or update a nudge preview
    question: How do I save a nudge UI template as a preview?
  - id: getNudgePreviewAdmin
    intent: Get a nudge preview
    question: How do I fetch a nudge preview by its ID?
  phrasing_ops: 2
  slug: dream-sports-nudge-preview-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: APIs for managing Nudge Previews. Nudge Previews are used to preview nudge templates before they are used in CTAs. The preview includes the nudge template and TTL (time-to-live) configuration.
  name: Dream Sports Nudge Previews API
  phrasing_intents:
  - id: getNudgePreview
    intent: Get a nudge preview
    question: How do I see the template and TTL of a nudge preview?
  - id: createOrUpdateNudgePreview
    intent: Create or update a nudge preview
    question: How do I preview a nudge template before using it in a CTA?
  phrasing_ops: 2
  slug: dream-sports-nudge-previews-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: The OIDC API from Dream Sports — 7 operation(s) for oidc.
  name: Dream Sports OIDC API
  phrasing_intents:
  - id: getAuthorize
    intent: Start the OAuth 2.0 authorization flow
    question: How does a user begin the OAuth 2.0 authorization code flow?
  - id: postLoginAccept
    intent: Accept a login challenge
    question: After a user logs in, how does the flow move to the consent page?
  - id: getUserConsent
    intent: Get consent information for a client
    question: What scopes has a user already consented to for a client?
  - id: postConsentAccept
    intent: Accept a consent challenge
    question: After a user accepts the scopes, how is the authorization flow completed?
  - id: postToken
    intent: Exchange a code or refresh token for tokens
    question: How do I exchange an authorization code for an access token?
  - id: getUserinfo
    intent: Get user claims via GET
    question: How do I read a user's name and email from a bearer token?
  - id: postUserinfo
    intent: Get user claims via POST
    question: How do I read user claims when the access token is too long for a GET request?
  - id: postTokenRevoke
    intent: Revoke a refresh token
    question: How do I invalidate a refresh token so it can't be used again?
  phrasing_ops: 8
  slug: dream-sports-oidc-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: The OIDC Client Management API from Dream Sports — 3 operation(s) for oidc client management.
  name: Dream Sports OIDC Client Management API
  phrasing_intents:
  - id: postV1AdminClient
    intent: Create an OAuth 2.0 client
    question: How do I register a new application with OAuth 2.0 and OpenID Connect flows?
  - id: getV1AdminClient
    intent: List OAuth 2.0 clients
    question: Which OAuth 2.0 clients are registered for my tenant?
  - id: getV1AdminClientByClientId
    intent: Get an OAuth 2.0 client's details
    question: What redirect URIs and grant types does a specific client have?
  - id: patchV1AdminClientByClientId
    intent: Update an OAuth 2.0 client
    question: Can I change a client's redirect URIs without resending everything?
  - id: deleteV1AdminClientByClientId
    intent: Delete an OAuth 2.0 client
    question: How do I remove an OIDC client and all its scopes?
  - id: postV1AdminClientByClientIdRegenerateSecret
    intent: Regenerate a client's secret
    question: How do I rotate a client's secret after a leak?
  phrasing_ops: 6
  slug: dream-sports-oidc-client-management-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: The OIDC Client Scope Management API from Dream Sports — 1 operation(s) for oidc client scope management.
  name: Dream Sports OIDC Client Scope Management API
  phrasing_intents:
  - id: postV1AdminClientByClientIdScope
    intent: Add scopes to an OAuth client
    question: How do I let an OAuth client request a new scope?
  - id: getV1AdminClientByClientIdScope
    intent: List scopes assigned to an OAuth client
    question: Which scopes are assigned to a particular OAuth client?
  - id: deleteV1AdminClientByClientIdScope
    intent: Remove a scope from an OAuth client
    question: How do I stop an OAuth client from requesting a scope?
  phrasing_ops: 3
  slug: dream-sports-oidc-client-scope-management-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: The OIDC Discovery API from Dream Sports — 1 operation(s) for oidc discovery.
  name: Dream Sports OIDC Discovery API
  phrasing_intents:
  - id: getWellKnownOpenidConfiguration
    intent: Get OpenID Connect discovery metadata
    question: Where are the OpenID Connect endpoints for my tenant?
  phrasing_ops: 1
  slug: dream-sports-oidc-discovery-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: The OIDC Scope Management API from Dream Sports — 2 operation(s) for oidc scope management.
  name: Dream Sports OIDC Scope Management API
  phrasing_intents:
  - id: getScopes
    intent: List OIDC scopes
    question: What OIDC scopes are defined for my tenant?
  - id: postScopes
    intent: Create an OIDC scope
    question: How do I define a new permission scope for my tenant?
  - id: putScopesByName
    intent: Update an OIDC scope
    question: Can I change the claims on an existing scope?
  - id: deleteScopesByName
    intent: Delete an OIDC scope
    question: What happens to apps and users when I delete a scope?
  phrasing_ops: 4
  slug: dream-sports-oidc-scope-management-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: The Openapi.{type} API from Dream Sports — 1 operation(s) for openapi.{type}.
  name: Dream Sports Openapi.{type} API
  phrasing_intents:
  - id: getOpenapi{type}
    intent: Get an OpenAPI document
    question: Can I fetch the OpenAPI document for a given type?
  phrasing_ops: 1
  slug: dream-sports-openapi-type-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: Organization management endpoints
  name: Dream Sports Organizations API
  phrasing_intents:
  - id: getApiV1Orgs
    intent: List organizations
    question: Which organizations exist in Checkmate?
  - id: getApiV1OrgDetail
    intent: Get an organization's details
    question: What are the details of a specific organization?
  phrasing_ops: 2
  slug: dream-sports-organizations-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: The Password API from Dream Sports — 3 operation(s) for password.
  name: Dream Sports Password API
  phrasing_intents:
  - id: postV2Signin
    intent: Sign in with username, email or phone
    question: How do I sign a user in with their email and password?
  - id: postV1Signup
    intent: Sign up a new user
    question: How do I create a new user account with a username and password?
  - id: postV1Signin
    intent: Sign in an existing user
    question: How do I authenticate a returning user with their username and password?
  phrasing_ops: 3
  slug: dream-sports-password-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: The Passwordless API from Dream Sports — 6 operation(s) for passwordless.
  name: Dream Sports Passwordless API
  phrasing_intents:
  - id: postV1PasswordlessInit
    intent: Start a passwordless sign-in or sign-up
    question: How do I send an OTP to a user's email for passwordless sign-in?
  - id: postV1PasswordlessComplete
    intent: Complete a passwordless sign-in or sign-up
    question: How do I finish passwordless sign-in with the OTP a user received?
  - id: postV2PasswordlessInit
    intent: Start a v2 passwordless sign-in or sign-up
    question: How do I start a passwordless flow with the v2 endpoint?
  - id: postV2PasswordlessComplete
    intent: Complete a v2 passwordless sign-in or sign-up
    question: How do I finish a v2 passwordless flow with the user's OTP?
  - id: postV1OtpSend
    intent: Send an OTP for contact verification
    question: How do I send an SMS or email OTP to verify a user's contact?
  - id: postV1OtpVerify
    intent: Verify an OTP for contact verification
    question: How do I verify the OTP a user received for contact verification?
  phrasing_ops: 6
  slug: dream-sports-passwordless-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: Project management endpoints
  name: Dream Sports Projects API
  phrasing_intents:
  - id: getApiV1Projects
    intent: List projects in an organization
    question: Which test projects exist in my organization?
  - id: postApiV1ProjectCreate
    intent: Create a test project
    question: How do I create a new test project?
  - id: putApiV1ProjectEdit
    intent: Rename or edit a project
    question: Can I change a project's name or description?
  - id: putApiV1ProjectUpdateStatus
    intent: Archive or activate a project
    question: How do I archive a test project?
  - id: getApiV1ProjectDetail
    intent: Get a project's details
    question: What are the details of one specific project?
  phrasing_ops: 5
  slug: dream-sports-projects-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: The Provider API from Dream Sports — 1 operation(s) for provider.
  name: Dream Sports Provider API
  phrasing_intents:
  - id: postProvider
    intent: Update a user's identity provider details
    question: How do I set the identity provider a user logs in with?
  phrasing_ops: 1
  slug: dream-sports-provider-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: The Public Keys API from Dream Sports — 1 operation(s) for public keys.
  name: Dream Sports Public Keys API
  phrasing_intents:
  - id: getV1Certs
    intent: Get the tenant's JWKS public keys
    question: Where do I get the public keys to verify Guardian tokens?
  phrasing_ops: 1
  slug: dream-sports-public-keys-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: The Releases API from Dream Sports — 4 operation(s) for releases.
  name: Dream Sports Releases API
  phrasing_intents:
  - id: postAppsByAppNameDeploymentsByDeploymentNameRelease
    intent: Upload and release an update package
    question: How do I upload a new React Native package to a deployment?
  - id: patchAppsByAppNameDeploymentsByDeploymentNameRelease
    intent: Update an existing release's metadata
    question: Can I change the label on a release I already uploaded?
  - id: postAppsByAppNameDeploymentsByDeploymentNamePromoteByDestDeploymentName
    intent: Promote a release to another deployment
    question: How do I promote a staging release to production?
  - id: postAppsByAppNameDeploymentsByDeploymentNameRollback
    intent: Roll back a deployment
    question: How do I roll back a deployment to its previous release?
  - id: getAppsByAppNameDeploymentsByDeploymentNameHistory
    intent: List a deployment's release history
    question: What releases have been deployed to this environment?
  - id: deleteAppsByAppNameDeploymentsByDeploymentNameHistory
    intent: Clear a deployment's release history
    question: Can I clear the release history of a deployment?
  phrasing_ops: 6
  slug: dream-sports-releases-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: Reporting and download endpoints
  name: Dream Sports Reports API
  phrasing_intents:
  - id: getApiV1RunReportDownload
    intent: Download a test run's results as CSV
    question: How do I export the results of a completed test run as a CSV file?
  - id: getApiV1TestsDownload
    intent: Download all tests in a project as CSV
    question: How do I export every test in a project to a CSV file?
  phrasing_ops: 2
  slug: dream-sports-reports-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: Test run management endpoints
  name: Dream Sports Runs API
  phrasing_intents:
  - id: getApiV1Runs
    intent: List test runs in a project
    question: Which test runs have been run in a project?
  - id: postApiV1RunCreate
    intent: Create a test run
    question: How do I create a new test run with selected tests?
  - id: putApiV1RunEdit
    intent: Rename a test run or add tests
    question: Can I rename a test run after creating it?
  - id: deleteApiV1RunDelete
    intent: Delete a test run
    question: How do I delete a test run I no longer need?
  - id: getApiV1RunDetail
    intent: Get a test run's details
    question: What are the details of a specific test run?
  - id: getApiV1RunTests
    intent: List tests in a run with their status
    question: Which tests are in a particular run and what are their statuses?
  - id: getApiV1RunStateDetail
    intent: Get aggregated test status counts for a run
    question: How many tests passed, failed or are still pending in a run?
  - id: putApiV1RunUpdateTestStatus
    intent: Update test statuses in a run
    question: How do I mark several tests in a run as passed or failed?
  phrasing_ops: 13
  slug: dream-sports-runs-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: APIs for SDK clients to interact with Thunder. These endpoints handle app launch, state machine synchronization, and nudge preview retrieval for mobile and web clients.
  name: Dream Sports SDK API
  phrasing_intents:
  - id: appLaunch
    intent: Synchronize CTA state on app launch
    question: How do I send my CTA state snapshot to the server when the app launches?
  - id: getNudgePreview
    intent: Get a nudge preview template
    question: What UI template and configuration does a nudge preview contain?
  - id: mergeSnapshotDelta
    intent: Merge an incremental CTA state delta
    question: How do I send incremental CTA state changes from the client to the server?
  phrasing_ops: 3
  slug: dream-sports-sdk-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: The Session Management API from Dream Sports — 5 operation(s) for session management.
  name: Dream Sports Session Management API
  phrasing_intents:
  - id: postV1RefreshToken
    intent: Get a new access token from a refresh token (v1)
    question: How do I exchange a refresh token for a new access token with the v1 endpoint?
  - id: postV1Logout
    intent: Log out a user (v1)
    question: How do I log out a user and invalidate their refresh token with the v1 endpoint?
  - id: postV2RefreshToken
    intent: Get a new access token from a refresh token (v2)
    question: How do I get a new access token from a refresh token using the v2 endpoint?
  - id: postV2Logout
    intent: Log out a user (v2)
    question: How do I log out a user and invalidate their refresh token with the v2 endpoint?
  - id: getV2UserRefreshTokens
    intent: List a user's active refresh tokens (v2)
    question: Which refresh tokens are still active for the user on the v2 endpoint?
  phrasing_ops: 5
  slug: dream-sports-session-management-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: The Sessions API from Dream Sports — 1 operation(s) for sessions.
  name: Dream Sports Sessions API
  phrasing_intents:
  - id: deleteSessionsByCreatedBy
    intent: Delete sessions created by a machine
    question: How do I wipe all sessions a machine created?
  phrasing_ops: 1
  slug: dream-sports-sessions-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: The Social API from Dream Sports — 6 operation(s) for social.
  name: Dream Sports Social API
  phrasing_intents:
  - id: postV1AuthFb
    intent: Sign in or sign up with Facebook
    question: How do I let a user sign in with their Facebook account?
  - id: postV1AuthGoogle
    intent: Sign in or sign up with Google
    question: How do I let a user sign in with their Google account?
  - id: postV1IdpConnect
    intent: Connect to an external identity provider
    question: How do I connect an external identity provider for user authentication?
  - id: postV2AuthFb
    intent: Sign in or sign up with Facebook (v2)
    question: How do I sign in a user with Facebook using the v2 endpoint?
  - id: postV2AuthGoogle
    intent: Sign in or sign up with Google (v2)
    question: How do I sign in a user with Google using the v2 endpoint?
  - id: postV2IdpConnect
    intent: Connect to an external identity provider (v2)
    question: How do I connect an external identity provider with the v2 endpoint?
  phrasing_ops: 6
  slug: dream-sports-social-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: The Tenants API from Dream Sports — 2 operation(s) for tenants.
  name: Dream Sports Tenants API
  phrasing_intents:
  - id: getTenants
    intent: List organizations
    question: Which organizations are set up on my account?
  - id: deleteTenantsByTenantId
    intent: Remove an organization
    question: How do I delete an organization from my account?
  phrasing_ops: 2
  slug: dream-sports-tenants-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: Test case management endpoints
  name: Dream Sports Tests API
  phrasing_intents:
  - id: getApiV1ProjectTests
    intent: List a project's tests
    question: Which tests are in my project?
  - id: postApiV1TestCreate
    intent: Create a test case
    question: How do I add a new test case to a project?
  - id: putApiV1TestUpdate
    intent: Update a test case
    question: How do I edit an existing test case?
  - id: deleteApiV1TestDelete
    intent: Delete a test case
    question: How do I delete a single test case?
  - id: postApiV1TestBulkAdd
    intent: Create many tests at once
    question: Can I add several test cases in one request?
  - id: deleteApiV1TestBulkDelete
    intent: Delete many tests at once
    question: Can I delete several test cases in one request?
  - id: putApiV1TestBulkUpdate
    intent: Update many tests at once
    question: Can I change the priority or automation status of several tests at once?
  - id: getApiV1TestDetails
    intent: Get a test's details
    question: What are the steps and expected result of a specific test?
  phrasing_ops: 10
  slug: dream-sports-tests-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: The Token Exchange API from Dream Sports — 1 operation(s) for token exchange.
  name: Dream Sports Token Exchange API
  phrasing_intents:
  - id: postV1CodeTokenExchange
    intent: Exchange an authorization code for tokens
    question: How do I turn an authorization code into access and refresh tokens?
  phrasing_ops: 1
  slug: dream-sports-token-exchange-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: The Token Management API from Dream Sports — 1 operation(s) for token management.
  name: Dream Sports Token Management API
  phrasing_intents:
  - id: getV1Revocations
    intent: List revoked tokens
    question: Which of my tenant's tokens were revoked in the last week?
  phrasing_ops: 1
  slug: dream-sports-token-management-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: The User API from Dream Sports — 2 operation(s) for user.
  name: Dream Sports User API
  phrasing_intents:
  - id: getUser
    intent: Look up a user by email, phone or ID
    question: How do I find a user's details from their email address?
  - id: postUser
    intent: Create a new user account
    question: How do I create a new user with a phone number and password?
  - id: authenticateUser
    intent: Authenticate a user with username and password
    question: How do I check a username and password against the user database?
  phrasing_ops: 3
  slug: dream-sports-user-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: The User Flow Block API from Dream Sports — 3 operation(s) for user flow block.
  name: Dream Sports User Flow Block API
  phrasing_intents:
  - id: postV1UserFlowBlock
    intent: Block a user's authentication flows
    question: How do I stop a user from signing in with passwordless or social login?
  - id: postV1UserFlowUnblock
    intent: Unblock a user's authentication flows
    question: How do I let a user sign in again after their password was blocked?
  - id: getV1UserFlowBlocked
    intent: List a user's blocked flows
    question: Which authentication flows are currently blocked for a user?
  phrasing_ops: 3
  slug: dream-sports-user-flow-block-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: User management endpoints
  name: Dream Sports Users API
  phrasing_intents:
  - id: getApiV1UserDetails
    intent: Get my own user details
    question: What are my own user details in Checkmate?
  - id: getApiV1AllUsers
    intent: List all users (admin)
    question: Who are all the users in the system?
  - id: putApiV1UserUpdateRole
    intent: Change a user's role
    question: How do I make a user an admin?
  - id: postApiV1TokenGenerate
    intent: Generate an API token
    question: How do I get a new API token for my account?
  - id: deleteApiV1TokenDelete
    intent: Revoke an API token
    question: How do I revoke an API token?
  phrasing_ops: 5
  slug: dream-sports-users-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: The Health Check API from Dream Sports — 2 operation(s) for health check.
  name: Dream Sports Health Check API
  phrasing_intents:
  - id: getHealthcheck
    intent: Check the service health
    question: Is the service up and responding?
  - id: getHealthcheckPing
    intent: Ping the service health endpoint
    question: Can I ping the health check ping endpoint?
  phrasing_ops: 2
  slug: dream-sports-health-check-api
- baseURL: https://auth.dream11.com/
  baseurl_source: declared
  description: The Open API API from Dream Sports — 1 operation(s) for open api.
  name: Dream Sports Open API
  phrasing_intents:
  - id: getOpenapi
    intent: Get the OpenAPI document
    question: Where can I download the OpenAPI document for the API?
  phrasing_ops: 1
  slug: dream-sports-open-api-api
artifact_total: 193
asyncapis:
- description: ''
  name: Dream Sports Webhooks
  slug: dream-sports-webhooks
collections:
- collection_type: open
  name: Delivr OTA Server Access Keys API
  slug: open-dream-sports-access-keys-api
- collection_type: open
  name: DOTA Access Keys API
  slug: open-dream-sports-accesskeys-api
- collection_type: open
  name: Dream Sports Account API
  slug: open-dream-sports-account-api
- collection_type: open
  name: Delivr OTA Server Acquisition API
  slug: open-dream-sports-acquisition-api
- collection_type: open
  name: Guardian Admin API
  slug: open-dream-sports-admin-api
- collection_type: open
  name: Raven Journey Admin - Console Users API
  slug: open-dream-sports-admin-console-users-api
- collection_type: open
  name: Dream Sports Apps API
  slug: open-dream-sports-apps-api
- collection_type: open
  name: Raven Journey Auth API
  slug: open-dream-sports-auth-api
- collection_type: open
  name: Delivr OTA Server Authentication API
  slug: open-dream-sports-authentication-api
- collection_type: open
  name: Thunder Admin Behaviour Tags API
  slug: open-dream-sports-behaviour-tags-api
- collection_type: open
  name: Guardian Cache Management API
  slug: open-dream-sports-cache-management-api
- collection_type: open
  name: Raven Journey Client SDK API
  slug: open-dream-sports-client-sdk-api
- collection_type: open
  name: Delivr OTA Server Collaborators API
  slug: open-dream-sports-collaborators-api
- collection_type: open
  name: Guardian integration endpoints Communication API
  slug: open-dream-sports-communication-api
- collection_type: open
  name: Checkmate Test Management Configuration API
  slug: open-dream-sports-configuration-api
- collection_type: open
  name: Raven Journey Console Users API
  slug: open-dream-sports-console-users-api
- collection_type: open
  name: Thunder Admin CTA Status API
  slug: open-dream-sports-cta-status-api
- collection_type: open
  name: Thunder Admin CT As API
  slug: open-dream-sports-ctas-api
- collection_type: open
  name: Delivr OTA Server Deployments API
  slug: open-dream-sports-deployments-api
- collection_type: open
  name: Guardian Device-Bound Authentication API
  slug: open-dream-sports-device-bound-authentication-api
- collection_type: open
  name: Thunder Admin Events API
  slug: open-dream-sports-events-api
- collection_type: open
  name: Raven Journey Events Catalog API
  slug: open-dream-sports-events-catalog-api
- collection_type: open
  name: Thunder Admin Filters API
  slug: open-dream-sports-filters-api
- collection_type: open
  name: Guardian Guest Authentication API
  slug: open-dream-sports-guest-authentication-api
- collection_type: open
  name: Dream Sports Health API
  slug: open-dream-sports-health-api
- collection_type: open
  name: Dream Sports Healthcheck API
  slug: open-dream-sports-healthcheck-api
- collection_type: open
  name: Raven Journey Journey Behaviour API
  slug: open-dream-sports-journey-behaviour-api
- collection_type: open
  name: Raven Journey Journey Lifecycle API
  slug: open-dream-sports-journey-lifecycle-api
- collection_type: open
  name: Raven Journey Journey Test API
  slug: open-dream-sports-journey-test-api
- collection_type: open
  name: Raven Journey Journeys API
  slug: open-dream-sports-journeys-api
- collection_type: open
  name: Guardian Key Management API
  slug: open-dream-sports-key-management-api
- collection_type: open
  name: Delivr OTA Server Metrics API
  slug: open-dream-sports-metrics-api
- collection_type: open
  name: Guardian OIDC API
  slug: open-dream-sports-oidc-api
- collection_type: open
  name: Guardian OIDC Client Management API
  slug: open-dream-sports-oidc-client-management-api
- collection_type: open
  name: Guardian OIDC Client Scope Management API
  slug: open-dream-sports-oidc-client-scope-management-api
- collection_type: open
  name: Guardian OIDC Discovery API
  slug: open-dream-sports-oidc-discovery-api
- collection_type: open
  name: Guardian OIDC Scope Management API
  slug: open-dream-sports-oidc-scope-management-api
- collection_type: open
  name: Dream Sports Openapi API
  slug: open-dream-sports-openapi-api
- collection_type: open
  name: Dream Sports Openapi.{type} Openapi.{type} API
  slug: open-dream-sports-openapi-type-api
- collection_type: open
  name: Checkmate Test Management Organizations API
  slug: open-dream-sports-organizations-api
- collection_type: open
  name: Guardian Password API
  slug: open-dream-sports-password-api
- collection_type: open
  name: Guardian Passwordless API
  slug: open-dream-sports-passwordless-api
- collection_type: open
  name: Checkmate Test Management Projects API
  slug: open-dream-sports-projects-api
- collection_type: open
  name: Guardian integration endpoints Provider API
  slug: open-dream-sports-provider-api
- collection_type: open
  name: Guardian Public Keys API
  slug: open-dream-sports-public-keys-api
- collection_type: open
  name: Delivr OTA Server Releases API
  slug: open-dream-sports-releases-api
- collection_type: open
  name: Checkmate Test Management Reports API
  slug: open-dream-sports-reports-api
- collection_type: open
  name: Checkmate Test Management Runs API
  slug: open-dream-sports-runs-api
- collection_type: open
  name: Thunder SDK API
  slug: open-dream-sports-sdk-api
- collection_type: open
  name: Guardian Session Management API
  slug: open-dream-sports-session-management-api
- collection_type: open
  name: Delivr OTA Server Sessions API
  slug: open-dream-sports-sessions-api
- collection_type: open
  name: Guardian Social API
  slug: open-dream-sports-social-api
- collection_type: open
  name: Dream Sports Tenants API
  slug: open-dream-sports-tenants-api
- collection_type: open
  name: Checkmate Test Management Tests API
  slug: open-dream-sports-tests-api
- collection_type: open
  name: Guardian Token Exchange API
  slug: open-dream-sports-token-exchange-api
- collection_type: open
  name: Guardian Token Management API
  slug: open-dream-sports-token-management-api
- collection_type: open
  name: Guardian integration endpoints User API
  slug: open-dream-sports-user-api
- collection_type: open
  name: Guardian User Flow Block API
  slug: open-dream-sports-user-flow-block-api
- collection_type: open
  name: Checkmate Test Management Users API
  slug: open-dream-sports-users-api
common:
- group: design
  href: https://artifacts.apis.io/dream-sports/rules/dream-sports-rules.yml
  title: ''
  type: Spectral
  url: rules/dream-sports-rules.yml
- group: design
  href: https://artifacts.apis.io/dream-sports/json-ld/dream-sports-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dream-sports-context.jsonld
- group: design
  href: https://artifacts.apis.io/dream-sports/vocabulary/dream-sports-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dream-sports-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dream-sports/conventions/dream-sports-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/dream-sports-conventions.yml
- group: other
  href: https://artifacts.apis.io/dream-sports/grpc/dream-sports-odin-od-tier.proto
  title: ''
  type: Protobuf
  url: grpc/dream-sports-odin-od-tier.proto
- group: other
  href: https://artifacts.apis.io/dream-sports/grpc/dream-sports-odin-od-schema.proto
  title: ''
  type: Protobuf
  url: grpc/dream-sports-odin-od-schema.proto
- group: other
  href: https://artifacts.apis.io/dream-sports/grpc/dream-sports-odin-od-logs.proto
  title: ''
  type: Protobuf
  url: grpc/dream-sports-odin-od-logs.proto
- group: other
  href: https://artifacts.apis.io/dream-sports/grpc/dream-sports-odin-od-insights.proto
  title: ''
  type: Protobuf
  url: grpc/dream-sports-odin-od-insights.proto
- group: other
  href: https://artifacts.apis.io/dream-sports/grpc/dream-sports-odin-od-catalogue.proto
  title: ''
  type: Protobuf
  url: grpc/dream-sports-odin-od-catalogue.proto
- group: other
  href: https://artifacts.apis.io/dream-sports/grpc/dream-sports-odin-od-auth.proto
  title: ''
  type: Protobuf
  url: grpc/dream-sports-odin-od-auth.proto
- group: other
  href: https://artifacts.apis.io/dream-sports/grpc/dream-sports-odin-oam-provideraccount.proto
  title: ''
  type: Protobuf
  url: grpc/dream-sports-odin-oam-provideraccount.proto
- group: other
  href: https://artifacts.apis.io/dream-sports/hosts/dream-sports-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dream-sports-hosts.yml
- group: other
  href: https://artifacts.apis.io/dream-sports/vendors/dream-sports-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dream-sports-vendors.yml
- group: other
  href: https://artifacts.apis.io/dream-sports/capabilities/dream-sports-capability-edges.yml
  title: Dream Sports Business Capability Map
  type: CapabilityMap
  url: capabilities/dream-sports-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/dream-sports/overlays/dream-sports-checkmate-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dream-sports-checkmate-overlay.yaml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/dream-horizon-org/odin-mcp/issues
- group: agent
  href: https://artifacts.apis.io/dream-sports/agentic-access/dream-sports-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dream-sports-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dream-sports/security/dream-sports-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dream-sports-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dreamsports.group/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dreamhorizon.org/
- group: docs
  title: ''
  type: Documentation
  url: https://dreamhorizon.org/projects
- group: docs
  title: ''
  type: APIReference
  url: https://guardianhq.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://guardianhq.io/docs/
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/HrJZCrkeAs
- group: company
  title: ''
  type: Blog
  url: https://blog.dream11engineering.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dream-horizon-org
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dreamsports.group/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dreamsports.group/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://github.com/dream-horizon-org/logwise/blob/master/SECURITY.md
- group: agent
  href: https://artifacts.apis.io/dream-sports/mcp/dream-sports-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dream-sports-mcp.yml
- group: build
  href: https://artifacts.apis.io/dream-sports/mcp/dream-sports-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/dream-sports-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dream-sports/well-known/dream-sports-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dream-sports-well-known.yml
- group: build
  href: https://artifacts.apis.io/dream-sports/packages/dream-sports-packages.yml
  title: ''
  type: Packages
  url: packages/dream-sports-packages.yml
- group: build
  href: https://artifacts.apis.io/dream-sports/packages/dream-sports-packages.yml
  title: ''
  type: SDKs
  url: packages/dream-sports-packages.yml
- group: build
  href: https://artifacts.apis.io/dream-sports/cli/dream-sports-cli.yml
  title: ''
  type: CLI
  url: cli/dream-sports-cli.yml
- group: auth
  href: https://artifacts.apis.io/dream-sports/authentication/dream-sports-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dream-sports-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dream-sports/scopes/dream-sports-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dream-sports-scopes.yml
- group: design
  href: https://artifacts.apis.io/dream-sports/conventions/dream-sports-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dream-sports-conventions.yml
- group: design
  href: https://artifacts.apis.io/dream-sports/errors/dream-sports-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dream-sports-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dream-sports/lifecycle/dream-sports-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dream-sports-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/dream-sports/changelog/dream-sports-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dream-sports-changelog.yml
- group: design
  href: https://artifacts.apis.io/dream-sports/conformance/dream-sports-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dream-sports-conformance.yml
- group: design
  href: https://artifacts.apis.io/dream-sports/data-model/dream-sports-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dream-sports-data-model.yml
- group: auth
  href: https://artifacts.apis.io/dream-sports/security/dream-sports-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dream-sports-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/dream-sports/asyncapi/dream-sports-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/dream-sports-webhooks.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://dream-horizon-org.github.io/odin/docs/roadmap/
- group: agent
  href: https://artifacts.apis.io/dream-sports/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/dream-sports/terms/dream-sports-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dream-sports-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dream-sports/privacy/dream-sports-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dream-sports-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dream-sports/eligibility/dream-sports-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dream-sports-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dream-sports/ai-preferences/dream-sports-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dream-sports-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dream-sports/data-license/dream-sports-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dream-sports-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dream-horizon-org/pulse-for-ai
created: '2026-08-04'
description: 'Dream Sports is India''s largest sports technology company, founded by Harsh Jain and Bhavit Sheth, whose consumer brands include Dream11 (fantasy sports), FanCode (sports content, streaming and commerce), DreamSetGo (sports travel and experiences), Dream Cricket, Dream Money and DreamStreet, alongside the Dream Sports Foundation. Its public machine-readable API surface is not a consumer product API but two engineering surfaces: the "Login with Dream11" OpenID Connect identity service at auth.dream11.com, which publishes an OIDC discovery document, and Dream Horizon (also branded HorizonOS) — the company''s open-source initiative that releases the platform engineering stack built to run Dream11 at 250M+ users. Dream Horizon publishes real OpenAPI 3.x specifications for Guardian (authentication and authorization), Checkmate (test management), Raven and Raven Thunder (in-app messaging and journeys), Delivr and DOTA (over-the-air mobile updates), protobuf service definitions for
  Odin (its internal developer platform), a first-party stdio MCP server for Odin, an llms.txt, and client SDKs published to npm under the @d11 scope and to LuaRocks under the dream11 namespace.'
image: https://www.dreamsports.group/images/logo.svg
json_schemas:
- name: AccessKeyRequest
  property_count: 4
  slug: dream-sports-access-key-request
- name: AccessKey
  property_count: 8
  slug: dream-sports-access-key
- name: AccountCreate
  property_count: 5
  slug: dream-sports-account-create
- name: Account
  property_count: 3
  slug: dream-sports-account
- name: AccountStorage
  property_count: 7
  slug: dream-sports-account-storage
- name: AdminConsoleUserUpdateRequest
  property_count: 5
  slug: dream-sports-admin-console-user-update-request
- name: ApiResponse
  property_count: 3
  slug: dream-sports-api-response
- name: AppCreationRequest
  property_count: 5
  slug: dream-sports-app-creation-request
- name: App
  property_count: 4
  slug: dream-sports-app
- name: AuthLoginRequest
  property_count: 1
  slug: dream-sports-auth-login-request
- name: AuthRefreshRequest
  property_count: 1
  slug: dream-sports-auth-refresh-request
- name: AuthTokenApiResponse
  property_count: 2
  slug: dream-sports-auth-token-api-response
- name: AutomationStatus
  property_count: 2
  slug: dream-sports-automation-status
- name: BehaviourTagCreateRequest
  property_count: 5
  slug: dream-sports-behaviour-tag-create-request
- name: BehaviourTagPutRequest
  property_count: 4
  slug: dream-sports-behaviour-tag-put-request
- name: BehaviourTagRequest
  property_count: 4
  slug: dream-sports-behaviour-tag-request
- name: BehaviourTag
  property_count: 10
  slug: dream-sports-behaviour-tag
- name: BehaviourTagUpdateRequest
  property_count: 3
  slug: dream-sports-behaviour-tag-update-request
- name: BehaviourTagsResponse
  property_count: 1
  slug: dream-sports-behaviour-tags-response
- name: BiometricChallengeRequest
  property_count: 3
  slug: dream-sports-biometric-challenge-request
- name: BiometricChallengeResponse
  property_count: 3
  slug: dream-sports-biometric-challenge-response
- name: BiometricCompleteRequest
  property_count: 6
  slug: dream-sports-biometric-complete-request
- name: CollaboratorMap
  property_count: 0
  slug: dream-sports-collaborator-map
- name: ConsoleUserCreateRequest
  property_count: 5
  slug: dream-sports-console-user-create-request
- name: ConsoleUserIdApiResponse
  property_count: 2
  slug: dream-sports-console-user-id-api-response
- name: ConsoleUserListApiResponse
  property_count: 2
  slug: dream-sports-console-user-list-api-response
- name: ConsoleUserOnboardRequest
  property_count: 2
  slug: dream-sports-console-user-onboard-request
- name: ConsoleUserRecordApiResponse
  property_count: 2
  slug: dream-sports-console-user-record-api-response
- name: ConsoleUserUpdateRequest
  property_count: 4
  slug: dream-sports-console-user-update-request
- name: CTA
  property_count: 15
  slug: dream-sports-cta
- name: CTAListResponse
  property_count: 6
  slug: dream-sports-ctalist-response
- name: CTARequest
  property_count: 7
  slug: dream-sports-ctarequest
- name: CTAUpdateRequest
  property_count: 6
  slug: dream-sports-ctaupdate-request
- name: Deployment
  property_count: 3
  slug: dream-sports-deployment
- name: DeploymentStatusReport
  property_count: 7
  slug: dream-sports-deployment-status-report
- name: DownloadReport
  property_count: 3
  slug: dream-sports-download-report
- name: EventInput
  property_count: 2
  slug: dream-sports-event-input
- name: EventPatchRequest
  property_count: 1
  slug: dream-sports-event-patch-request
- name: EventsUpsertRequest
  property_count: 1
  slug: dream-sports-events-upsert-request
- name: FilterResponse
  property_count: 4
  slug: dream-sports-filter-response
- name: GuestLoginResponse
  property_count: 3
  slug: dream-sports-guest-login-response
- name: JourneyRequest
  property_count: 7
  slug: dream-sports-journey-request
- name: JourneySnapshotRequest
  property_count: 2
  slug: dream-sports-journey-snapshot-request
- name: Label
  property_count: 3
  slug: dream-sports-label
- name: Priority
  property_count: 2
  slug: dream-sports-priority
- name: SdkTokenRegisterRequest
  property_count: 8
  slug: dream-sports-sdk-token-register-request
- name: SdkUpsertPreferencesApiResponse
  property_count: 2
  slug: dream-sports-sdk-upsert-preferences-api-response
- name: SdkUpsertPreferencesRequest
  property_count: 2
  slug: dream-sports-sdk-upsert-preferences-request
- name: SdkUserProfileLoginRequest
  property_count: 14
  slug: dream-sports-sdk-user-profile-login-request
- name: Section
  property_count: 4
  slug: dream-sports-section
- name: SendMessageRequest
  property_count: 4
  slug: dream-sports-send-message-request
- name: Squad
  property_count: 3
  slug: dream-sports-squad
- name: TermsAcceptance
  property_count: 5
  slug: dream-sports-terms-acceptance
- name: TermsStatus
  property_count: 8
  slug: dream-sports-terms-status
- name: TestCoveredBy
  property_count: 2
  slug: dream-sports-test-covered-by
- name: TestJourneyRequest
  property_count: 1
  slug: dream-sports-test-journey-request
- name: TokenResponse
  property_count: 6
  slug: dream-sports-token-response
- name: UpdateCheckResponse
  property_count: 12
  slug: dream-sports-update-check-response
- name: V1AdminLogoutRequestBody
  property_count: 1
  slug: dream-sports-v1-admin-logout-request-body
- name: V1GuestLoginRequestBody
  property_count: 3
  slug: dream-sports-v1-guest-login-request-body
jsonld:
- class_count: 120
  name: Dream Sports Context
  property_count: 267
  slug: dream-sports-context
layout: provider
mcp_servers:
- description: 'First-party Model Context Protocol server that exposes Odin — Dream Sports'' internal developer platform — to agents. It is a thin adapter: business logic stays in the Java services, and the server cal'
  name: Dream Sports MCP Server
  slug: odin-mcp
modified: '2026-08-04'
name: Dream Sports
nav: Providers
network: true
overview: 'Dream Sports publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 61 APIs, including Access Keys API, Account API, Acquisition API, and 58 more. Tagged areas include Company, Sports Technology, Fantasy Sports, Open Source, and Developer Tools.


  The Dream Sports catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Dream Sports'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, CLI, authentication, and 46 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Dream Sports API Rules
  rule_count: 54
  severity_counts:
    error: 27
    hint: 0
    info: 4
    warn: 23
  slug: dream-sports-rules
scopes:
- name: Dream Sports Scopes
  scope_count: 7
  slug: dream-sports-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: developing
  composite: 52.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 47.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.45
  coverage:
    artifact_dirs: 43
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 67.5
    developer_ergonomics: 45.9
    discoverability: 68.3
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 52.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 17.9
      derived: 0
      marker_coverage: 0.0
      total: 60
    mcp: first-party
    skills: derived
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
    score: 22.2
screenshot: https://apis.io/screenshots/dream-sports/dream-sports-2026-08-07T164521.png
security:
- kind: authentication
  name: Dream Sports Authentication
  slug: dream-sports-authentication
  summary_line: apiKey/http/openIdConnect · 6 schemes
- kind: domain-security
  name: Dream Sports Domain Security
  slug: dream-sports-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Dream Sports Vulnerability Disclosure
  slug: dream-sports-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 4
skills:
- name: Launch an in-app journey with Raven
  slug: dream-sports-launch-an-in-app-journey
  url: https://artifacts.apis.io/dream-sports/skills/dream-sports-launch-an-in-app-journey.md
- name: Manage Raven Thunder CTAs, behaviour tags and the event catalog
  slug: dream-sports-manage-thunder-ctas-and-events
  url: https://artifacts.apis.io/dream-sports/skills/dream-sports-manage-thunder-ctas-and-events.md
- name: Deploy and operate services on Odin through the MCP server
  slug: dream-sports-operate-odin-via-mcp
  url: https://artifacts.apis.io/dream-sports/skills/dream-sports-operate-odin-via-mcp.md
- name: Sign a user in with "Login with Dream11" (OpenID Connect)
  slug: dream-sports-sign-in-with-dream11
  url: https://artifacts.apis.io/dream-sports/skills/dream-sports-sign-in-with-dream11.md
slug: dream-sports
tags:
- Company
- Sports Technology
- Fantasy Sports
- Open Source
- Developer Tools
- Platform Engineering
- Authentication
- OpenID Connect
- Mobile
- React Native
- DevOps
- Observability
- Test Management
- OTA Updates
- Feature Flags
- India
- MCP
- Agent-Native
website: https://www.dreamsports.group/
---
