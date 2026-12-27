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
  - rate-limits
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 56
  human_in_the_loop: 0
  name: Contentstack Agentic Access
  operation_count: 114
  slug: contentstack-agentic-access
  summary_line: 114 operations · 56 acting
api_count: 8
apis:
- description: The Contentstack GraphQL Content Delivery API enables developers to query content from their Contentstack stack using GraphQL syntax, allowing precise retrieval of only the fields and relationships ne
  name: Contentstack GraphQL Content Delivery API
  slug: graphql-content-delivery-api
- description: The Contentstack Image Delivery API allows developers to retrieve and transform images stored as assets in their Contentstack stacks. It supports on-the-fly image manipulation operations including res
  name: Contentstack Image Delivery API
  slug: image-delivery-api
- baseURL: https://launch-api.contentstack.com
  baseurl_source: declared
  description: The Contentstack Analytics API provides access to usage and performance metrics for CMS, Launch, and Automate products within a Contentstack organization. Developers can retrieve analytics data progra
  name: Contentstack Analytics API
  phrasing_intents:
  - id: getCacheRevalidationUsage
    intent: Check cache revalidation quota usage
    question: How many cache revalidations has my organization used this period?
  phrasing_ops: 1
  slug: analytics-api
- baseURL: https://automations-api.contentstack.com
  baseurl_source: declared
  description: Accounts represent authenticated connections to external services and third-party platforms used by automations as action targets.
  name: contentstack Accounts API
  phrasing_intents:
  - id: getAllAccounts
    intent: List connected service accounts
    question: Which third-party accounts are connected to my automation project?
  phrasing_ops: 1
  slug: contentstack-accounts-api
- baseURL: https://cdn.contentstack.io/v3
  baseurl_source: declared
  description: Assets are media files such as images, videos, and documents stored in the Contentstack asset library.
  name: contentstack Assets API
  phrasing_intents:
  - id: getAllAssets
    intent: List published assets
    question: How do I list all images and files in my Contentstack stack?
  - id: uploadAsset
    intent: Upload an asset file
    question: How do I upload an image or PDF to my stack?
  - id: getSingleAsset
    intent: Get one asset's details
    question: How do I get the file URL and size of a specific asset?
  phrasing_ops: 3
  slug: contentstack-assets-api
- baseURL: https://personalize-api.contentstack.com
  baseurl_source: declared
  description: Attributes represent individual user data characteristics such as age, location, or browsing history used to define audience segments.
  name: contentstack Attributes API
  phrasing_intents:
  - id: getAllAttributes
    intent: List Personalize user attributes
    question: Which user attributes can I use to build audience rules?
  - id: createAttribute
    intent: Define a new user attribute
    question: How do I add a custom attribute like plan tier for audience targeting?
  - id: updateAttribute
    intent: Update a user attribute definition
    question: Can I change the data type of an attribute I already defined?
  - id: deleteAttribute
    intent: Delete a user attribute
    question: Why can't I delete an attribute that audience rules still use?
  phrasing_ops: 4
  slug: contentstack-attributes-api
- baseURL: https://personalize-api.contentstack.com
  baseurl_source: declared
  description: Audiences are defined segments of users grouped by demographic, behavioral, or other attribute-based criteria for targeted content experiences.
  name: contentstack Audiences API
  phrasing_intents:
  - id: getAllAudiences
    intent: List audience segments
    question: What audiences have I defined in Personalize?
  - id: createAudience
    intent: Create an audience segment
    question: How do I build an audience from attribute conditions?
  - id: updateAudience
    intent: Update an audience's rules
    question: How do I change the rules of an existing audience?
  - id: deleteAudience
    intent: Delete an audience
    question: Can I delete an audience that an active experience still uses?
  phrasing_ops: 4
  slug: contentstack-audiences-api
- baseURL: https://automations-api.contentstack.com
  baseurl_source: declared
  description: Audit logs track all administrative actions taken within an automation project, providing a history of configuration changes.
  name: contentstack Audit Logs API
  phrasing_intents:
  - id: getAllAuditLogs
    intent: List admin audit logs for a project
    question: Who changed or deleted an automation in my project?
  phrasing_ops: 1
  slug: contentstack-audit-logs-api
- baseURL: https://automations-api.contentstack.com
  baseurl_source: declared
  description: Automations are individual workflow definitions that connect triggers (such as Contentstack content events) to actions (such as sending notifications or updating external systems).
  name: contentstack Automations API
  phrasing_intents:
  - id: getAllAutomations
    intent: List automations in a project
    question: Which automations are defined in my Automation Hub project?
  - id: getAutomation
    intent: Get an automation's configuration
    question: How do I view the trigger and steps of one automation?
  - id: activateAutomation
    intent: Activate an automation
    question: How do I turn on an automation so it runs on its trigger?
  - id: deactivateAutomation
    intent: Deactivate an automation
    question: How do I pause an automation without deleting it?
  phrasing_ops: 4
  slug: contentstack-automations-api
- baseURL: https://brand-kits-api.contentstack.com
  baseurl_source: declared
  description: Brand Kits are centralized repositories for an organization's brand identity assets, guidelines, and AI configuration. They are used to ensure consistent brand voice and style across AI-generated cont
  name: contentstack Brand Kits API
  phrasing_intents:
  - id: getAllBrandKits
    intent: List Brand Kits
    question: Which Brand Kits exist in my Contentstack organization?
  - id: createBrandKit
    intent: Create a Brand Kit
    question: How do I set up a Brand Kit for AI content generation?
  - id: getBrandKit
    intent: Get a Brand Kit
    question: How do I view the full brand identity settings of one Brand Kit?
  - id: updateBrandKit
    intent: Update a Brand Kit
    question: Can I rename an existing Brand Kit?
  - id: deleteBrandKit
    intent: Delete a Brand Kit
    question: Does deleting a Brand Kit also remove its voice profiles?
  phrasing_ops: 5
  slug: contentstack-brand-kits-api
- baseURL: https://cdn.contentstack.io/v3
  baseurl_source: declared
  description: Content types define the structure of content entries in a Contentstack stack. They specify the fields and their data types that entries must conform to.
  name: contentstack Content Types API
  phrasing_intents:
  - id: getAllContentTypes
    intent: List content types in a stack
    question: What content types are defined in my Contentstack stack?
  - id: createContentType
    intent: Create a content type schema
    question: How do I define a new content type with its fields?
  - id: getSingleContentType
    intent: Get a content type's schema
    question: How do I see the field definitions of one content type?
  - id: updateContentType
    intent: Change a content type's schema
    question: Will changing a content type's schema affect entries that already exist?
  - id: deleteContentType
    intent: Delete a content type
    question: Do I have to delete all entries before removing a content type?
  phrasing_ops: 5
  slug: contentstack-content-types-api
- baseURL: https://launch-api.contentstack.com
  baseurl_source: declared
  description: Deployments represent individual build and publish operations to a Launch environment. Each deployment has associated build logs, server logs, and status tracking.
  name: contentstack Deployments API
  phrasing_intents:
  - id: getAllDeployments
    intent: List deployments for a Launch environment
    question: How do I see the deployment history of a Launch environment?
  - id: createDeployment
    intent: Deploy to a Launch environment
    question: How do I trigger a new deployment on Launch?
  - id: getDeployment
    intent: Get a deployment's status
    question: Did my Launch deployment finish successfully?
  - id: getDeploymentLogs
    intent: Get build logs for a deployment
    question: Where can I read the build output of a failed Launch deployment?
  - id: getServerLogs
    intent: Get runtime server logs for a deployment
    question: How do I debug server-side rendering errors on my Launch site?
  phrasing_ops: 5
  slug: contentstack-deployments-api
- baseURL: https://cdn.contentstack.io/v3
  baseurl_source: declared
  description: Entries are instances of content types that hold the actual content data. They can be filtered, sorted, paginated, and localized.
  name: contentstack Entries API
  phrasing_intents:
  - id: getAllEntries
    intent: List published entries of a content type
    question: How do I fetch all published entries for a content type in Contentstack?
  - id: createEntry
    intent: Create a draft entry
    question: How do I add a new entry to a content type?
  - id: getSingleEntry
    intent: Get one published entry
    question: How do I retrieve a single published entry by its UID?
  - id: updateEntry
    intent: Update fields on an existing entry
    question: How do I change field values on an entry that already exists?
  - id: deleteEntry
    intent: Delete an entry
    question: Do I need to unpublish an entry before deleting it?
  - id: publishEntry
    intent: Publish an entry to environments
    question: How do I make an entry live on my production environment?
  - id: unpublishEntry
    intent: Unpublish an entry from environments
    question: How do I take an entry offline so the delivery API stops returning it?
  phrasing_ops: 7
  slug: contentstack-entries-api
- baseURL: https://cdn.contentstack.io/v3
  baseurl_source: declared
  description: Entry variants are customized versions of an entry created for personalization or A/B testing purposes.
  name: contentstack Entry Variants API
  phrasing_intents:
  - id: getAllEntryVariants
    intent: List personalization variants of an entry
    question: What personalized variants exist for one of my entries?
  - id: getSingleEntryVariant
    intent: Get one variant of an entry
    question: How do I fetch a specific variant of an entry by variant UID?
  phrasing_ops: 2
  slug: contentstack-entry-variants-api
- baseURL: https://api.contentstack.io/v3
  baseurl_source: declared
  description: Endpoints for managing deployment environments (e.g., production, staging) within a stack.
  name: contentstack Environments API
  phrasing_intents:
  - id: getAllEnvironments
    intent: List a stack's publishing environments
    question: Which publishing environments like production and staging are set up in my stack?
  - id: getProjectsByProjectUidEnvironments
    intent: List a Launch project's environments
    question: What environments and domains does my Launch project have?
  - id: createEnvironment
    intent: Create a Launch environment
    question: How do I add a new hosting environment to a Launch project?
  - id: getEnvironment
    intent: Get a Launch environment's details
    question: What's the latest deployment status of one Launch environment?
  - id: updateEnvironment
    intent: Update a Launch environment
    question: Can I change the domain of an existing Launch environment?
  - id: deleteEnvironment
    intent: Delete a Launch environment
    question: Does deleting a Launch environment remove its deployment history too?
  - id: revalidateCache
    intent: Revalidate the CDN cache for an environment
    question: How do I force the CDN to serve fresh content for my Launch site?
  phrasing_ops: 7
  slug: contentstack-environments-api
- baseURL: https://personalize-edge.contentstack.com
  baseurl_source: declared
  description: The events endpoint allows applications to track user actions and behavioral events for experience analytics and audience rule evaluation.
  name: contentstack Events API
  phrasing_intents:
  - id: trackEvents
    intent: Track user events
    question: How do I record an impression when a visitor sees an experience?
  - id: getAllEvents
    intent: List custom event definitions
    question: Which custom events are defined in my Personalize project?
  phrasing_ops: 2
  slug: contentstack-events-api
- baseURL: https://automations-api.contentstack.com
  baseurl_source: declared
  description: Execution logs record each time an automation runs, including the trigger context, steps executed, and success or failure status.
  name: contentstack Execution Logs API
  phrasing_intents:
  - id: getAllExecutionLogs
    intent: List automation run history
    question: How can I see every time my automations ran?
  - id: getExecutionLog
    intent: Get one automation run's details
    question: Why did a specific automation run fail?
  phrasing_ops: 2
  slug: contentstack-execution-logs-api
- baseURL: https://personalize-api.contentstack.com
  baseurl_source: declared
  description: Experiences define personalized content variations delivered to specific audience segments, supporting both segmented and A/B test configurations.
  name: contentstack Experiences API
  phrasing_intents:
  - id: getAllExperiences
    intent: List personalization experiences
    question: Which experiences are set up in my Personalize project?
  - id: createExperience
    intent: Create a segmented or A/B test experience
    question: How do I set up an A/B test in Contentstack Personalize?
  - id: getExperience
    intent: Get one experience's configuration
    question: How can I check the status and variants of a single experience?
  - id: updateExperience
    intent: Update an experience's variants or targeting
    question: Can I change the variants on an experience that already exists?
  - id: deleteExperience
    intent: Delete an experience
    question: Can I delete an experience while it is still active?
  - id: getExperiencePriority
    intent: Get the experience priority order
    question: Which experience wins when a visitor qualifies for more than one?
  - id: updateExperiencePriority
    intent: Reorder experience priority
    question: How do I make one experience take precedence over another?
  phrasing_ops: 7
  slug: contentstack-experiences-api
- baseURL: https://launch-api.contentstack.com
  baseurl_source: declared
  description: File upload endpoints provide pre-signed URLs for securely uploading build artifacts to Contentstack Launch infrastructure before triggering a deployment.
  name: contentstack File Uploads API
  phrasing_intents:
  - id: getProjectUploadUrl
    intent: Get a signed URL to upload a build
    question: How do I upload my build package before deploying to Launch?
  phrasing_ops: 1
  slug: contentstack-file-uploads-api
- baseURL: https://personalize-api.contentstack.com
  baseurl_source: declared
  description: Geolocation endpoints provide geographic datasets including regions, countries, and cities for location-based audience targeting.
  name: contentstack Geolocation API
  phrasing_intents:
  - id: getGeoRegions
    intent: List regions for location targeting
    question: Which geographic regions can I target in an audience rule?
  - id: getGeoCountries
    intent: List countries for location targeting
    question: Which countries are available for audience geotargeting?
  - id: getGeoCities
    intent: List cities for location targeting
    question: Can I target visitors by city in Personalize?
  phrasing_ops: 3
  slug: contentstack-geolocation-api
- baseURL: https://cdn.contentstack.io/v3
  baseurl_source: declared
  description: Global fields are reusable field groups that can be referenced across multiple content types within a Contentstack stack.
  name: contentstack Global Fields API
  phrasing_intents:
  - id: getAllGlobalFields
    intent: List reusable global fields
    question: What global fields are available to reuse in my content types?
  - id: getSingleGlobalField
    intent: Get a global field's schema
    question: How do I view the schema of one global field?
  phrasing_ops: 2
  slug: contentstack-global-fields-api
- baseURL: https://brand-kits-api.contentstack.com
  baseurl_source: declared
  description: LLM Configuration endpoints allow organizations to register custom API credentials for large language model providers, enabling content generation through their own LLM subscriptions.
  name: contentstack LLM Configuration API
  phrasing_intents:
  - id: getLlmConfig
    intent: Get a Brand Kit's custom LLM settings
    question: Which LLM provider is my Brand Kit configured to use?
  - id: configureLlm
    intent: Set custom LLM credentials for a Brand Kit
    question: Can I use my own LLM API key for content generation in a Brand Kit?
  phrasing_ops: 2
  slug: contentstack-llm-configuration-api
- baseURL: https://personalize-edge.contentstack.com
  baseurl_source: declared
  description: The manifest endpoint returns a list of all active experiences and their corresponding variants that are activated for the current user based on their attributes and audience membership.
  name: contentstack Manifest API
  phrasing_intents:
  - id: getManifest
    intent: Get the personalization manifest for a visitor
    question: Which content variants should I show a visitor at session start?
  phrasing_ops: 1
  slug: contentstack-manifest-api
- baseURL: https://api.contentstack.io/v3
  baseurl_source: declared
  description: Endpoints for managing Contentstack organizations, including user invitations, roles, stacks, and audit logs at the organization level.
  name: contentstack Organizations API
  phrasing_intents:
  - id: getAllOrganizations
    intent: List my organizations
    question: Which Contentstack organizations am I a member of?
  - id: getOrganization
    intent: Get an organization's details
    question: What plan is my organization on?
  - id: getOrganizationStacks
    intent: List stacks in an organization
    question: Which stacks belong to a specific organization?
  phrasing_ops: 3
  slug: contentstack-organizations-api
- baseURL: https://automations-api.contentstack.com
  baseurl_source: declared
  description: Automation projects are containers for automations within a Contentstack organization. Each project groups related automations and can have its own variables and account connections.
  name: contentstack Projects API
  phrasing_intents:
  - id: getAllProjects
    intent: List automation projects in an organization
    question: Which Automation Hub projects exist in my Contentstack organization?
  - id: createProject
    intent: Create an automation project
    question: How do I start a new Automation Hub project to hold my automations?
  - id: getProject
    intent: Get an automation project's details
    question: What's the status and creation date of one of my automation projects?
  - id: updateProject
    intent: Rename or redescribe an automation project
    question: Can I rename an Automation Hub project after creating it?
  - id: deleteProject
    intent: Delete an automation project
    question: What gets removed when I delete an Automation Hub project?
  - id: getProjects
    intent: List Launch hosting projects
    question: Which Contentstack Launch projects do I have for hosting web apps?
  - id: postProjects
    intent: Create a Launch project for a web app
    question: How do I create a Launch project to deploy my website?
  - id: getProjectsByProjectUid
    intent: Get a Launch project's details
    question: Which stack is a given Launch project linked to?
  phrasing_ops: 10
  slug: contentstack-projects-api
- baseURL: https://auth-api.contentstack.com
  baseurl_source: declared
  description: SCIM group endpoints allow Identity Providers to manage group memberships in Contentstack, which map to role-based access control within the CMS.
  name: contentstack SCIM Groups API
  phrasing_intents:
  - id: listScimGroups
    intent: List SCIM groups in an organization
    question: How does my identity provider list the groups in a Contentstack org over SCIM?
  - id: createScimGroup
    intent: Provision a group via SCIM
    question: How do I push a new group from my IdP into Contentstack?
  - id: getScimGroup
    intent: Get a SCIM group
    question: How do I fetch one SCIM group resource by its ID?
  - id: replaceScimGroup
    intent: Replace a SCIM group and its full membership
    question: How do I sync a group's entire membership from my IdP in one call?
  - id: updateScimGroup
    intent: Add or remove SCIM group members
    question: Can I add a single member to a SCIM group without resending the full list?
  - id: deleteScimGroup
    intent: Delete a SCIM group
    question: What happens to group members when a SCIM group is deleted?
  phrasing_ops: 6
  slug: contentstack-scim-groups-api
- baseURL: https://auth-api.contentstack.com
  baseurl_source: declared
  description: Schema discovery endpoints implement the SCIM 2.0 service provider configuration, returning supported schemas and resource types for IdP compatibility validation.
  name: contentstack SCIM Schema Discovery API
  phrasing_intents:
  - id: getScimSchemas
    intent: Get supported SCIM schemas
    question: Which SCIM user and group attributes does Contentstack support?
  - id: getScimResourceTypes
    intent: Get supported SCIM resource types
    question: What SCIM resource types and endpoints are available?
  phrasing_ops: 2
  slug: contentstack-scim-schema-discovery-api
- baseURL: https://auth-api.contentstack.com
  baseurl_source: declared
  description: SCIM user endpoints enable Identity Providers to provision, update, and deprovision user accounts within a Contentstack organization following the SCIM 2.0 User schema.
  name: contentstack SCIM Users API
  phrasing_intents:
  - id: listScimUsers
    intent: List SCIM users in an organization
    question: How does my IdP list Contentstack users over SCIM?
  - id: createScimUser
    intent: Provision a user via SCIM
    question: How do I provision a new Contentstack user from my identity provider?
  - id: getScimUser
    intent: Get a SCIM user
    question: How do I fetch a single SCIM user resource by ID?
  - id: replaceScimUser
    intent: Replace a SCIM user's full record
    question: What happens to attributes I omit when fully replacing a SCIM user?
  - id: updateScimUser
    intent: Activate, deactivate or patch a SCIM user
    question: How do I deactivate a Contentstack user through SCIM without replacing the record?
  phrasing_ops: 5
  slug: contentstack-scim-users-api
- baseURL: https://api.contentstack.io/v3
  baseurl_source: declared
  description: Endpoints for creating and managing Contentstack stacks, including settings, users, sharing, and ownership transfer.
  name: contentstack Stacks API
  phrasing_intents:
  - id: getAllStacks
    intent: List stacks I can access
    question: Which Contentstack stacks do I have access to?
  - id: createStack
    intent: Create a stack
    question: How do I create a new stack in my organization?
  - id: getStack
    intent: Get a stack's settings
    question: How do I see a stack's plan and region?
  - id: updateStack
    intent: Update a stack's settings
    question: How do I rename a stack or change its description?
  - id: deleteStack
    intent: Delete a stack
    question: What gets deleted when I remove a whole stack?
  phrasing_ops: 5
  slug: contentstack-stacks-api
- baseURL: https://cdn.contentstack.io/v3
  baseurl_source: declared
  description: The synchronization endpoints allow developers to sync published content incrementally, enabling efficient local caching and offline-first patterns.
  name: contentstack Synchronization API
  phrasing_intents:
  - id: syncContent
    intent: Sync published content changes
    question: How do I download all published entries and assets for an offline copy?
  phrasing_ops: 1
  slug: contentstack-synchronization-api
- baseURL: https://personalize-edge.contentstack.com
  baseurl_source: declared
  description: Endpoints for setting, updating, and merging user attribute data used to determine audience membership and personalized content targeting.
  name: contentstack User Attributes API
  phrasing_intents:
  - id: setUserAttributes
    intent: Set attributes on a visitor
    question: How do I store profile data about a visitor for audience targeting?
  - id: mergeUserAttributes
    intent: Merge an anonymous visitor into a known user
    question: How do I combine an anonymous visitor's data with their account after login?
  phrasing_ops: 2
  slug: contentstack-user-attributes-api
- baseURL: https://api.contentstack.io/v3
  baseurl_source: declared
  description: Endpoints for authenticating users and managing session tokens within Contentstack.
  name: contentstack User Sessions API
  phrasing_intents:
  - id: loginUser
    intent: Log in and get an authtoken
    question: How do I get an authtoken with my email and password?
  - id: logoutUser
    intent: Log out and invalidate the authtoken
    question: How do I invalidate my current authtoken?
  phrasing_ops: 2
  slug: contentstack-user-sessions-api
- baseURL: https://api.contentstack.io/v3
  baseurl_source: declared
  description: Endpoints for managing Contentstack user accounts including profile updates, password resets, and account activation.
  name: contentstack Users API
  phrasing_intents:
  - id: getUser
    intent: Get my user profile
    question: Which organizations does my Contentstack account belong to?
  - id: updateUser
    intent: Update my user profile
    question: How do I change my first or last name on my account?
  phrasing_ops: 2
  slug: contentstack-users-api
- baseURL: https://automations-api.contentstack.com
  baseurl_source: declared
  description: Project variables are reusable key-value pairs that can be referenced across multiple automations within a project.
  name: contentstack Variables API
  phrasing_intents:
  - id: getAllVariables
    intent: List automation project variables
    question: What reusable variables are defined in my automation project?
  - id: createVariable
    intent: Create a project variable
    question: How do I store an API key as a secret variable for my automations?
  phrasing_ops: 2
  slug: contentstack-variables-api
- baseURL: https://brand-kits-api.contentstack.com
  baseurl_source: declared
  description: Voice Profiles define the writing style, tone, and persona characteristics for AI content generation within a Brand Kit. Multiple voice profiles can be created to support different content contexts or
  name: contentstack Voice Profiles API
  phrasing_intents:
  - id: getAllVoiceProfiles
    intent: List a Brand Kit's voice profiles
    question: Which voice profiles are attached to my Brand Kit?
  - id: createVoiceProfile
    intent: Create a voice profile
    question: How do I define a writing tone for AI-generated content in a Brand Kit?
  - id: getVoiceProfile
    intent: Get a voice profile
    question: How do I view the tone and style guidelines of one voice profile?
  - id: updateVoiceProfile
    intent: Update a voice profile
    question: Can I change the tone of an existing voice profile?
  - id: deleteVoiceProfile
    intent: Delete a voice profile
    question: How do I remove a voice profile from a Brand Kit?
  phrasing_ops: 5
  slug: contentstack-voice-profiles-api
artifact_total: 205
asyncapis:
- description: Contentstack Webhooks provide event-driven notifications for content lifecycle events within a stack. When configured, Contentstack sends HTTP POST requests to your specified endpoint URL whenever mat
  name: Contentstack Webhooks
  slug: contentstack-webhooks-asyncapi
collections:
- collection_type: open
  name: Contentstack Analytics Accounts API
  slug: open-contentstack-accounts-api
- collection_type: open
  name: Contentstack Accounts Analytics API
  slug: open-contentstack-analytics-api
- collection_type: open
  name: Contentstack Analytics Accounts Assets API
  slug: open-contentstack-assets-api
- collection_type: open
  name: Contentstack Analytics Accounts Attributes API
  slug: open-contentstack-attributes-api
- collection_type: open
  name: Contentstack Analytics Accounts Audiences API
  slug: open-contentstack-audiences-api
- collection_type: open
  name: Contentstack Analytics Accounts Audit Logs API
  slug: open-contentstack-audit-logs-api
- collection_type: open
  name: Contentstack Automate Management API
  slug: open-contentstack-automate-management-api
- collection_type: open
  name: Contentstack Analytics Accounts Automations API
  slug: open-contentstack-automations-api
- collection_type: open
  name: Contentstack Brand Kit Management API
  slug: open-contentstack-brand-kit-management-api
- collection_type: open
  name: Contentstack Analytics Accounts Brand Kits API
  slug: open-contentstack-brand-kits-api
- collection_type: open
  name: Contentstack Analytics Accounts Cache Analytics API
  slug: open-contentstack-cache-analytics-api
- collection_type: open
  name: Contentstack Content Delivery API
  slug: open-contentstack-content-delivery-api
- collection_type: open
  name: Contentstack Content Management API
  slug: open-contentstack-content-management-api
- collection_type: open
  name: Contentstack Analytics Accounts Content Types API
  slug: open-contentstack-content-types-api
- collection_type: open
  name: Contentstack Analytics Accounts Deployments API
  slug: open-contentstack-deployments-api
- collection_type: open
  name: Contentstack Analytics Accounts Device Usage API
  slug: open-contentstack-device-usage-api
- collection_type: open
  name: Contentstack Analytics Accounts Entries API
  slug: open-contentstack-entries-api
- collection_type: open
  name: Contentstack Analytics Accounts Entry Variants API
  slug: open-contentstack-entry-variants-api
- collection_type: open
  name: Contentstack Analytics Accounts Environments API
  slug: open-contentstack-environments-api
- collection_type: open
  name: Contentstack Analytics Accounts Events API
  slug: open-contentstack-events-api
- collection_type: open
  name: Contentstack Analytics Accounts Execution Logs API
  slug: open-contentstack-execution-logs-api
- collection_type: open
  name: Contentstack Analytics Accounts Experiences API
  slug: open-contentstack-experiences-api
- collection_type: open
  name: Contentstack Analytics Accounts File Uploads API
  slug: open-contentstack-file-uploads-api
- collection_type: open
  name: Contentstack Analytics Accounts Generative AI API
  slug: open-contentstack-generative-ai-api
- collection_type: open
  name: Contentstack Analytics Accounts Geolocation API
  slug: open-contentstack-geolocation-api
- collection_type: open
  name: Contentstack Analytics Accounts Global Fields API
  slug: open-contentstack-global-fields-api
- collection_type: open
  name: Contentstack Analytics Accounts Jobs API
  slug: open-contentstack-jobs-api
- collection_type: open
  name: Contentstack Analytics Accounts Knowledge Vault API
  slug: open-contentstack-knowledge-vault-api
- collection_type: open
  name: Contentstack Launch API
  slug: open-contentstack-launch-api
- collection_type: open
  name: Contentstack Analytics Accounts LLM Configuration API
  slug: open-contentstack-llm-configuration-api
- collection_type: open
  name: Contentstack Analytics Accounts Manifest API
  slug: open-contentstack-manifest-api
- collection_type: open
  name: Contentstack Analytics Accounts Organizations API
  slug: open-contentstack-organizations-api
- collection_type: open
  name: Contentstack Personalize Edge API
  slug: open-contentstack-personalize-edge-api
- collection_type: open
  name: Contentstack Personalize Management API
  slug: open-contentstack-personalize-management-api
- collection_type: open
  name: Contentstack Analytics Accounts Projects API
  slug: open-contentstack-projects-api
- collection_type: open
  name: Contentstack SCIM API
  slug: open-contentstack-scim-api
- collection_type: open
  name: Contentstack Analytics Accounts SCIM Groups API
  slug: open-contentstack-scim-groups-api
- collection_type: open
  name: Contentstack Analytics Accounts SCIM Schema Discovery API
  slug: open-contentstack-scim-schema-discovery-api
- collection_type: open
  name: Contentstack Analytics Accounts SCIM Users API
  slug: open-contentstack-scim-users-api
- collection_type: open
  name: Contentstack Analytics Accounts SDK Usage API
  slug: open-contentstack-sdk-usage-api
- collection_type: open
  name: Contentstack Analytics Accounts Stacks API
  slug: open-contentstack-stacks-api
- collection_type: open
  name: Contentstack Analytics Accounts Status Code Analytics API
  slug: open-contentstack-status-code-analytics-api
- collection_type: open
  name: Contentstack Analytics Accounts Subscription Usage API
  slug: open-contentstack-subscription-usage-api
- collection_type: open
  name: Contentstack Analytics Accounts Synchronization API
  slug: open-contentstack-synchronization-api
- collection_type: open
  name: Contentstack Analytics Accounts URL Analytics API
  slug: open-contentstack-url-analytics-api
- collection_type: open
  name: Contentstack Analytics Accounts Usage Analytics API
  slug: open-contentstack-usage-analytics-api
- collection_type: open
  name: Contentstack Analytics Accounts User Attributes API
  slug: open-contentstack-user-attributes-api
- collection_type: open
  name: Contentstack Analytics Accounts User Sessions API
  slug: open-contentstack-user-sessions-api
- collection_type: open
  name: Contentstack Analytics Accounts Users API
  slug: open-contentstack-users-api
- collection_type: open
  name: Contentstack Analytics Accounts Variables API
  slug: open-contentstack-variables-api
- collection_type: open
  name: Contentstack Analytics Accounts Voice Profiles API
  slug: open-contentstack-voice-profiles-api
common:
- group: other
  href: https://artifacts.apis.io/contentstack/capabilities/contentstack-capability-edges.yml
  title: Contentstack Business Capability Map
  type: CapabilityMap
  url: capabilities/contentstack-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/contentstack/finops/contentstack-finops.yml
  title: ''
  type: FinOps
  url: finops/contentstack-finops.yml
- group: company
  title: ''
  type: Website
  url: https://contentstack.com
- group: agent
  href: https://artifacts.apis.io/contentstack/agentic-access/contentstack-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/contentstack-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/contentstack/security/contentstack-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/contentstack-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/contentstack/security/contentstack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/contentstack-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/contentstack/authentication/contentstack-authentication.yml
  title: ''
  type: Authentication
  url: authentication/contentstack-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/contentstack
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/contentstack
- group: docs
  href: https://artifacts.apis.io/contentstack/asyncapi/contentstack-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/contentstack-webhooks-asyncapi.yml
- group: docs
  href: https://artifacts.apis.io/contentstack/json-schema/contentstack-entry-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/contentstack-entry-schema.json
- group: docs
  href: https://artifacts.apis.io/contentstack/json-schema/contentstack-stack-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/contentstack-stack-schema.json
- group: docs
  href: https://artifacts.apis.io/contentstack/json-schema/contentstack-webhook-payload-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/contentstack-webhook-payload-schema.json
- group: design
  href: https://artifacts.apis.io/contentstack/json-ld/contentstack-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/contentstack-context.jsonld
- group: design
  href: https://artifacts.apis.io/contentstack/vocabulary/contentstack-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/contentstack-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/contentstack/rules/contentstack-rules.yml
  title: ''
  type: SpectralRules
  url: rules/contentstack-rules.yml
- group: agent
  href: https://artifacts.apis.io/contentstack/mcp/contentstack-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/contentstack-mcp.yml
- group: build
  href: https://artifacts.apis.io/contentstack/mcp/contentstack-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/contentstack-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/contentstack/llms/contentstack-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/contentstack-llms.txt
- group: build
  href: https://artifacts.apis.io/contentstack/packages/contentstack-packages.yml
  title: ''
  type: Packages
  url: packages/contentstack-packages.yml
- group: build
  href: https://artifacts.apis.io/contentstack/packages/contentstack-packages.yml
  title: ''
  type: SDKs
  url: packages/contentstack-packages.yml
- group: build
  href: https://artifacts.apis.io/contentstack/cli/contentstack-cli.yml
  title: ''
  type: CLI
  url: cli/contentstack-cli.yml
- group: design
  href: https://artifacts.apis.io/contentstack/components/contentstack-components.yml
  title: ''
  type: Components
  url: components/contentstack-components.yml
- group: design
  href: https://artifacts.apis.io/contentstack/conventions/contentstack-conventions.yml
  title: ''
  type: Conventions
  url: conventions/contentstack-conventions.yml
- group: design
  href: https://artifacts.apis.io/contentstack/conformance/contentstack-conformance.yml
  title: ''
  type: Conformance
  url: conformance/contentstack-conformance.yml
- group: auth
  href: https://artifacts.apis.io/contentstack/conformance/contentstack-conformance.yml
  title: ''
  type: Compliance
  url: conformance/contentstack-conformance.yml
- group: design
  href: https://artifacts.apis.io/contentstack/errors/contentstack-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/contentstack-problem-types.yml
- group: design
  href: https://artifacts.apis.io/contentstack/lifecycle/contentstack-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/contentstack-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.contentstack.com/
- group: operate
  href: https://artifacts.apis.io/contentstack/changelog/contentstack-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/contentstack-changelog.yml
- group: auth
  href: https://artifacts.apis.io/contentstack/scopes/contentstack-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/contentstack-scopes.yml
- group: design
  href: https://artifacts.apis.io/contentstack/data-model/contentstack-data-model.yml
  title: ''
  type: DataModel
  url: data-model/contentstack-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/contentstack/plans/contentstack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/contentstack-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/contentstack/rate-limits/contentstack-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/contentstack-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/contentstack/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/contentstack/asyncapi/contentstack-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/contentstack-webhooks-asyncapi.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.contentstack.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.contentstack.com/docs/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.contentstack.com/docs/developers/apis
- group: commercial
  title: ''
  type: Pricing
  url: https://www.contentstack.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.contentstack.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.contentstack.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.contentstack.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.contentstack.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.contentstack.com/legal/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/contentstack
- group: auth
  title: ''
  type: Security
  url: https://www.contentstack.com/docs/developers/security
- group: commercial
  href: https://artifacts.apis.io/contentstack/terms/contentstack-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/contentstack-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/contentstack/privacy/contentstack-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/contentstack-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/contentstack/compliance/contentstack-compliance.yml
  title: ''
  type: Attestations
  url: compliance/contentstack-compliance.yml
- group: other
  href: https://artifacts.apis.io/contentstack/eligibility/contentstack-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/contentstack-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/contentstack/contentstack-agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/contentstack/cli
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/contentstack/cli-plugins
created: '2026-05-04'
description: Contentstack is a composable, API-first content platform — an Agentic Experience Platform built around a headless CMS, a real-time customer data layer and an agent runtime. Developers reach it through a read-only Content Delivery API on a global CDN, a write-side Content Management API, a read-only GraphQL delivery surface, an on-the-fly Image Delivery API, and product APIs for Launch (front-end hosting), Automation Hub, Personalize, BrandKit AI and SCIM 2.0 user provisioning. Contentstack publishes a 95-scope OAuth 2.0 reference, an llms.txt, markdown twins of its API reference pages, and a first-party Model Context Protocol server exposing 206 tools whose definitions — including the REST call each one makes — it serves anonymously as JSON.
finops:
- has_sources: true
  method: derived
  name: Contentstack Finops
  primary_unit: subscription
  service_category: ''
  slug: contentstack-finops
  template: false
graphqls:
- description: The Contentstack GraphQL Content Delivery API enables developers to query content from their Contentstack stack using GraphQL syntax, allowing precise retrieval of only the fields and relationships ne
  name: contentstack GraphQL API
  slug: contentstack-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/contentstack.png
json_schemas:
- name: Account
  property_count: 4
  slug: contentstack-account
- name: AccountList
  property_count: 1
  slug: contentstack-accountlist
- name: AnalyticsRequest
  property_count: 5
  slug: contentstack-analyticsrequest
- name: Asset
  property_count: 8
  slug: contentstack-asset
- name: AssetList
  property_count: 2
  slug: contentstack-assetlist
- name: Attribute
  property_count: 5
  slug: contentstack-attribute
- name: AttributeList
  property_count: 1
  slug: contentstack-attributelist
- name: Audience
  property_count: 5
  slug: contentstack-audience
- name: AudienceList
  property_count: 1
  slug: contentstack-audiencelist
- name: AuditLog
  property_count: 4
  slug: contentstack-auditlog
- name: AuditLogList
  property_count: 1
  slug: contentstack-auditloglist
- name: Automation
  property_count: 7
  slug: contentstack-automation
- name: AutomationList
  property_count: 1
  slug: contentstack-automationlist
- name: BrandKit
  property_count: 6
  slug: contentstack-brandkit
- name: BrandKitList
  property_count: 2
  slug: contentstack-brandkitlist
- name: CacheUsage
  property_count: 4
  slug: contentstack-cacheusage
- name: ContentType
  property_count: 6
  slug: contentstack-contenttype
- name: ContentTypeList
  property_count: 2
  slug: contentstack-contenttypelist
- name: CreateAttributeRequest
  property_count: 3
  slug: contentstack-createattributerequest
- name: CreateAudienceRequest
  property_count: 3
  slug: contentstack-createaudiencerequest
- name: CreateBrandKitRequest
  property_count: 2
  slug: contentstack-createbrandkitrequest
- name: CreateContentTypeRequest
  property_count: 1
  slug: contentstack-createcontenttyperequest
- name: CreateDeploymentRequest
  property_count: 2
  slug: contentstack-createdeploymentrequest
- name: CreateEntryRequest
  property_count: 1
  slug: contentstack-createentryrequest
- name: CreateEnvironmentRequest
  property_count: 2
  slug: contentstack-createenvironmentrequest
- name: CreateEventRequest
  property_count: 2
  slug: contentstack-createeventrequest
- name: CreateExperienceRequest
  property_count: 3
  slug: contentstack-createexperiencerequest
- name: CreateLlmConfigRequest
  property_count: 4
  slug: contentstack-createllmconfigrequest
- name: CreateProjectRequest
  property_count: 2
  slug: contentstack-createprojectrequest
- name: CreateStackRequest
  property_count: 1
  slug: contentstack-createstackrequest
- name: CreateVariableRequest
  property_count: 4
  slug: contentstack-createvariablerequest
- name: CreateVoiceProfileRequest
  property_count: 4
  slug: contentstack-createvoiceprofilerequest
- name: DeleteResponse
  property_count: 1
  slug: contentstack-deleteresponse
- name: Deployment
  property_count: 4
  slug: contentstack-deployment
- name: DeploymentList
  property_count: 1
  slug: contentstack-deploymentlist
- name: Contentstack Entry
  property_count: 14
  slug: contentstack-entry
- name: EntryList
  property_count: 2
  slug: contentstack-entrylist
- name: EntryVariant
  property_count: 3
  slug: contentstack-entryvariant
- name: EntryVariantList
  property_count: 1
  slug: contentstack-entryvariantlist
- name: Environment
  property_count: 4
  slug: contentstack-environment
- name: EnvironmentList
  property_count: 1
  slug: contentstack-environmentlist
- name: Error
  property_count: 2
  slug: contentstack-error
- name: EventList
  property_count: 1
  slug: contentstack-eventlist
- name: ExecutionLog
  property_count: 6
  slug: contentstack-executionlog
- name: ExecutionLogList
  property_count: 1
  slug: contentstack-executionloglist
- name: Experience
  property_count: 6
  slug: contentstack-experience
- name: ExperienceList
  property_count: 1
  slug: contentstack-experiencelist
- name: ExperiencePriority
  property_count: 1
  slug: contentstack-experiencepriority
- name: ExperienceVariant
  property_count: 4
  slug: contentstack-experiencevariant
- name: Field
  property_count: 5
  slug: contentstack-field
- name: GenAIRequest
  property_count: 3
  slug: contentstack-genairequest
- name: GenAIResponse
  property_count: 2
  slug: contentstack-genairesponse
- name: GeoItem
  property_count: 3
  slug: contentstack-geoitem
- name: GeoList
  property_count: 1
  slug: contentstack-geolist
- name: GlobalField
  property_count: 5
  slug: contentstack-globalfield
- name: GlobalFieldList
  property_count: 1
  slug: contentstack-globalfieldlist
- name: IngestContentRequest
  property_count: 3
  slug: contentstack-ingestcontentrequest
- name: JobData
  property_count: 4
  slug: contentstack-jobdata
- name: JobResponse
  property_count: 2
  slug: contentstack-jobresponse
- name: KnowledgeVaultResponse
  property_count: 3
  slug: contentstack-knowledgevaultresponse
- name: LlmConfig
  property_count: 4
  slug: contentstack-llmconfig
- name: LogEntry
  property_count: 3
  slug: contentstack-logentry
- name: LoginRequest
  property_count: 1
  slug: contentstack-loginrequest
- name: LoginResponse
  property_count: 1
  slug: contentstack-loginresponse
- name: LogResponse
  property_count: 1
  slug: contentstack-logresponse
- name: Manifest
  property_count: 1
  slug: contentstack-manifest
- name: ManifestExperience
  property_count: 4
  slug: contentstack-manifestexperience
- name: MergeUserAttributesRequest
  property_count: 2
  slug: contentstack-mergeuserattributesrequest
- name: Organization
  property_count: 4
  slug: contentstack-organization
- name: OrganizationList
  property_count: 1
  slug: contentstack-organizationlist
- name: PersonalizeEvent
  property_count: 4
  slug: contentstack-personalizeevent
- name: Project
  property_count: 6
  slug: contentstack-project
- name: ProjectList
  property_count: 1
  slug: contentstack-projectlist
- name: PublishRequest
  property_count: 1
  slug: contentstack-publishrequest
- name: ScimError
  property_count: 3
  slug: contentstack-scimerror
- name: ScimGroup
  property_count: 4
  slug: contentstack-scimgroup
- name: ScimListResponse
  property_count: 5
  slug: contentstack-scimlistresponse
- name: ScimPatchOperation
  property_count: 3
  slug: contentstack-scimpatchoperation
- name: ScimPatchRequest
  property_count: 2
  slug: contentstack-scimpatchrequest
- name: ScimUser
  property_count: 6
  slug: contentstack-scimuser
- name: Contentstack Stack
  property_count: 12
  slug: contentstack-stack
- name: StackList
  property_count: 1
  slug: contentstack-stacklist
- name: SyncItem
  property_count: 4
  slug: contentstack-syncitem
- name: SyncResponse
  property_count: 6
  slug: contentstack-syncresponse
- name: TokenUsage
  property_count: 3
  slug: contentstack-tokenusage
- name: TrackEvent
  property_count: 3
  slug: contentstack-trackevent
- name: TrackEventsRequest
  property_count: 0
  slug: contentstack-trackeventsrequest
- name: UpdateEntryRequest
  property_count: 1
  slug: contentstack-updateentryrequest
- name: UpdateStackRequest
  property_count: 1
  slug: contentstack-updatestackrequest
- name: UpdateUserRequest
  property_count: 1
  slug: contentstack-updateuserrequest
- name: UploadUrlResponse
  property_count: 3
  slug: contentstack-uploadurlresponse
- name: UsageAnalyticsRequest
  property_count: 2
  slug: contentstack-usageanalyticsrequest
- name: User
  property_count: 6
  slug: contentstack-user
- name: UserAttributesRequest
  property_count: 0
  slug: contentstack-userattributesrequest
- name: Variable
  property_count: 5
  slug: contentstack-variable
- name: VariableList
  property_count: 1
  slug: contentstack-variablelist
- name: VoiceProfile
  property_count: 7
  slug: contentstack-voiceprofile
- name: VoiceProfileList
  property_count: 1
  slug: contentstack-voiceprofilelist
- name: Contentstack Webhook Payload
  property_count: 6
  slug: contentstack-webhook-payload
json_structures:
- name: Contentstack Structure
  property_count: 0
  slug: contentstack-structure
jsonld:
- class_count: 0
  name: Contentstack Context
  property_count: 13
  slug: contentstack-context
layout: provider
mcp_servers:
- description: Contentstack ships a first-party Model Context Protocol server, @contentstack/mcp, published to npm and run locally over stdio. It exposes 206 tools across ten selectable API groups. Contentstack addi
  name: Contentstack MCP Server
  slug: contentstack-mcp-server
modified: '2026-09-17'
name: Contentstack
nav: Providers
network: true
overview: 'Contentstack publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 35 APIs, including Analytics API, Accounts API, Assets API, and 32 more. Tagged areas include Headless CMS, Content Management, Content Delivery, Digital Experience, and Personalization.


  The Contentstack catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Contentstack''s developer surface includes authentication, CLI, changelog, documentation, API reference, pricing, support, and 47 more developer resources.'
plans:
- name: Contentstack Plans Pricing
  plan_count: 4
  slug: contentstack-plans-pricing
- name: Contentstack Price Estimates
  plan_count: 0
  slug: contentstack-price-estimates
random_paper: 17
rate_limits:
- limit_count: 4
  name: Contentstack Rate Limits
  slug: contentstack-rate-limits
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: Contentstack — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: contentstack-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Contentstack — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: contentstack-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Contentstack API Rules
  rule_count: 8
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 3
  slug: contentstack-rules
scopes:
- name: Contentstack Scopes
  scope_count: 105
  slug: contentstack-scopes
  summary_line: 105 scopes · authorization_code
score:
  band: exemplar
  composite: 74.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.79
      facet: regulatory
      mean: 15.1
      score: 40.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 71.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.44
  coverage:
    artifact_dirs: 47
    catalog_earned: 84.0
    catalog_earned_first_party: 24.0
    catalog_gap: 31.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 27.3
    contract_quality: 72.6
    developer_ergonomics: 64.5
    discoverability: 76.7
    operational_transparency: 78.6
  previous_composite: 74.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 33
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/contentstack/contentstack-2026-06-20T174935.png
security:
- kind: authentication
  name: Contentstack Authentication
  slug: contentstack-authentication
  summary_line: apiKey/http · 5 schemes
- kind: domain-security
  name: Contentstack Domain Security
  slug: contentstack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Contentstack Trust Center
  slug: contentstack-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 3
skills:
- name: contentstack-provision-users-with-scim
  slug: contentstack-provision-users-with-scim
  url: https://artifacts.apis.io/contentstack/skills/contentstack-provision-users-with-scim.md
- name: contentstack-publish-an-entry
  slug: contentstack-publish-an-entry
  url: https://artifacts.apis.io/contentstack/skills/contentstack-publish-an-entry.md
- name: contentstack-sync-a-content-cache
  slug: contentstack-sync-a-content-cache
  url: https://artifacts.apis.io/contentstack/skills/contentstack-sync-a-content-cache.md
slug: contentstack
tags:
- Headless CMS
- Content Management
- Content Delivery
- Digital Experience
- Personalization
- GraphQL
- MCP
- SCIM
- Composable Commerce
- AI Agents
- Webhook
- Image Delivery
website: https://contentstack.com
---
