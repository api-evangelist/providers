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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.pixiebrix.com/api/
  baseurl_source: declared
  description: The activity API from PixieBrix — 23 operation(s) for activity.
  name: PixieBrix Activity API
  phrasing_intents:
  - id: retrieveEffectivePolicyResponse
    intent: Get my organization's effective activity policy
    question: Which activity policy applies to me across all my groups?
  - id: retrieveProhibitedLanguageCorpus
    intent: Get the organization's prohibited language corpus
    question: What words are blocked by the organization's prohibited language guard?
  - id: listCustomLanguages
    intent: List custom languages for the prohibited language guard
    question: How do I see my organization's custom language terms for the on-device guard?
  - id: updateCustomLanguageList
    intent: Replace the organization's custom language list
    question: How do I bulk upload a new list of forbidden words?
  - id: listAddressListMatches
    intent: Check an address hash against the known-address list
    question: Has the address my user typed been flagged as a known address?
  - id: listAddressListSummaries
    intent: Count the organization's known addresses
    question: How many addresses are on the organization's known-address list?
  - id: listActivityPolicies
    intent: List activity policies for an organization
    question: What activity policies exist for my organization?
  - id: createActivityPolicy
    intent: Create an activity policy
    question: How do I create a new activity policy for my organization?
  phrasing_ops: 28
  slug: pixiebrix-activity-api
- baseURL: https://app.pixiebrix.com/api/
  baseurl_source: declared
  description: The audit API from PixieBrix — 3 operation(s) for audit.
  name: PixieBrix Audit API
  phrasing_intents:
  - id: listAuditEvents
    intent: List an organization's audit events
    question: Who changed roles or joined our organization recently?
  - id: listAuditGroups
    intent: List audit events for a group
    question: What happened to a particular group?
  - id: listAuditDeployments
    intent: List audit events for a deployment
    question: What happened to a particular deployment?
  phrasing_ops: 3
  slug: pixiebrix-audit-api
- baseURL: https://app.pixiebrix.com/api/
  baseurl_source: declared
  description: The bricks API from PixieBrix — 6 operation(s) for bricks.
  name: PixieBrix Bricks API
  phrasing_intents:
  - id: listPackageMeta
    intent: List editable brick packages
    question: Which brick packages can I edit in the registry?
  - id: createPackage
    intent: Create a brick package
    question: How do I publish a new brick package to the registry?
  - id: retrievePackage
    intent: Get a brick package
    question: What config does a particular brick package have?
  - id: updatePackage
    intent: Update a brick package
    question: How do I change the config of an existing brick package?
  - id: destroyPackage
    intent: Delete a brick package
    question: How do I delete a brick package I no longer need?
  - id: listPackageVersionHeavies
    intent: List a brick package's versions
    question: Who last updated each version of a brick package?
  - id: retrievePackageVersionConfig
    intent: Get one version of a brick package
    question: What does a specific version of a brick package contain?
  - id: createCommitMessage
    intent: Generate a commit message for a package
    question: Can I get a commit message for a config diff?
  phrasing_ops: 10
  slug: pixiebrix-bricks-api
- baseURL: https://app.pixiebrix.com/api/
  baseurl_source: declared
  description: The campaigns API from PixieBrix — 4 operation(s) for campaigns.
  name: PixieBrix Campaigns API
  phrasing_intents:
  - id: retrieveCampaignEngagementJob
    intent: Check a campaign engagement job
    question: Has my campaign engagement report finished?
  - id: listCampaignDatabases
    intent: List databases in a campaign
    question: Which databases can my campaign members access?
  - id: createCampaignEngagementJob
    intent: Start a campaign engagement report
    question: How do I generate an engagement report for a campaign?
  - id: createCampaignEmailJob
    intent: Queue a campaign email job
    question: How do I send registration invitations to a campaign's members?
  phrasing_ops: 4
  slug: pixiebrix-campaigns-api
- baseURL: https://app.pixiebrix.com/api/
  baseurl_source: declared
  description: The config API from PixieBrix — 1 operation(s) for config.
  name: PixieBrix Config API
  phrasing_intents:
  - id: retrieveConfig
    intent: Get a public config setting
    question: What is the value of a public application config setting?
  phrasing_ops: 1
  slug: pixiebrix-config-api
- baseURL: https://app.pixiebrix.com/api/
  baseurl_source: declared
  description: The control-rooms API from PixieBrix — 3 operation(s) for control-rooms.
  name: PixieBrix Control Rooms API
  phrasing_intents:
  - id: retrieveControlRoom
    intent: Look up a control room by hostname
    question: Is there a control room registered for my hostname?
  - id: retrieveControlRoomConfiguration
    intent: Get a control room's configuration
    question: What URL and service account credentials does a control room use?
  - id: partialUpdateControlRoomConfiguration
    intent: Update a control room configuration
    question: How do I change the URL or service account of a control room?
  - id: destroyControlRoomConfiguration
    intent: Delete a control room configuration
    question: How do I remove a control room configuration?
  - id: createControlRoomConfiguration
    intent: Register a control room configuration
    question: How do I register a new control room with its service account?
  phrasing_ops: 5
  slug: pixiebrix-control-rooms-api
- baseURL: https://app.pixiebrix.com/api/
  baseurl_source: declared
  description: The copilot API from PixieBrix — 10 operation(s) for copilot.
  name: PixieBrix Copilot API
  phrasing_intents:
  - id: retrieveSkillDetail
    intent: Get a Copilot skill's content
    question: How do I fetch the generated content of a Copilot skill?
  - id: listSuggestedModPrompts
    intent: List suggested mod prompts
    question: What suggested prompts are available for generating mods?
  - id: createSuggestedModPromptBulkUpload
    intent: Bulk upsert suggested mod prompts
    question: How do I add many suggested mod prompts at once?
  - id: createModGeneration
    intent: Generate a new mod from a chat
    question: How do I generate a brand-new mod from a chat conversation?
  - id: createModEdit
    intent: Edit an existing mod with AI
    question: How do I get AI help editing an existing mod?
  - id: createChatCompletion
    intent: Stream a chat completion for the default copilot
    question: Can I stream a chat completion from the default chat copilot?
  - id: createModCopilotSessionFeedback
    intent: Rate a mod-generation session
    question: How do I rate the AI's help on a mod-generation session?
  - id: createExtractFromPage
    intent: Extract structured data from page HTML
    question: How do I pull structured data out of a page's HTML with AI?
  phrasing_ops: 11
  slug: pixiebrix-copilot-api
- baseURL: https://app.pixiebrix.com/api/
  baseurl_source: declared
  description: The databases API from PixieBrix — 12 operation(s) for databases.
  name: PixieBrix Databases API
  phrasing_intents:
  - id: listUserDatabases
    intent: List databases I can access
    question: Which databases can I access, whether owned or shared?
  - id: createUserDatabase
    intent: Create a database
    question: How do I create a new database?
  - id: retrieveDatabaseExportJob
    intent: Check a database export job
    question: Has my database export finished?
  - id: retrieveUserDatabase
    intent: Get a database's details
    question: What type and record count does a database have?
  - id: partialUpdateUserDatabase
    intent: Rename or change a database
    question: Can I rename a database I own?
  - id: destroyUserDatabase
    intent: Delete a database and its records
    question: How do I permanently delete a database?
  - id: retrieveUserDatabasePermission
    intent: Check my permissions on a database
    question: What permissions do I have on a database?
  - id: listRecords
    intent: List records in a database
    question: What records are stored in a database?
  phrasing_ops: 22
  slug: pixiebrix-databases-api
- baseURL: https://app.pixiebrix.com/api/
  baseurl_source: declared
  description: The deployments API from PixieBrix — 19 operation(s) for deployments.
  name: PixieBrix Deployments API
  phrasing_intents:
  - id: listUserHeartbeats
    intent: Check which deployments users are connected to
    question: Which deployments is a given user connected to?
  - id: telemetryListUserHeartbeat
    intent: Report a user's installed deployments
    question: How do I record which deployments a user has installed?
  - id: retrieveDeploymentDependenciesBatch
    intent: Get transitive dependencies for several deployments
    question: What packages and databases does a batch of deployments depend on?
  - id: retrieveDeploymentDetail
    intent: Get a deployment's detail
    question: What package and services does a deployment use?
  - id: updateDeploymentDetail
    intent: Replace a deployment's detail
    question: How do I fully replace a deployment's package and services?
  - id: partialUpdateDeploymentDetail
    intent: Update a deployment's detail
    question: Can I deactivate a deployment without replacing it?
  - id: destroyDeploymentDetail
    intent: Delete a deployment
    question: How do I delete a deployment?
  - id: retrieveDeploymentDependencies
    intent: Get a deployment's dependency tree
    question: What packages and databases does a deployment depend on?
  phrasing_ops: 30
  slug: pixiebrix-deployments-api
- baseURL: https://app.pixiebrix.com/api/
  baseurl_source: declared
  description: The events API from PixieBrix — 1 operation(s) for events.
  name: PixieBrix Events API
  phrasing_intents:
  - id: createEventList
    intent: Send client-side analytics events to telemetry
    question: How do I forward browser-side analytics events to the telemetry pipeline?
  phrasing_ops: 1
  slug: pixiebrix-events-api
- baseURL: https://app.pixiebrix.com/api/
  baseurl_source: declared
  description: The groups API from PixieBrix — 9 operation(s) for groups.
  name: PixieBrix Groups API
  phrasing_intents:
  - id: listGroupMemberships
    intent: List users in a group
    question: Who are the members of a particular group?
  - id: createGroupMembership
    intent: Add a user to a group
    question: How do I add a new member to a PixieBrix group?
  - id: updateGroupMembership
    intent: Add or remove users from a group
    question: How do I add a user to a group by email?
  - id: listGroupPackagePermissions
    intent: List packages a group can access
    question: Which packages has a group been granted access to?
  - id: createGroupPackagePermission
    intent: Grant a group access to packages
    question: How do I give a group access to a package?
  - id: listServiceAuthPermissions
    intent: List integrations a group can access
    question: Which shared integrations has a group been granted access to?
  - id: createServiceAuthPermission
    intent: Grant a group access to integrations
    question: How do I give a group access to a shared integration?
  - id: retrieveServiceAuthPermission
    intent: Get one integration permission for a group
    question: What does a single group integration permission grant?
  phrasing_ops: 22
  slug: pixiebrix-groups-api
- baseURL: https://app.pixiebrix.com/api/
  baseurl_source: declared
  conformant_ops: 0
  description: The health API from PixieBrix — 1 operation(s) for health.
  name: PixieBrix Health API
  phrasing_intents:
  - id: retrieveHealthCheck
    intent: Check service health
    question: Is the PixieBrix service up?
  phrasing_ops: 1
  slug: pixiebrix-health-api
- baseURL: https://app.pixiebrix.com/api/
  baseurl_source: declared
  description: The identify API from PixieBrix — 1 operation(s) for identify.
  name: PixieBrix Identify API
  phrasing_intents:
  - id: createIdentify
    intent: Record the current user's identity for telemetry
    question: How do I send the current user's identity and profile to the telemetry pipeline?
  phrasing_ops: 1
  slug: pixiebrix-identify-api
- baseURL: https://app.pixiebrix.com/api/
  baseurl_source: declared
  description: The invitations API from PixieBrix — 3 operation(s) for invitations.
  name: PixieBrix Invitations API
  phrasing_intents:
  - id: listMeInvitations
    intent: List my pending team invitations
    question: Which team membership invitations have been sent to me?
  - id: acceptMeInvitation
    intent: Accept a team membership invitation
    question: How do I join a team after being invited?
  - id: rejectMeInvitation
    intent: Decline a team membership invitation
    question: Can I turn down a team invitation without joining?
  phrasing_ops: 3
  slug: pixiebrix-invitations-api
- baseURL: https://app.pixiebrix.com/api/
  baseurl_source: declared
  description: The magic-link API from PixieBrix — 1 operation(s) for magic-link.
  name: PixieBrix Magic Link API
  phrasing_intents:
  - id: loginMagicLink
    intent: Sign in with a magic link
    question: How do I sign in to PixieBrix with a magic link?
  - id: createMagicLink
    intent: Request a magic link to sign in
    question: How do I get a magic link to sign in to PixieBrix?
  phrasing_ops: 2
  slug: pixiebrix-magic-link-api
- baseURL: https://app.pixiebrix.com/api/
  baseurl_source: declared
  conformant_ops: 1
  description: The marketplace API from PixieBrix — 3 operation(s) for marketplace.
  name: PixieBrix Marketplace API
  phrasing_intents:
  - id: listMarketplaceListings
    intent: List published marketplace listings
    question: Which published marketplace listings are available?
  - id: retrieveMarketplaceListing
    intent: Get a marketplace listing
    question: How do I view one published marketplace listing?
  - id: listTags
    intent: List marketplace tags
    question: What tags are used to categorize marketplace listings?
  phrasing_ops: 3
  slug: pixiebrix-marketplace-api
- baseURL: https://app.pixiebrix.com/api/
  baseurl_source: declared
  conformant_ops: 1
  description: The me API from PixieBrix — 7 operation(s) for me.
  name: PixieBrix Me API
  phrasing_intents:
  - id: retrieveMe
    intent: Get my profile and settings
    question: What organization and group memberships does my account have?
  - id: destroyMe
    intent: Permanently delete my account
    question: How do I permanently delete my PixieBrix account?
  - id: listControlRoomPrincipals
    intent: List my linked control rooms
    question: Which control rooms is my user linked to?
  - id: retrieveAuthToken
    intent: Get my auth token
    question: Where do I get the token for my current user?
  - id: retrieveUserExtensionSettings
    intent: Get my browser extension settings
    question: How do I see my browser extension's text selection menu and floating action button settings?
  - id: partialUpdateUserExtensionSettings
    intent: Update my browser extension settings
    question: How do I turn off the text selection menu for certain sites?
  - id: listMilestones
    intent: List my onboarding milestones
    question: Which onboarding milestones have I reached?
  - id: createMilestone
    intent: Record an onboarding milestone
    question: How do I mark that I've completed a step in the onboarding flow?
  phrasing_ops: 11
  slug: pixiebrix-me-api
- baseURL: https://app.pixiebrix.com/api/
  baseurl_source: declared
  description: The memberships API from PixieBrix — 1 operation(s) for memberships.
  name: PixieBrix Memberships API
  phrasing_intents:
  - id: retrieveOrganizationMembership
    intent: Get an organization membership
    question: What role and groups does a particular organization membership have?
  - id: updateOrganizationMembership
    intent: Replace an organization membership
    question: How do I overwrite an organization membership with a new role and groups?
  - id: partialUpdateOrganizationMembership
    intent: Change an organization membership
    question: Can I change just the role of an existing organization membership?
  - id: destroyOrganizationMembership
    intent: Remove an organization membership
    question: How do I remove a user from an organization?
  phrasing_ops: 4
  slug: pixiebrix-memberships-api
- baseURL: https://app.pixiebrix.com/api/
  baseurl_source: declared
  description: The onboarding API from PixieBrix — 1 operation(s) for onboarding.
  name: PixieBrix Onboarding API
  phrasing_intents:
  - id: createOnboarding
    intent: Mark the user as completing onboarding
    question: How do I record that a user has finished onboarding?
  phrasing_ops: 1
  slug: pixiebrix-onboarding-api
- baseURL: https://app.pixiebrix.com/api/
  baseurl_source: declared
  description: The organizations API from PixieBrix — 42 operation(s) for organizations.
  name: PixieBrix Organizations API
  phrasing_intents:
  - id: listCampaigns
    intent: List an organization's campaigns
    question: Which campaigns exist in my organization?
  - id: createCampaign
    intent: Create a campaign
    question: How do I create a new campaign in an organization?
  - id: retrieveCampaign
    intent: Get a campaign
    question: What are the details of one campaign in my organization?
  - id: partialUpdateCampaign
    intent: Rename a campaign
    question: Can I rename an existing campaign?
  - id: destroyCampaign
    intent: Delete a campaign
    question: How do I delete a campaign from an organization?
  - id: listCampaignMembers
    intent: List members of a campaign
    question: Who are the members of a campaign?
  - id: createCampaignMember
    intent: Invite a member to a campaign
    question: How do I invite someone to a campaign?
  - id: updateCampaignMember
    intent: Replace a campaign member's record
    question: How do I replace a member's record in a campaign?
  phrasing_ops: 70
  slug: pixiebrix-organizations-api
- baseURL: https://app.pixiebrix.com/api/
  baseurl_source: declared
  description: The permissions API from PixieBrix — 1 operation(s) for permissions.
  name: PixieBrix Permissions API
  phrasing_intents:
  - id: retrieveGroupPackagePermission
    intent: Get a group's package permission
    question: Which package does a particular group permission grant access to?
  - id: updateGroupPackagePermission
    intent: Replace a group package permission
    question: How do I change the package a group permission applies to?
  - id: partialUpdateGroupPackagePermission
    intent: Change selected fields of a group permission
    question: Can I change just the permission level on a group package permission?
  - id: destroyGroupPackagePermission
    intent: Revoke a group's package access
    question: How do I revoke a group's access to a package?
  phrasing_ops: 4
  slug: pixiebrix-permissions-api
- baseURL: https://app.pixiebrix.com/api/
  baseurl_source: declared
  description: The pipelines API from PixieBrix — 2 operation(s) for pipelines.
  name: PixieBrix Pipelines API
  phrasing_intents:
  - id: listPackagePromotionPipelines
    intent: List package promotion pipelines
    question: Which pipelines copy package versions from one package to another?
  - id: promotePackagePromotionPipeline
    intent: Promote a package version through a pipeline
    question: How do I copy a package version from a source package to a target package?
  phrasing_ops: 2
  slug: pixiebrix-pipelines-api
- baseURL: https://app.pixiebrix.com/api/
  baseurl_source: declared
  description: The platforms API from PixieBrix — 1 operation(s) for platforms.
  name: PixieBrix Platforms API
  phrasing_intents:
  - id: listPlatforms
    intent: List supported platforms
    question: Which platforms does PixieBrix support?
  phrasing_ops: 1
  slug: pixiebrix-platforms-api
- baseURL: https://app.pixiebrix.com/api/
  baseurl_source: declared
  description: The proxy API from PixieBrix — 1 operation(s) for proxy.
  name: PixieBrix Proxy API
  phrasing_intents:
  - id: createRequestProxy
    intent: Proxy requests through the API
    question: How do I route requests through the API proxy?
  phrasing_ops: 1
  slug: pixiebrix-proxy-api
- baseURL: https://app.pixiebrix.com/api/
  baseurl_source: declared
  conformant_ops: 0
  description: The registry API from PixieBrix — 2 operation(s) for registry.
  name: PixieBrix Registry API
  phrasing_intents:
  - id: listRegistryBricks
    intent: List bricks in the registry
    question: Which bricks are available in the registry?
  - id: retrieveRegistryBricks
    intent: Get a registry brick
    question: How do I look up one brick in the registry?
  phrasing_ops: 2
  slug: pixiebrix-registry-api
- baseURL: https://app.pixiebrix.com/api/
  baseurl_source: declared
  conformant_ops: 1
  description: The services API from PixieBrix — 3 operation(s) for services.
  name: PixieBrix Services API
  phrasing_intents:
  - id: listSanitizedAuths
    intent: List integration configurations with credentials hidden
    question: Which external service integrations are configured for my account?
  - id: createEditableAuth
    intent: Create an editable integration configuration
    question: How do I add a new service integration I can edit later?
  - id: retrieveEditableAuth
    intent: Get an editable integration configuration
    question: What service and credentials does a particular editable integration use?
  - id: updateEditableAuth
    intent: Replace an editable integration configuration
    question: How do I overwrite an existing integration configuration entirely?
  - id: partialUpdateEditableAuth
    intent: Change selected fields of an editable integration
    question: Can I rename an integration without resending its full config?
  - id: destroyEditableAuth
    intent: Delete an editable integration configuration
    question: How do I remove an integration configuration I no longer need?
  - id: createCreateLinkToken
    intent: Create a token for connecting external services
    question: How do I start connecting an external service to my account?
  phrasing_ops: 7
  slug: pixiebrix-services-api
- baseURL: https://app.pixiebrix.com/api/
  baseurl_source: declared
  description: The settings API from PixieBrix — 1 operation(s) for settings.
  name: PixieBrix Settings API
  phrasing_intents:
  - id: updateUserSettings
    intent: Replace my account settings
    question: How do I change my own account settings?
  - id: partialUpdateUserSettings
    intent: Change one account setting
    question: Can I change just my publishing scope without resending all settings?
  phrasing_ops: 2
  slug: pixiebrix-settings-api
- baseURL: https://app.pixiebrix.com/api/
  baseurl_source: declared
  description: The support API from PixieBrix — 29 operation(s) for support.
  name: PixieBrix Support API
  phrasing_intents:
  - id: listSupportUsers
    intent: Search support users
    question: How do I find a support user by email or name?
  - id: retrieveSupportUsers
    intent: Get a support user's profile
    question: What teams is a specific support user on?
  - id: retrieveSupportUserEvents
    intent: Get a user's product usage events
    question: What has a support user been doing in the product recently?
  - id: listUserErrors
    intent: List a user's recent errors
    question: What errors has a support user recently hit?
  - id: listSupportDeploymentErrors
    intent: List errors for a deployment
    question: What errors are happening on a particular deployment?
  - id: listSupportUserBricks
    intent: List a user's authored packages
    question: Which packages has a support user authored?
  - id: retrieveSupportUserBricks
    intent: Get one package a user authored
    question: Can I read the full config of a single package a user wrote?
  - id: listSupportUserFlags
    intent: Get a user's feature flags
    question: Which feature flags are enabled for a support user?
  phrasing_ops: 30
  slug: pixiebrix-support-api
- baseURL: https://app.pixiebrix.com/api/
  baseurl_source: declared
  description: The telemetry API from PixieBrix — 4 operation(s) for telemetry.
  name: PixieBrix Telemetry API
  phrasing_intents:
  - id: listPublicBlueprintErrorItemGroups
    intent: List marketplace mod errors grouped by error
    question: Which errors are users hitting most with published marketplace mods?
  - id: retrieveErrorDetail
    intent: Get full details of one error telemetry item
    question: What exactly happened in a specific mod error?
  - id: createErrorItem
    intent: Report a client error to telemetry
    question: How do I send a client-reported error to telemetry?
  - id: createExternalEvent
    intent: Record a custom user event via service account
    question: Can I record a custom user event from a Zap?
  phrasing_ops: 4
  slug: pixiebrix-telemetry-api
- baseURL: https://app.pixiebrix.com/api/
  baseurl_source: declared
  description: The tests API from PixieBrix — 2 operation(s) for tests.
  name: PixieBrix Tests API
  phrasing_intents:
  - id: destroyDeleteTestSocialAccount
    intent: Delete the test social account
    question: How do I clean up the test social-login account after a test run?
  - id: destroyDeleteRainforestAccount
    intent: Delete the test rainforest account
    question: How do I tear down the test rainforest account after automated testing?
  phrasing_ops: 2
  slug: pixiebrix-tests-api
- baseURL: https://app.pixiebrix.com/api/
  baseurl_source: declared
  description: The tours API from PixieBrix — 3 operation(s) for tours.
  name: PixieBrix Tours API
  phrasing_intents:
  - id: listTours
    intent: List guided tours
    question: Which guided tours are available to me across my organizations?
  - id: createTourRun
    intent: Start a guided tour
    question: How do I start a new run of a guided tour?
  - id: partialUpdateTourRun
    intent: Mark a tour run as complete or skipped
    question: How do I mark a guided tour run as completed?
  phrasing_ops: 3
  slug: pixiebrix-tours-api
artifact_total: 44
common:
- group: company
  title: ''
  type: Blog
  url: https://blog.pixiebrix.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.pixiebrix.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/pixiebrix/capabilities/pixiebrix-capability-edges.yml
  title: PixieBrix Business Capability Map
  type: CapabilityMap
  url: capabilities/pixiebrix-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/pixiebrix/overlays/pixiebrix-developer-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pixiebrix-developer-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.pixiebrix.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.pixiebrix.com/developer-api
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pixiebrix.com/
- group: docs
  title: ''
  type: APIReference
  url: https://app.pixiebrix.com/api/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pixiebrix.com/developer-api/making-an-api-request
- group: start
  title: ''
  type: SignUp
  url: https://app.pixiebrix.com/login/
- group: start
  title: ''
  type: Login
  url: https://app.pixiebrix.com/login/
- group: operate
  title: ''
  type: Support
  url: https://www.pixiebrix.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.pixiebrix.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pixiebrix.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pixiebrix.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pixiebrix.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pixiebrix
- group: operate
  title: ''
  type: StatusPage
  url: https://pixiebrix.statuspage.io/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.pixiebrix.com/
- group: auth
  title: ''
  type: Compliance
  url: https://www.pixiebrix.com/security
- group: auth
  href: https://artifacts.apis.io/pixiebrix/security/pixiebrix-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/pixiebrix-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pixiebrix/security/pixiebrix-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pixiebrix-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pixiebrix/security/pixiebrix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pixiebrix-domain-security.yml
- group: other
  title: ''
  type: Marketplace
  url: https://www.pixiebrix.com/marketplace
- group: agent
  href: https://artifacts.apis.io/pixiebrix/llms/pixiebrix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pixiebrix-llms.txt
- group: operate
  href: https://artifacts.apis.io/pixiebrix/changelog/pixiebrix-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pixiebrix-changelog.yml
- group: design
  href: https://artifacts.apis.io/pixiebrix/lifecycle/pixiebrix-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pixiebrix-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.pixiebrix.com/developer-api/deprecated-resources
- group: build
  href: https://artifacts.apis.io/pixiebrix/packages/pixiebrix-packages.yml
  title: ''
  type: Packages
  url: packages/pixiebrix-packages.yml
- group: design
  href: https://artifacts.apis.io/pixiebrix/conformance/pixiebrix-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pixiebrix-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/pixiebrix/plans/pixiebrix-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pixiebrix-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pixiebrix/rate-limits/pixiebrix-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pixiebrix-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/pixiebrix/sandbox/pixiebrix-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pixiebrix-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/pixiebrix/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/pixiebrix/terms/pixiebrix-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pixiebrix-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pixiebrix/privacy/pixiebrix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pixiebrix-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pixiebrix/compliance/pixiebrix-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pixiebrix-compliance.yml
- group: other
  href: https://artifacts.apis.io/pixiebrix/eligibility/pixiebrix-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pixiebrix-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pixiebrix/agent-browser-shield
created: '2026-08-26'
description: PixieBrix is a browser-based platform for customer care and enterprise operations teams that layers automation, AI assistance, integrations and real-time policy enforcement onto the web applications a team already uses, deployed as a lightweight browser extension and companion web app rather than an endpoint agent. Teams build "mods" from a library of prebuilt "bricks" — DOM readers, UI components, HTTP request bricks, AI/LLM bricks and data connectors — and administrators govern them centrally through activity policies, deployments, groups and audit trails. The public PixieBrix Developer API is a token-authenticated REST surface at https://app.pixiebrix.com/api/ covering team management, package/registry publishing, deployments, databases, activity policy and health checks, described by a published OpenAPI 3.0.2 specification.
finops:
- has_sources: true
  method: derived
  name: PixieBrix Finops
  primary_unit: user/month
  service_category: ''
  slug: pixiebrix-finops
  template: false
image: https://cdn.prod.website-files.com/627def74bc73d85070c65929/697cf1b5cee0b7370cdc763a_pixiebrixog.png
layout: provider
modified: '2026-10-06'
name: PixieBrix
nav: Providers
network: true
overview: 'PixieBrix publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Activity API, Audit API, Bricks API, and 28 more. Tagged areas include Company, Browser Extension, Low-Code, Automation, and Artificial Intelligence.


  The PixieBrix catalog on APIs.io includes 1 Spectral governance ruleset.


  PixieBrix''s developer surface includes engineering blog, documentation, API reference, getting-started guide, signup flow, support, pricing, and 32 more developer resources.'
plans:
- name: PixieBrix Plans Pricing
  plan_count: 14
  slug: pixiebrix-plans-pricing
- name: PixieBrix Price Estimates
  plan_count: 0
  slug: pixiebrix-price-estimates
random_paper: 20
rate_limits:
- limit_count: 1
  name: PixieBrix Rate Limits
  slug: pixiebrix-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: PixieBrix API Rules
  rule_count: 54
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 7
  slug: pixiebrix-rules
score:
  band: strong
  composite: 66.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 63.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.53
  coverage:
    artifact_dirs: 36
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 31.8
    contract_quality: 53.0
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 69.0
  previous_composite: 66.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 31
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/pixiebrix/pixiebrix-2026-09-02T151345.png
security:
- kind: authentication
  name: PixieBrix Authentication
  slug: pixiebrix-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PixieBrix Domain Security
  slug: pixiebrix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PixieBrix Vulnerability Disclosure
  slug: pixiebrix-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: PixieBrix Trust Center
  slug: pixiebrix-trust-center
  summary_line: SOC 2, PCI DSS, GDPR
skill_count: 4
skills:
- name: pixiebrix-audit-agent-activity
  slug: pixiebrix-audit-agent-activity
  url: https://artifacts.apis.io/pixiebrix/skills/pixiebrix-audit-agent-activity.md
- name: pixiebrix-deploy-mod-to-group
  slug: pixiebrix-deploy-mod-to-group
  url: https://artifacts.apis.io/pixiebrix/skills/pixiebrix-deploy-mod-to-group.md
- name: pixiebrix-manage-database-records
  slug: pixiebrix-manage-database-records
  url: https://artifacts.apis.io/pixiebrix/skills/pixiebrix-manage-database-records.md
- name: pixiebrix-onboard-team-member
  slug: pixiebrix-onboard-team-member
  url: https://artifacts.apis.io/pixiebrix/skills/pixiebrix-onboard-team-member.md
slug: pixiebrix
tags:
- Company
- Browser Extension
- Low-Code
- Automation
- Artificial Intelligence
- Customer Service
- Enterprise Operations
- Workflow Automation
- Agent Governance
- RPA
website: https://www.pixiebrix.com/
---
