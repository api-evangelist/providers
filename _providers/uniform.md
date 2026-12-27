---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Aggregates API from Uniform — 1 operation(s) for aggregates.
  name: Uniform Aggregates API
  phrasing_intents:
  - id: optionsApiV2Aggregate
    intent: Describe the aggregate endpoint
    question: What does the aggregate endpoint accept for CORS preflights?
  - id: getApiV2Aggregate
    intent: Get an aggregate definition
    question: How do I fetch the definition of an aggregate?
  - id: putApiV2Aggregate
    intent: Replace an aggregate definition
    question: How do I overwrite an aggregate's definition?
  - id: deleteApiV2Aggregate
    intent: Delete an aggregate
    question: How do I delete an aggregate?
  phrasing_ops: 4
  slug: uniform-aggregates-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The AI Agents API from Uniform — 2 operation(s) for ai agents.
  name: Uniform AI Agents API
  phrasing_intents:
  - id: getApiV1McpServers
    intent: List MCP server configurations
    question: Which MCP servers are configured for my project?
  - id: deleteApiV1McpServers
    intent: Delete an MCP server configuration
    question: How do I remove an MCP server configuration from a project?
  - id: putApiV1McpServers
    intent: Create or update MCP server configurations
    question: How do I add or replace MCP server configurations for a project?
  - id: optionsApiV1McpServers
    intent: Describe the MCP servers endpoint
    question: What does the MCP servers endpoint accept for CORS preflights?
  - id: getApiV1Skills
    intent: List agent skills
    question: What agent skills are available in my project?
  - id: deleteApiV1Skills
    intent: Delete an agent skill
    question: How do I remove an agent skill from a project?
  - id: putApiV1Skills
    intent: Create or update an agent skill
    question: How do I add a new agent skill to a project?
  - id: optionsApiV1Skills
    intent: Describe the agent skills endpoint
    question: What does the agent skills endpoint accept for CORS preflights?
  phrasing_ops: 8
  slug: uniform-ai-agents-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Assets API from Uniform — 1 operation(s) for assets.
  name: Uniform Assets API
  phrasing_intents:
  - id: optionsApiV1Assets
    intent: Check CORS for the assets endpoint
    question: Does the assets endpoint accept cross-origin requests?
  - id: getApiV1Assets
    intent: List a project's assets
    question: What images and files are in my Uniform project?
  - id: putApiV1Assets
    intent: Create or update project assets
    question: How do I upload a new image into a project?
  - id: deleteApiV1Assets
    intent: Delete or unpublish an asset
    question: How do I unpublish an image from a project release?
  phrasing_ops: 4
  slug: uniform-assets-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Authentication API from Uniform — 1 operation(s) for authentication.
  name: Uniform Authentication API
  phrasing_intents:
  - id: postApiV1Token
    intent: Exchange credentials for delegation tokens
    question: How do I get an access token for my integration?
  - id: optionsApiV1Token
    intent: Handle CORS preflight for token requests
    question: What does the token endpoint accept for CORS preflight?
  phrasing_ops: 2
  slug: uniform-authentication-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Categories API from Uniform — 1 operation(s) for categories.
  name: Uniform Categories API
  phrasing_intents:
  - id: getApiV1Categories
    intent: List API categories
    question: Which API categories are defined for my project?
  - id: putApiV1Categories
    intent: Replace API categories
    question: How do I overwrite all API categories at once?
  - id: deleteApiV1Categories
    intent: Delete an API category
    question: How do I remove one API category from a project?
  phrasing_ops: 3
  slug: uniform-categories-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Component Definitions API from Uniform — 1 operation(s) for component definitions.
  name: Uniform Component Definitions API
  phrasing_intents:
  - id: optionsApiV1CanvasDefinitions
    intent: Check CORS preflight for component definitions
    question: What CORS preflight does the component definitions endpoint accept?
  - id: getApiV1CanvasDefinitions
    intent: List a project's canvas component definitions
    question: What component types can I place on a composition in my project?
  - id: putApiV1CanvasDefinitions
    intent: Create or update a canvas component definition
    question: How do I add a new component type to a composition?
  - id: deleteApiV1CanvasDefinitions
    intent: Delete a canvas component definition
    question: How do I remove a component type from a composition?
  phrasing_ops: 4
  slug: uniform-component-definitions-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Compositions & Component/Composition Patterns API from Uniform — 2 operation(s) for compositions & component/composition patterns.
  name: Uniform Compositions & Component/Composition Patterns API
  phrasing_intents:
  - id: getApiV1CanvasHistory
    intent: Get a composition's edit history
    question: How do I see the edit history of a composition?
  - id: optionsApiV1Canvas
    intent: Describe the composition endpoint
    question: What does the composition endpoint accept for CORS preflight?
  - id: getApiV1Canvas
    intent: Get a composition or list of compositions
    question: How do I fetch a single composition by its ID?
  - id: putApiV1Canvas
    intent: Create or replace a composition
    question: How do I create a new composition in a project?
  - id: deleteApiV1Canvas
    intent: Delete or unpublish a composition
    question: How do I delete a composition?
  phrasing_ops: 5
  slug: uniform-compositions-component-composition-patterns-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Content Types API from Uniform — 1 operation(s) for content types.
  name: Uniform Content Types API
  phrasing_intents:
  - id: optionsApiV1ContentTypes
    intent: Show allowed CORS preflight content types
    question: What content types does the Uniform API accept for CORS preflight?
  - id: getApiV1ContentTypes
    intent: List a project's content types
    question: What content types are defined in my Uniform project?
  - id: putApiV1ContentTypes
    intent: Create or update a content type
    question: How do I define a new content type for a project?
  - id: deleteApiV1ContentTypes
    intent: Delete a content type
    question: How do I remove a content type from a project?
  phrasing_ops: 4
  slug: uniform-content-types-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Data Sources API from Uniform — 2 operation(s) for data sources.
  name: Uniform Data Sources API
  phrasing_intents:
  - id: getApiV1DataSource
    intent: Get one data source
    question: How do I look up a single data source by id?
  - id: putApiV1DataSource
    intent: Replace an API data source
    question: How do I swap out the API data source for a project?
  - id: deleteApiV1DataSource
    intent: Delete a data source
    question: How do I remove a data source from a project?
  - id: getApiV1DataSources
    intent: List a project's data sources
    question: Which data sources exist in my project?
  phrasing_ops: 4
  slug: uniform-data-sources-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Data Types API from Uniform — 1 operation(s) for data types.
  name: Uniform Data Types API
  phrasing_intents:
  - id: getApiV1DataTypes
    intent: List data types in a project
    question: Which data types are defined in my project?
  - id: putApiV1DataTypes
    intent: Replace a project's data types
    question: How do I overwrite all data types in a project?
  - id: deleteApiV1DataTypes
    intent: Delete a data type from a project
    question: How do I delete a data type from a project?
  phrasing_ops: 3
  slug: uniform-data-types-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Dimensions API from Uniform — 1 operation(s) for dimensions.
  name: Uniform Dimensions API
  phrasing_intents:
  - id: optionsApiV2Dimension
    intent: Describe the dimensions endpoint
    question: What does the preflight response for the dimensions endpoint return?
  - id: getApiV2Dimension
    intent: List a project's dimensions
    question: What dimensions are defined for a Uniform project?
  phrasing_ops: 2
  slug: uniform-dimensions-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Enrichments API from Uniform — 2 operation(s) for enrichments.
  name: Uniform Enrichments API
  phrasing_intents:
  - id: optionsApiV1EnrichmentValues
    intent: Check CORS for enrichment values
    question: What does the preflight for enrichment values allow?
  - id: putApiV1EnrichmentValues
    intent: Replace an enrichment value
    question: How do I overwrite a single enrichment value for a project?
  - id: deleteApiV1EnrichmentValues
    intent: Delete an enrichment value
    question: How do I remove one enrichment value from a project?
  - id: optionsApiV1Enrichments
    intent: Check CORS for enrichments
    question: What does the preflight for enrichments allow?
  - id: getApiV1Enrichments
    intent: List enrichments for a project
    question: Which enrichments are configured for a project?
  - id: putApiV1Enrichments
    intent: Replace enrichments for a project
    question: How do I overwrite all enrichments for a project?
  - id: deleteApiV1Enrichments
    intent: Delete enrichments for a project
    question: How do I remove an enrichment from a project?
  phrasing_ops: 7
  slug: uniform-enrichments-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Entries & Entry Patterns API from Uniform — 2 operation(s) for entries & entry patterns.
  name: Uniform Entries & Entry Patterns API
  phrasing_intents:
  - id: getApiV1EntriesHistory
    intent: Get the history of an entry
    question: How do I see the edit history of an entry?
  - id: optionsApiV1Entries
    intent: Describe the entries endpoint
    question: What does the entries endpoint accept for CORS preflight?
  - id: getApiV1Entries
    intent: Get entries by slug or keyword
    question: How do I fetch an entry by its slug?
  - id: putApiV1Entries
    intent: Create or update an entry
    question: How do I create a new entry in a project?
  - id: deleteApiV1Entries
    intent: Delete or unpublish an entry
    question: How do I unpublish an entry?
  phrasing_ops: 5
  slug: uniform-entries-entry-patterns-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Favorites API from Uniform — 1 operation(s) for favorites.
  name: Uniform Favorites API
  phrasing_intents:
  - id: getApiV1Favorites
    intent: List my favorites
    question: Which entities have I favorited in a project?
  - id: deleteApiV1Favorites
    intent: Remove a favorite
    question: How do I unfavorite an app or page?
  - id: putApiV1Favorites
    intent: Favorite an entity
    question: How do I favorite an app or page?
  - id: optionsApiV1Favorites
    intent: Describe the favorites endpoint
    question: What does the favorites endpoint accept for CORS preflight?
  phrasing_ops: 4
  slug: uniform-favorites-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Files API from Uniform — 1 operation(s) for files.
  name: Uniform Files API
  phrasing_intents:
  - id: getApiV1Files
    intent: Get a file by ID or URL
    question: How do I fetch a file by its Uniform ID?
  - id: deleteApiV1Files
    intent: Delete a file
    question: How do I delete a file?
  - id: postApiV1Files
    intent: Create a file
    question: How do I upload a new file?
  - id: patchApiV1Files
    intent: Replace a file while keeping its URL
    question: How do I swap a file without changing its URL?
  phrasing_ops: 4
  slug: uniform-files-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Insights API from Uniform — 3 operation(s) for insights.
  name: Uniform Insights API
  phrasing_intents:
  - id: getApiV1InsightsConnections
    intent: List API insights connections
    question: Which API insights connections exist for a project?
  - id: deleteApiV1InsightsConnections
    intent: Delete an API insights connection
    question: How do I remove an API insights connection?
  - id: putApiV1InsightsConnections
    intent: Create an API insights connection
    question: How do I connect an API host to insights for a project?
  - id: getApiV1Insights
    intent: Get API insights for a project
    question: What are the API insights for a project?
  - id: getApiV2Insights
    intent: Get session insights for a project
    question: How do I get session-level insights for a project?
  phrasing_ops: 5
  slug: uniform-insights-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Integrations API from Uniform — 5 operation(s) for integrations.
  name: Uniform Integrations API
  phrasing_intents:
  - id: deleteApiV1IntegrationCredentials
    intent: Revoke an integration's app secret
    question: How do I revoke an integration's app secret?
  - id: postApiV1IntegrationCredentials
    intent: Mint or rotate an integration's app secret
    question: How do I get a fresh app secret for an integration?
  - id: optionsApiV1IntegrationCredentials
    intent: CORS preflight for integration credentials
    question: What does the preflight for integration credentials return?
  - id: getApiV1IntegrationDefinitions
    intent: List integrations available to a team
    question: Which integrations can my team use?
  - id: deleteApiV1IntegrationDefinitions
    intent: Delete a Mesh app definition
    question: How do I remove a Mesh app definition from my team?
  - id: putApiV1IntegrationDefinitions
    intent: Create or update a Mesh app definition
    question: How do I register a new Mesh app definition on my team?
  - id: optionsApiV1IntegrationDefinitions
    intent: CORS preflight for integration definitions
    question: What does the preflight for integration definitions return?
  - id: getApiV1IntegrationEdgehancers
    intent: List custom edgehancers for a project
    question: Which custom edgehancers are attached to my project?
  phrasing_ops: 19
  slug: uniform-integrations-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Labels API from Uniform — 1 operation(s) for labels.
  name: Uniform Labels API
  phrasing_intents:
  - id: getApiV1Labels
    intent: List labels in a project
    question: What labels exist in my Uniform project?
  - id: deleteApiV1Labels
    intent: Delete a label
    question: How do I delete a label from a project?
  - id: putApiV1Labels
    intent: Create or update a label
    question: How do I create a new label in a project?
  - id: optionsApiV1Labels
    intent: Check CORS preflight for labels
    question: What does the labels endpoint allow for CORS preflight?
  phrasing_ops: 4
  slug: uniform-labels-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Locales API from Uniform — 1 operation(s) for locales.
  name: Uniform Locales API
  phrasing_intents:
  - id: getApiV1Locales
    intent: List a project's locales
    question: Which locales are configured for my project?
  - id: putApiV1Locales
    intent: Replace a project's locales
    question: How do I overwrite all locales in a project?
  - id: deleteApiV1Locales
    intent: Delete a locale from a project
    question: How do I remove a locale from a project?
  phrasing_ops: 3
  slug: uniform-locales-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Manifest API from Uniform — 1 operation(s) for manifest.
  name: Uniform Manifest API
  phrasing_intents:
  - id: optionsApiV2Manifest
    intent: Describe the optimization manifest endpoint
    question: What does the optimization manifest endpoint accept?
  - id: getApiV2Manifest
    intent: Get the optimization manifest for a project
    question: What optimization manifest is published for my project?
  phrasing_ops: 2
  slug: uniform-manifest-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Members API from Uniform — 3 operation(s) for members.
  name: Uniform Members API
  phrasing_intents:
  - id: getApiV1Invitations
    intent: List pending team invitations
    question: Who is still waiting on a team invitation?
  - id: deleteApiV1Invitations
    intent: Revoke a pending team invitation
    question: How do I cancel an invitation I sent to someone?
  - id: getApiV1Members
    intent: List team members and their roles
    question: Which members belong to my team and what roles do they have?
  - id: deleteApiV1Members
    intent: Remove a team member or API key
    question: How do I remove a team member or API key?
  - id: postApiV1Members
    intent: Invite a new member to a team
    question: How do I invite a colleague to my team by email?
  - id: putApiV1Members
    intent: Create or replace API keys for projects
    question: How do I create API keys for a Uniform account?
  - id: patchApiV1Members
    intent: Update an existing team member's permissions
    question: How do I change an existing team member's project permissions?
  - id: optionsApiV1Members
    intent: Describe the team members endpoint
    question: What does the preflight response for team members look like?
  phrasing_ops: 10
  slug: uniform-members-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Notifications API from Uniform — 1 operation(s) for notifications.
  name: Uniform Notifications API
  phrasing_intents:
  - id: getApiV1Notifications
    intent: List project notifications
    question: What notifications are waiting for me in a project?
  - id: patchApiV1Notifications
    intent: Mark a notification as read
    question: How do I mark a notification as read?
  phrasing_ops: 2
  slug: uniform-notifications-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Policies API from Uniform — 1 operation(s) for policies.
  name: Uniform Policies API
  phrasing_intents:
  - id: getApiV1PolicyDocuments
    intent: Read a project's API policy documents
    question: Where are the API policy documents for a project stored?
  - id: putApiV1PolicyDocuments
    intent: Replace a project's API policy documents
    question: How do I upload new API policy documents for a project?
  phrasing_ops: 2
  slug: uniform-policies-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Preview Settings API from Uniform — 2 operation(s) for preview settings.
  name: Uniform Preview Settings API
  phrasing_intents:
  - id: getApiV1PreviewUrls
    intent: List preview URLs for a project
    question: Which preview URLs are configured for my project?
  - id: deleteApiV1PreviewUrls
    intent: Delete a preview URL
    question: How do I remove a preview URL from my project?
  - id: putApiV1PreviewUrls
    intent: Add or update a preview URL
    question: How do I add a preview URL for my project?
  - id: getApiV1PreviewViewports
    intent: List preview viewports for a project
    question: What device viewports are configured for preview?
  - id: deleteApiV1PreviewViewports
    intent: Delete a preview viewport
    question: How do I remove a viewport from preview?
  - id: putApiV1PreviewViewports
    intent: Add or update a preview viewport
    question: How do I add a device size for preview?
  phrasing_ops: 6
  slug: uniform-preview-settings-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Project Map API from Uniform — 2 operation(s) for project map.
  name: Uniform Project Map API
  phrasing_intents:
  - id: optionsApiV1ProjectMapNodes
    intent: Check CORS for project map nodes
    question: What does the preflight response for project map nodes say about CORS?
  - id: getApiV1ProjectMapNodes
    intent: Get nodes in a project map
    question: How do I fetch the nodes of a project map by path?
  - id: putApiV1ProjectMapNodes
    intent: Insert or update project map nodes
    question: How do I add or update nodes in a project map?
  - id: deleteApiV1ProjectMapNodes
    intent: Delete a project map node
    question: How do I remove a single node from a project map?
  - id: optionsApiV1ProjectMap
    intent: Describe the project map API
    question: What does the v1 project map endpoint accept?
  - id: getApiV1ProjectMap
    intent: List or get a project map
    question: Which project maps exist for a project?
  - id: putApiV1ProjectMap
    intent: Replace a project map
    question: How do I replace the whole project map for a project?
  - id: deleteApiV1ProjectMap
    intent: Delete a project map
    question: How do I delete a project map?
  phrasing_ops: 8
  slug: uniform-project-map-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Projects API from Uniform — 2 operation(s) for projects.
  name: Uniform Projects API
  phrasing_intents:
  - id: getApiV1Project
    intent: Get a project
    question: What guidance and search index status does a project have?
  - id: postApiV1Project
    intent: Create a project
    question: How do I create a new project for an organization?
  - id: putApiV1Project
    intent: Replace a project
    question: How do I overwrite a project's settings in one request?
  - id: patchApiV1Project
    intent: Update a project
    question: How do I rename a project?
  - id: deleteApiV1Project
    intent: Delete a project
    question: How do I permanently delete a project?
  - id: getApiV1Projects
    intent: List projects grouped by team
    question: Which projects belong to each team?
  phrasing_ops: 6
  slug: uniform-projects-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Prompts API from Uniform — 1 operation(s) for prompts.
  name: Uniform Prompts API
  phrasing_intents:
  - id: getApiV1Prompts
    intent: Get an AI prompt
    question: How do I fetch one AI prompt by its ID?
  - id: putApiV1Prompts
    intent: Replace the enterprise AI prompt definition
    question: How do I set the AI prompt Uniform uses for an enterprise?
  - id: deleteApiV1Prompts
    intent: Delete an AI prompt
    question: How do I delete an AI prompt from a project?
  phrasing_ops: 3
  slug: uniform-prompts-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Quirks API from Uniform — 1 operation(s) for quirks.
  name: Uniform Quirks API
  phrasing_intents:
  - id: optionsApiV2Quirk
    intent: Describe the quirk endpoint for CORS
    question: Which CORS preflight response does the quirk endpoint return?
  - id: getApiV2Quirk
    intent: Get a project's quirk definitions
    question: What quirks are defined for a Uniform project?
  - id: putApiV2Quirk
    intent: Replace a project's quirk definition
    question: How do I overwrite a quirk definition in a project?
  - id: deleteApiV2Quirk
    intent: Delete a quirk definition from a project
    question: How do I remove a quirk definition from a project?
  phrasing_ops: 4
  slug: uniform-quirks-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Redirects API from Uniform — 1 operation(s) for redirects.
  name: Uniform Redirects API
  phrasing_intents:
  - id: optionsApiV1Redirect
    intent: Check CORS preflight for redirects
    question: What does the preflight response say for the redirects endpoint?
  - id: getApiV1Redirect
    intent: List redirects for a project
    question: Which redirects are set up in my Uniform project?
  - id: putApiV1Redirect
    intent: Create or replace a redirect
    question: How do I add a new redirect to a project?
  - id: deleteApiV1Redirect
    intent: Delete a redirect
    question: How do I remove a redirect from a project?
  phrasing_ops: 4
  slug: uniform-redirects-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Relationships API from Uniform — 1 operation(s) for relationships.
  name: Uniform Relationships API
  phrasing_intents:
  - id: getApiV1Relationships
    intent: Get relationships for entities
    question: How do I see what a list of entities is related to?
  phrasing_ops: 1
  slug: uniform-relationships-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Releases API from Uniform — 3 operation(s) for releases.
  name: Uniform Releases API
  phrasing_intents:
  - id: getApiV1EntityReleases
    intent: List an entity across all releases
    question: How do I see every version of one composition across all releases?
  - id: getApiV1ReleaseContents
    intent: List the changes in a release
    question: What was added, moved or deleted in a release?
  - id: deleteApiV1ReleaseContents
    intent: Delete a change from a release
    question: How do I remove a deleted entry from a release?
  - id: getApiV1Releases
    intent: List a project's releases
    question: Which releases exist in my project?
  - id: putApiV1Releases
    intent: Create or update a release
    question: How do I create a new release for my project?
  - id: patchApiV1Releases
    intent: Ready or un-ready a release
    question: How do I mark a scheduled release as ready to launch?
  - id: deleteApiV1Releases
    intent: Delete a release
    question: How do I delete a release from a project?
  phrasing_ops: 7
  slug: uniform-releases-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Roles API from Uniform — 1 operation(s) for roles.
  name: Uniform Roles API
  phrasing_intents:
  - id: getApiV1Roles
    intent: List a team's roles
    question: Which roles exist on my team?
  - id: deleteApiV1Roles
    intent: Delete a role
    question: How do I delete a role from Uniform?
  - id: putApiV1Roles
    intent: Create a new role
    question: How do I create a new role with its own policies?
  - id: patchApiV1Roles
    intent: Update an existing role
    question: How do I rename or change the policies of an existing role?
  phrasing_ops: 4
  slug: uniform-roles-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Routes API from Uniform — 1 operation(s) for routes.
  name: Uniform Routes API
  phrasing_intents:
  - id: optionsApiV1Route
    intent: Describe the route endpoint for CORS preflights
    question: What does the preflight response for the route endpoint say?
  - id: getApiV1Route
    intent: Resolve a path to a redirect, composition or not found
    question: How do I find out what a Uniform route returns for a given path?
  phrasing_ops: 2
  slug: uniform-routes-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Security API from Uniform — 1 operation(s) for security.
  name: Uniform Security API
  phrasing_intents:
  - id: getApiV1SecurityAuditLog
    intent: List team security audit events
    question: Who created or deleted API tokens in my team?
  phrasing_ops: 1
  slug: uniform-security-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Signals API from Uniform — 1 operation(s) for signals.
  name: Uniform Signals API
  phrasing_intents:
  - id: optionsApiV2Signal
    intent: Describe the signals endpoint
    question: What does the preflight response for the signals endpoint return?
  - id: getApiV2Signal
    intent: Get a project's signals
    question: How do I fetch the signals for one project?
  - id: putApiV2Signal
    intent: Replace a project signal
    question: How do I overwrite a signal in a project?
  - id: deleteApiV2Signal
    intent: Delete a project signal
    question: How do I delete a signal from a project?
  phrasing_ops: 4
  slug: uniform-signals-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Teams API from Uniform — 1 operation(s) for teams.
  name: Uniform Teams API
  phrasing_intents:
  - id: deleteApiV1Team
    intent: Delete a team
    question: How do I delete a team?
  - id: postApiV1Team
    intent: Create a team
    question: How do I create a new team?
  - id: patchApiV1Team
    intent: Rename a team or change its LLM config
    question: How do I rename a team?
  phrasing_ops: 3
  slug: uniform-teams-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Tests API from Uniform — 1 operation(s) for tests.
  name: Uniform Tests API
  phrasing_intents:
  - id: optionsApiV2Test
    intent: Describe the A/B test endpoint
    question: What does the A/B test endpoint accept for CORS preflights?
  - id: getApiV2Test
    intent: Get A/B test definitions
    question: What A/B tests are defined for a project?
  - id: putApiV2Test
    intent: Replace an A/B test definition
    question: How do I update an A/B test definition?
  - id: deleteApiV2Test
    intent: Delete an A/B test
    question: How do I delete an A/B test?
  phrasing_ops: 4
  slug: uniform-tests-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The UTM Mapper API from Uniform — 1 operation(s) for utm mapper.
  name: Uniform UTM Mapper API
  phrasing_intents:
  - id: optionsApiV1UtmMapperLinkConfiguration
    intent: Describe the UTM mapper link configuration endpoint
    question: What CORS preflight response does the UTM mapper link configuration endpoint return?
  - id: getApiV1UtmMapperLinkConfiguration
    intent: Get the UTM mapper link configuration
    question: What UTM mapping rules are configured for my project?
  phrasing_ops: 2
  slug: uniform-utm-mapper-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Vercel API from Uniform — 1 operation(s) for vercel.
  name: Uniform Vercel API
  phrasing_intents:
  - id: getApiV1VercelPatch
    intent: Read a Vercel parameter value
    question: What is the current value of a Vercel parameter in a composition?
  - id: postApiV1VercelPatch
    intent: Set a Vercel parameter value
    question: How do I change a parameter value on a Vercel component?
  phrasing_ops: 2
  slug: uniform-vercel-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Webhooks API from Uniform — 1 operation(s) for webhooks.
  name: Uniform Webhooks API
  phrasing_intents:
  - id: getApiV1SvixDashboard
    intent: Open the webhook dashboard for a project
    question: How do I open the webhook dashboard for a project?
  phrasing_ops: 1
  slug: uniform-webhooks-api
- baseURL: https://uniform.app
  baseurl_source: declared
  description: The Workflows API from Uniform — 1 operation(s) for workflows.
  name: Uniform Workflows API
  phrasing_intents:
  - id: getApiV1Workflows
    intent: List workflows in a project
    question: Which workflows are defined in my project?
  - id: putApiV1Workflows
    intent: Create or replace a workflow
    question: How do I define a workflow for my project?
  - id: deleteApiV1Workflows
    intent: Delete a workflow
    question: How do I delete a workflow from a project?
  phrasing_ops: 3
  slug: uniform-workflows-api
artifact_total: 93
asyncapis:
- description: ''
  name: Uniform Webhooks
  slug: uniform-webhooks
collections:
- collection_type: open
  name: Uniform Platform Aggregates API
  slug: open-uniform-aggregates-api
- collection_type: open
  name: Uniform Platform Aggregates AI Agents API
  slug: open-uniform-ai-agents-api
- collection_type: open
  name: Uniform Platform Aggregates Assets API
  slug: open-uniform-assets-api
- collection_type: open
  name: Uniform Platform Aggregates Authentication API
  slug: open-uniform-authentication-api
- collection_type: open
  name: Uniform Platform Aggregates Categories API
  slug: open-uniform-categories-api
- collection_type: open
  name: Uniform Platform Aggregates Component Definitions API
  slug: open-uniform-component-definitions-api
- collection_type: open
  name: Uniform Platform Aggregates Compositions & Component/Composition Patterns API
  slug: open-uniform-compositions-component-composition-patterns-api
- collection_type: open
  name: Uniform Platform Aggregates Content Types API
  slug: open-uniform-content-types-api
- collection_type: open
  name: Uniform Platform Aggregates Data Sources API
  slug: open-uniform-data-sources-api
- collection_type: open
  name: Uniform Platform Aggregates Data Types API
  slug: open-uniform-data-types-api
- collection_type: open
  name: Uniform Platform Aggregates Dimensions API
  slug: open-uniform-dimensions-api
- collection_type: open
  name: Uniform Platform Aggregates Enrichments API
  slug: open-uniform-enrichments-api
- collection_type: open
  name: Uniform Platform Aggregates Entries & Entry Patterns API
  slug: open-uniform-entries-entry-patterns-api
- collection_type: open
  name: Uniform Platform Aggregates Favorites API
  slug: open-uniform-favorites-api
- collection_type: open
  name: Uniform Platform Aggregates Files API
  slug: open-uniform-files-api
- collection_type: open
  name: Uniform Platform Aggregates Insights API
  slug: open-uniform-insights-api
- collection_type: open
  name: Uniform Platform Aggregates Integrations API
  slug: open-uniform-integrations-api
- collection_type: open
  name: Uniform Platform Aggregates Labels API
  slug: open-uniform-labels-api
- collection_type: open
  name: Uniform Platform Aggregates Locales API
  slug: open-uniform-locales-api
- collection_type: open
  name: Uniform Platform Aggregates Manifest API
  slug: open-uniform-manifest-api
- collection_type: open
  name: Uniform Platform Aggregates Members API
  slug: open-uniform-members-api
- collection_type: open
  name: Uniform Platform Aggregates Notifications API
  slug: open-uniform-notifications-api
- collection_type: open
  name: Uniform Platform Aggregates Policies API
  slug: open-uniform-policies-api
- collection_type: open
  name: Uniform Platform Aggregates Project Map API
  slug: open-uniform-project-map-api
- collection_type: open
  name: Uniform Platform Aggregates Projects API
  slug: open-uniform-projects-api
- collection_type: open
  name: Uniform Platform Aggregates Prompts API
  slug: open-uniform-prompts-api
- collection_type: open
  name: Uniform Platform Aggregates Quirks API
  slug: open-uniform-quirks-api
- collection_type: open
  name: Uniform Platform Aggregates Redirects API
  slug: open-uniform-redirects-api
- collection_type: open
  name: Uniform Platform Aggregates Relationships API
  slug: open-uniform-relationships-api
- collection_type: open
  name: Uniform Platform Aggregates Releases API
  slug: open-uniform-releases-api
- collection_type: open
  name: Uniform Platform Aggregates Roles API
  slug: open-uniform-roles-api
- collection_type: open
  name: Uniform Platform Aggregates Routes API
  slug: open-uniform-routes-api
- collection_type: open
  name: Uniform Platform Aggregates Security API
  slug: open-uniform-security-api
- collection_type: open
  name: Uniform Platform Aggregates Signals API
  slug: open-uniform-signals-api
- collection_type: open
  name: Uniform Platform Aggregates Teams API
  slug: open-uniform-teams-api
- collection_type: open
  name: Uniform Platform Aggregates Tests API
  slug: open-uniform-tests-api
- collection_type: open
  name: Uniform Platform Aggregates UTM Mapper API
  slug: open-uniform-utm-mapper-api
- collection_type: open
  name: Uniform Platform Aggregates Vercel API
  slug: open-uniform-vercel-api
- collection_type: open
  name: Uniform Platform Aggregates Webhooks API
  slug: open-uniform-webhooks-api
- collection_type: open
  name: Uniform Platform Aggregates Workflows API
  slug: open-uniform-workflows-api
common:
- group: commercial
  href: https://artifacts.apis.io/uniform/plans/uniform-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uniform-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/uniform/capabilities/uniform-capability-edges.yml
  title: Uniform Business Capability Map
  type: CapabilityMap
  url: capabilities/uniform-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/uniform/overlays/uniform-platform-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/uniform-platform-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://uniform.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.uniform.app/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.uniform.app/docs
- group: docs
  title: ''
  type: APIReference
  url: https://uniform.app/schemas/swagger.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.uniform.app/docs/get-started
- group: operate
  title: ''
  type: Support
  url: https://support.uniform.dev/
- group: company
  title: ''
  type: Blog
  url: https://www.uniform.dev/blogs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/uniformdev
- group: commercial
  title: ''
  type: Pricing
  url: https://www.uniform.dev/pricing
- group: start
  title: ''
  type: Login
  url: https://uniform.app/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.uniform.dev/msa
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.uniform.dev/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.uniform.dev/
- group: operate
  href: https://artifacts.apis.io/uniform/changelog/uniform-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/uniform-changelog.yml
- group: design
  href: https://artifacts.apis.io/uniform/lifecycle/uniform-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/uniform-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/uniform/authentication/uniform-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uniform-authentication.yml
- group: auth
  href: https://artifacts.apis.io/uniform/security/uniform-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uniform-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/uniform/security/uniform-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/uniform-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.uniform.dev/trust
- group: design
  href: https://artifacts.apis.io/uniform/conformance/uniform-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uniform-conformance.yml
- group: build
  href: https://artifacts.apis.io/uniform/packages/uniform-packages.yml
  title: ''
  type: Packages
  url: packages/uniform-packages.yml
- group: build
  href: https://artifacts.apis.io/uniform/packages/uniform-packages.yml
  title: ''
  type: SDKs
  url: packages/uniform-packages.yml
- group: build
  href: https://artifacts.apis.io/uniform/cli/uniform-cli.yml
  title: ''
  type: CLI
  url: cli/uniform-cli.yml
- group: agent
  href: https://artifacts.apis.io/uniform/mcp/uniform-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/uniform-mcp.yml
- group: agent
  href: https://artifacts.apis.io/uniform/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/uniform/llms/uniform-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uniform-llms.txt
- group: agent
  href: https://artifacts.apis.io/uniform/well-known/uniform-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uniform-well-known.yml
- group: design
  href: https://artifacts.apis.io/uniform/conventions/uniform-conventions.yml
  title: ''
  type: Conventions
  url: conventions/uniform-conventions.yml
- group: design
  href: https://artifacts.apis.io/uniform/errors/uniform-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/uniform-problem-types.yml
- group: design
  href: https://artifacts.apis.io/uniform/data-model/uniform-data-model.yml
  title: ''
  type: DataModel
  url: data-model/uniform-data-model.yml
- group: design
  href: https://artifacts.apis.io/uniform/asyncapi/uniform-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/uniform-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/uniform/terms/uniform-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/uniform-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/uniform/privacy/uniform-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/uniform-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/uniform/eligibility/uniform-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/uniform-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/uniformdev/agent-skills
created: '2026-07-17'
description: Uniform (Uniform Systems, Inc.) is a visual workspace and composable digital experience platform (DXP) that lets marketing and engineering teams compose content, commerce, and data from 70+ integrated sources — headless CMSes, commerce engines, DAMs, search, CDNs — into personalized, A/B-tested digital experiences without glue code. The Uniform Platform API (REST under /api/v1 and /api/v2 on uniform.app, with an EU data center at eu.uniform.app) manages compositions (Canvas), entries and content types, components, assets, releases, project maps, redirects, webhooks, integrations, roles and teams, and the classification/personalization surfaces (signals, quirks, tests, aggregates). Uniform ships 100+ npm packages under @uniformdev (framework SDKs for React, Next.js, Vue, Nuxt), a CLI, Svix-signed webhooks, an official hosted MCP server, and a published AI-rules library for LLM assistants. Recognized as a Visionary in the 2025 Gartner Magic Quadrant for Digital Experience Platforms;
  backed by Insight Partners.
finops:
- has_sources: true
  method: derived
  name: Uniform Finops
  primary_unit: subscription
  service_category: ''
  slug: uniform-finops
  template: false
image: https://img.uniform.global/p/1kLJoPtETHS1Jn1953sDkQ/gPgKkuoLSbSOJ2EzIojJWg-Uniform_OGimage.png
layout: provider
mcp_servers:
- description: 'Uniform publishes an official, hosted (remote HTTP) MCP server that lets any MCP client — Cursor, Claude Code, GitHub Copilot, Windsurf, Claude Desktop, v0.dev, n8n — manage a Uniform project: composi'
  name: Uniform MCP Server
  slug: uniform-mcp-yml
modified: '2026-07-21'
name: Uniform
nav: Providers
network: true
overview: 'Uniform publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 41 APIs, including Aggregates API, AI Agents API, Assets API, and 38 more. Tagged areas include Company, Digital Experience Platform, Content Management, Personalization, and A/B Testing.


  The Uniform catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Uniform''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, changelog, and 31 more developer resources.'
plans:
- name: Uniform Plans Pricing
  plan_count: 4
  slug: uniform-plans-pricing
- name: Uniform Price Estimates
  plan_count: 0
  slug: uniform-price-estimates
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Uniform API Rules
  rule_count: 49
  severity_counts:
    error: 36
    hint: 0
    info: 3
    warn: 10
  slug: uniform-rules
score:
  band: strong
  composite: 64.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 62.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.12
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 18.2
    contract_quality: 58.5
    developer_ergonomics: 73.8
    discoverability: 73.2
    operational_transparency: 38.1
  previous_composite: 64.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 41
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
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/uniform/uniform-2026-08-17T082601.png
security:
- kind: authentication
  name: Uniform Authentication
  slug: uniform-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Uniform Domain Security
  slug: uniform-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Uniform Trust Center
  slug: uniform-trust-center
  summary_line: SOC 2 Type II, GDPR
skill_count: 3
skills:
- name: Manage Uniform compositions
  slug: uniform-manage-compositions
  url: https://artifacts.apis.io/uniform/skills/uniform-manage-compositions.md
- name: Manage Uniform entries and content types
  slug: uniform-manage-entries
  url: https://artifacts.apis.io/uniform/skills/uniform-manage-entries.md
- name: Stage and ship changes with Uniform releases
  slug: uniform-manage-releases
  url: https://artifacts.apis.io/uniform/skills/uniform-manage-releases.md
slug: uniform
tags:
- Company
- Digital Experience Platform
- Content Management
- Personalization
- A/B Testing
- Composable
- Headless CMS
- AI Agents
- Webhook
website: https://uniform.dev/
---
