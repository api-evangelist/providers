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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Backstage Agentic Access
  operation_count: 67
  slug: backstage-agentic-access
  summary_line: 67 operations · 24 acting
api_count: 13
apis:
- baseURL: https://{backstageHost}/api/scaffolder
  baseurl_source: declared
  description: Endpoints for listing available scaffolder actions.
  name: Backstage Actions API
  phrasing_intents:
  - id: ListActions
    intent: List all installed actions
    question: Which actions are installed in my Backstage instance?
  phrasing_ops: 1
  slug: backstage-actions-api
- baseURL: https://{backstageHost}/api/auth
  baseurl_source: declared
  description: The Authentication API from Backstage — 4 operation(s) for authentication.
  name: Backstage Authentication API
  phrasing_intents:
  - id: startProviderAuth
    intent: Start an OAuth login for a provider
    question: How do I kick off the GitHub login flow for my user?
  - id: handleProviderFrame
    intent: Handle the popup login callback
    question: What happens with the authorization code after the user logs in?
  - id: refreshProviderToken
    intent: Refresh a provider's access token
    question: How do I get a new access token when the old one expires?
  - id: logoutProvider
    intent: Log out from a provider
    question: How do I clear the session and revoke tokens for a provider?
  phrasing_ops: 4
  slug: backstage-authentication-api
- baseURL: https://{backstageHost}/api/permission
  baseurl_source: declared
  description: The Authorization API from Backstage — 2 operation(s) for authorization.
  name: Backstage Authorization API
  phrasing_intents:
  - id: authorize
    intent: Evaluate whether a user can perform an action
    question: Can I check whether a user has permission to perform an action?
  - id: applyConditions
    intent: Resolve conditional permission rules
    question: How do I resolve the conditions on a conditional permission decision?
  phrasing_ops: 2
  slug: backstage-authorization-api
- baseURL: https://{backstageHost}/api/techdocs
  baseurl_source: declared
  description: The Documentation API from Backstage — 2 operation(s) for documentation.
  name: Backstage Documentation API
  phrasing_intents:
  - id: getTechDocsIndex
    intent: Open the rendered TechDocs index page
    question: How do I open the rendered TechDocs index page for a component?
  - id: getTechDocsPage
    intent: Open a page or asset from TechDocs
    question: How do I open a specific page from a component's TechDocs?
  phrasing_ops: 2
  slug: backstage-documentation-api
- baseURL: https://{backstageHost}/api/catalog
  baseurl_source: declared
  description: Endpoints for managing catalog locations (entity sources).
  name: Backstage Locations API
  phrasing_intents:
  - id: CreateLocation
    intent: Register a new catalog location
    question: How do I register a new location pointing at a catalog file?
  - id: GetLocations
    intent: List catalog locations
    question: Which locations are registered in my Backstage catalog?
  - id: GetLocationsByQuery
    intent: Query catalog locations
    question: Can I search the catalog for locations matching a query?
  - id: GetLocation
    intent: Get a catalog location
    question: What type and target does a specific location have?
  - id: UpdateLocation
    intent: Change a location's type and target
    question: How do I point an existing location at a different catalog file?
  - id: DeleteLocation
    intent: Delete a catalog location
    question: How do I remove a location from the catalog?
  - id: getLocationByEntity
    intent: Find the location of an entity
    question: Which location registered a given component or API?
  - id: AnalyzeLocation
    intent: Validate a location before registering it
    question: Can I check a location definition for errors before registering it?
  phrasing_ops: 8
  slug: backstage-locations-api
- baseURL: https://{backstageHost}/api/techdocs
  baseurl_source: declared
  description: The Metadata API from Backstage — 2 operation(s) for metadata.
  name: Backstage Metadata API
  phrasing_intents:
  - id: getTechDocsMetadata
    intent: Get TechDocs metadata for an entity
    question: What site name and description does TechDocs use for an entity?
  - id: getEntityMetadata
    intent: Get entity metadata used for TechDocs
    question: Which annotations does TechDocs use to render an entity's docs?
  phrasing_ops: 2
  slug: backstage-metadata-api
- baseURL: https://{backstageHost}/api/search
  baseurl_source: declared
  description: The Search API from Backstage — 1 operation(s) for search.
  name: Backstage Search API
  phrasing_intents:
  - id: Query
    intent: Search catalog entities
    question: How do I search the Backstage catalog for a component by name?
  phrasing_ops: 1
  slug: backstage-search-api
- baseURL: https://{backstageHost}/api/techdocs
  baseurl_source: declared
  description: The Sync API from Backstage — 1 operation(s) for sync.
  name: Backstage Sync API
  phrasing_intents:
  - id: syncTechDocs
    intent: Trigger a TechDocs sync for an entity
    question: How do I force TechDocs to rebuild documentation for an entity?
  phrasing_ops: 1
  slug: backstage-sync-api
- baseURL: https://{backstageHost}/api/scaffolder
  baseurl_source: declared
  description: Endpoints for creating and managing scaffolder tasks.
  name: Backstage Tasks API
  phrasing_intents:
  - id: ListTasks
    intent: List scaffolding tasks
    question: Which scaffolding tasks have I created?
  - id: Scaffold
    intent: Scaffold a component from a template
    question: How do I generate a new component from a template?
  - id: GetTask
    intent: Get a scaffolding task
    question: What is the status of a scaffolding task?
  - id: CancelTask
    intent: Cancel a running scaffolding task
    question: How do I stop a scaffolding task that is still running?
  - id: Retry
    intent: Retry a failed scaffolding task
    question: Can I restart a scaffolding task from where it failed?
  - id: StreamLogsPolling
    intent: Poll a task's event stream
    question: Can I poll a scaffolding task's event stream for progress?
  - id: getTaskEventStream
    intent: Stream a task's progress events
    question: Can I get real-time progress updates for a scaffolding task?
  - id: getTaskLogs
    intent: Get a scaffolding task's logs
    question: Where can I read the log entries for a template execution?
  phrasing_ops: 9
  slug: backstage-tasks-api
- baseURL: https://{backstageHost}/api/scaffolder
  baseurl_source: declared
  description: Endpoints for template metadata and parameter schemas.
  name: Backstage Templates API
  phrasing_intents:
  - id: GetTemplateParameterSchema
    intent: Get a template's parameter schema
    question: What parameters does a scaffolding template expect?
  phrasing_ops: 1
  slug: backstage-templates-api
- baseURL: https://{backstageHost}/api/auth
  baseurl_source: declared
  description: The Token Verification API from Backstage — 1 operation(s) for token verification.
  name: Backstage Token Verification API
  phrasing_intents:
  - id: getJwks
    intent: Get the JWKS for verifying Backstage tokens
    question: Where do I get the public keys to verify a Backstage token?
  phrasing_ops: 1
  slug: backstage-token-verification-api
- baseURL: https://{backstageHost}/api/events
  baseurl_source: declared
  description: The Autocomplete API from Backstage — 1 operation(s) for autocomplete.
  name: Backstage Autocomplete API
  phrasing_intents:
  - id: Autocomplete
    intent: Autocomplete a scaffold template
    question: How do I suggest scaffold templates for a given provider?
  phrasing_ops: 1
  slug: backstage-autocomplete-api
- baseURL: https://{backstageHost}/api/events
  baseurl_source: declared
  description: The Bus API from Backstage — 3 operation(s) for bus.
  name: Backstage Bus API
  phrasing_intents:
  - id: PostEvent
    intent: Publish a new event
    question: How do I publish a new event to the Backstage event bus?
  - id: PutSubscription
    intent: Subscribe to topics
    question: How do I subscribe a component to topics on the event bus?
  - id: GetSubscriptionEvents
    intent: Get new events for a subscription
    question: What new events have arrived for my subscription?
  phrasing_ops: 3
  slug: backstage-bus-api
- baseURL: https://{backstageHost}/api/events
  baseurl_source: declared
  description: The Dry Run API from Backstage — 1 operation(s) for dry run.
  name: Backstage Dry Run API
  phrasing_intents:
  - id: DryRun
    intent: Preview a template run without creating anything
    question: Can I preview what a template would create before running it?
  phrasing_ops: 1
  slug: backstage-dry-run-api
- baseURL: https://{backstageHost}/api/events
  baseurl_source: declared
  description: The Entity API from Backstage — 9 operation(s) for entity.
  name: Backstage Entity API
  phrasing_intents:
  - id: RefreshEntity
    intent: Refresh a catalog entity
    question: How do I force a catalog entity to reload its data?
  - id: GetEntities
    intent: List catalog entities
    question: Which entities are in my Backstage catalog?
  - id: GetEntityByUid
    intent: Get a catalog entity by UID
    question: How do I look up one entity by its UID?
  - id: DeleteEntityByUid
    intent: Delete a catalog entity
    question: How do I remove an entity from the catalog?
  - id: GetEntityByName
    intent: Get a catalog entity by kind, namespace and name
    question: How do I fetch a catalog entity by its kind, namespace and name?
  - id: GetEntityAncestryByName
    intent: Get an entity's ancestry
    question: How do I see the parent entities of an entity?
  - id: GetEntitiesByRefs
    intent: Get several catalog entities by reference
    question: How do I fetch multiple entities at once by reference?
  - id: GetEntitiesByQuery
    intent: Search catalog entities
    question: How do I search the catalog for entities matching a text term?
  phrasing_ops: 12
  slug: backstage-entity-api
- baseURL: https://{backstageHost}/api/events
  baseurl_source: declared
  description: The Notifications API from Backstage — 5 operation(s) for notifications.
  name: Backstage Notifications API
  phrasing_intents:
  - id: ListNotificationsLegacy
    intent: List notifications (legacy)
    question: Is there an older list-notifications endpoint that takes a read filter?
  - id: CreateNotificationsLegacy
    intent: Send a notification (legacy)
    question: Can I still send notifications through the legacy create endpoint?
  - id: ListNotifications
    intent: List my notifications
    question: Which notifications have I received?
  - id: CreateNotifications
    intent: Send a notification to recipients
    question: How do I send a notification to several recipients?
  - id: UpdateNotifications
    intent: Mark notifications read, unread or saved
    question: Can I mark several notifications as read at once?
  - id: GetNotificationLegacy
    intent: Get a notification (legacy)
    question: Is there a legacy endpoint for fetching one notification by id?
  - id: GetNotification
    intent: Get one notification
    question: How do I read a single notification by id?
  phrasing_ops: 7
  slug: backstage-notifications-api
- baseURL: https://{backstageHost}/api/events
  baseurl_source: declared
  description: List of endpoints per provider
  name: Backstage Provider API
  phrasing_intents:
  - id: getStart
    intent: Start the OAuth login flow
    question: How do I send a user to the OAuth consent popup for a Backstage provider?
  - id: getFrameHandler
    intent: Complete the OAuth login from the popup
    question: What happens to the authorization code returned from the OAuth popup?
  - id: getRefresh
    intent: Refresh expired access tokens
    question: Can I renew a session's access token before it expires?
  - id: postLogout
    intent: Log out of the current auth provider
    question: How do I sign a user out of their current auth provider session?
  phrasing_ops: 4
  slug: backstage-provider-api
- baseURL: https://{backstageHost}/api/events
  baseurl_source: declared
  description: The Remotes API from Backstage — 1 operation(s) for remotes.
  name: Backstage Remotes API
  phrasing_intents:
  - id: GetRemotes
    intent: List Module Federation remotes
    question: Which Module Federation remotes are defined for my Backstage instance?
  phrasing_ops: 1
  slug: backstage-remotes-api
- baseURL: https://{backstageHost}/api/events
  baseurl_source: declared
  description: The Settings API from Backstage — 1 operation(s) for settings.
  name: Backstage Settings API
  phrasing_intents:
  - id: GetSettings
    intent: Get my notification settings
    question: Which notification channels am I currently subscribed to?
  - id: UpdateSettings
    intent: Update my notification settings
    question: How do I turn off email notifications?
  phrasing_ops: 2
  slug: backstage-settings-api
- baseURL: https://{backstageHost}/api/events
  baseurl_source: declared
  description: The Status API from Backstage — 1 operation(s) for status.
  name: Backstage Status API
  phrasing_intents:
  - id: GetStatus
    intent: Get my unread and read notification counts
    question: How many unread notifications do I have in Backstage?
  phrasing_ops: 1
  slug: backstage-status-api
- baseURL: https://{backstageHost}/api/events
  baseurl_source: declared
  description: The Templating Extensions API from Backstage — 1 operation(s) for templating extensions.
  name: Backstage Templating Extensions API
  phrasing_intents:
  - id: ListTemplatingExtensions
    intent: List templating extensions
    question: Which templating extensions are available for scaffolding?
  phrasing_ops: 1
  slug: backstage-templating-extensions-api
- baseURL: https://{backstageHost}/api/events
  baseurl_source: declared
  description: The Topics API from Backstage — 1 operation(s) for topics.
  name: Backstage Topics API
  phrasing_intents:
  - id: GetTopics
    intent: List notification topics
    question: Which notification topics have I received?
  phrasing_ops: 1
  slug: backstage-topics-api
- baseURL: https://{backstageHost}/api/events
  baseurl_source: declared
  description: The Update API from Backstage — 1 operation(s) for update.
  name: Backstage Update API
  phrasing_intents:
  - id: UpdateNotificationsLegacy
    intent: Mark notifications as read or saved (legacy)
    question: Can I mark several notifications as read with the older update endpoint?
  phrasing_ops: 1
  slug: backstage-update-api
artifact_total: 129
asyncapis:
- description: The Backstage Events system provides a publish-subscribe mechanism for broadcasting and consuming events within a Backstage instance. It enables plugins to emit events when significant actions occur (
  name: Backstage Events System
  slug: backstage-events-asyncapi
- description: ''
  name: Backstage Webhooks
  slug: backstage-webhooks
collections:
- collection_type: open
  name: Backstage Auth Actions API
  slug: open-backstage-actions-api
- collection_type: open
  name: Backstage Auth API
  slug: open-backstage-auth
- collection_type: open
  name: Backstage Auth Actions Authentication API
  slug: open-backstage-authentication-api
- collection_type: open
  name: Backstage Auth Actions Authorization API
  slug: open-backstage-authorization-api
- collection_type: open
  name: Backstage Catalog API
  slug: open-backstage-catalog
- collection_type: open
  name: Backstage Auth Actions Documentation API
  slug: open-backstage-documentation-api
- collection_type: open
  name: Backstage Auth Actions Entities API
  slug: open-backstage-entities-api
- collection_type: open
  name: Backstage Auth Actions Locations API
  slug: open-backstage-locations-api
- collection_type: open
  name: Backstage Auth Actions Metadata API
  slug: open-backstage-metadata-api
- collection_type: open
  name: Backstage Permissions API
  slug: open-backstage-permissions
- collection_type: open
  name: Backstage Scaffolder API
  slug: open-backstage-scaffolder
- collection_type: open
  name: Backstage Auth Actions Search API
  slug: open-backstage-search-api
- collection_type: open
  name: Backstage Search API
  slug: open-backstage-search
- collection_type: open
  name: Backstage Auth Actions Sync API
  slug: open-backstage-sync-api
- collection_type: open
  name: Backstage Auth Actions Tasks API
  slug: open-backstage-tasks-api
- collection_type: open
  name: Backstage TechDocs API
  slug: open-backstage-techdocs
- collection_type: open
  name: Backstage Auth Actions Templates API
  slug: open-backstage-templates-api
- collection_type: open
  name: Backstage Auth Actions Token Verification API
  slug: open-backstage-token-verification-api
common:
- group: other
  href: https://artifacts.apis.io/backstage/capabilities/backstage-capability-edges.yml
  title: Backstage Business Capability Map
  type: CapabilityMap
  url: capabilities/backstage-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/backstage/overview
- group: commercial
  href: https://artifacts.apis.io/backstage/plans/backstage-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/backstage-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/backstage/rate-limits/backstage-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/backstage-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/backstage/finops/backstage-finops.yml
  title: ''
  type: FinOps
  url: finops/backstage-finops.yml
- group: other
  href: https://artifacts.apis.io/backstage/vendor-facets/backstage-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/backstage-vendor-facets.yml
- group: other
  href: https://artifacts.apis.io/backstage/overlays/backstage-catalog-backend-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/backstage-catalog-backend-overlay.yaml
- group: other
  href: https://artifacts.apis.io/backstage/overlays/backstage-events-backend-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/backstage-events-backend-overlay.yaml
- group: other
  href: https://artifacts.apis.io/backstage/overlays/backstage-notifications-backend-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/backstage-notifications-backend-overlay.yaml
- group: other
  href: https://artifacts.apis.io/backstage/overlays/backstage-dynamic-features-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/backstage-dynamic-features-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/backstage/mcp/backstage-mcp.yml
  title: Backstage MCP Actions Backend
  type: MCPServer
  url: mcp/backstage-mcp.yml
- group: build
  href: https://artifacts.apis.io/backstage/packages/backstage-packages.yml
  title: Backstage npm packages
  type: Packages
  url: packages/backstage-packages.yml
- group: build
  href: https://artifacts.apis.io/backstage/packages/backstage-packages.yml
  title: Backstage first-party client libraries
  type: SDKs
  url: packages/backstage-packages.yml
- group: agent
  href: https://artifacts.apis.io/backstage/well-known/backstage-well-known.yml
  title: Well-known document probe
  type: WellKnown
  url: well-known/backstage-well-known.yml
- group: agent
  href: https://artifacts.apis.io/backstage/llms/backstage-llms.txt
  title: Backstage llms.txt
  type: LLMsTxt
  url: llms/backstage-llms.txt
- group: agent
  href: https://artifacts.apis.io/backstage/skills/_index.yml
  title: Backstage published Agent Skills
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/backstage/conformance/backstage-conformance.yml
  title: Standards conformance
  type: Conformance
  url: conformance/backstage-conformance.yml
- group: design
  href: https://artifacts.apis.io/backstage/errors/backstage-problem-types.yml
  title: Backstage error catalog
  type: ErrorCatalog
  url: errors/backstage-problem-types.yml
- group: design
  href: https://artifacts.apis.io/backstage/lifecycle/backstage-lifecycle.yml
  title: Release and versioning lifecycle
  type: Lifecycle
  url: lifecycle/backstage-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/backstage/lifecycle/backstage-lifecycle.yml
  title: Backstage deprecation policy
  type: Deprecation
  url: lifecycle/backstage-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/backstage/scopes/backstage-scopes.yml
  title: OAuth scopes for the MCP Actions endpoint
  type: OAuthScopes
  url: scopes/backstage-scopes.yml
- group: auth
  href: https://artifacts.apis.io/backstage/security/backstage-vulnerability-disclosure.yml
  title: Vulnerability disclosure program
  type: VulnerabilityDisclosure
  url: security/backstage-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/backstage/security/backstage-vulnerability-disclosure.yml
  title: Backstage security policy
  type: Security
  url: security/backstage-vulnerability-disclosure.yml
- group: start
  href: https://artifacts.apis.io/backstage/sandbox/backstage-sandbox.yml
  title: Public demo instance and local sandbox
  type: Sandbox
  url: sandbox/backstage-sandbox.yml
- group: design
  href: https://artifacts.apis.io/backstage/conventions/backstage-conventions.yml
  title: API conventions, dry-run and reversibility
  type: Conventions
  url: conventions/backstage-conventions.yml
- group: operate
  href: https://artifacts.apis.io/backstage/changelog/backstage-changelog.yml
  title: Backstage changelog artifact
  type: ChangeLog
  url: changelog/backstage-changelog.yml
- group: build
  href: https://artifacts.apis.io/backstage/cli/backstage-cli.yml
  title: Backstage CLI
  type: CLI
  url: cli/backstage-cli.yml
- group: design
  href: https://artifacts.apis.io/backstage/components/backstage-components.yml
  title: Backstage UI component families
  type: Components
  url: components/backstage-components.yml
- group: design
  href: https://artifacts.apis.io/backstage/data-model/backstage-data-model.yml
  title: Software Catalog entity graph
  type: DataModel
  url: data-model/backstage-data-model.yml
- group: design
  href: https://artifacts.apis.io/backstage/asyncapi/backstage-webhooks.yml
  title: Events plugin HTTP webhook ingress
  type: Webhooks
  url: asyncapi/backstage-webhooks.yml
- group: operate
  title: Backstage Roadmap
  type: Roadmap
  url: https://backstage.io/docs/overview/roadmap/
- group: docs
  title: Software Catalog API reference
  type: APIReference
  url: https://backstage.io/docs/features/software-catalog/software-catalog-api/
- group: operate
  title: Backstage Support
  type: Support
  url: https://backstage.io/docs/overview/support
- group: start
  title: Backstage developer documentation portal
  type: DeveloperPortal
  url: https://backstage.io/docs/
- group: agent
  href: https://artifacts.apis.io/backstage/agentic-access/backstage-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/backstage-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/backstage/security/backstage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/backstage-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/backstage/authentication/backstage-authentication.yml
  title: ''
  type: Authentication
  url: authentication/backstage-authentication.yml
- group: company
  title: Backstage Website
  type: Website
  url: https://backstage.io/
- group: docs
  title: Backstage Documentation
  type: Documentation
  url: https://backstage.io/docs/
- group: start
  title: Backstage Getting Started
  type: GettingStarted
  url: https://backstage.io/docs/getting-started/
- group: company
  title: Backstage Blog
  type: Blog
  url: https://backstage.io/blog/
- group: build
  title: Backstage GitHub Organization
  type: GitHubOrganization
  url: https://github.com/backstage
- group: build
  title: Backstage GitHub Repository
  type: GitHubRepository
  url: https://github.com/backstage/backstage
- group: operate
  title: Backstage Releases
  type: ChangeLog
  url: https://github.com/backstage/backstage/releases
- group: operate
  title: Backstage Discord Community
  type: Community
  url: https://discord.gg/backstage-687207715902193673
- group: build
  title: Backstage Plugin Directory
  type: Developer Tools
  url: https://backstage.io/plugins/
- group: docs
  href: https://artifacts.apis.io/backstage/json-schema/backstage-entity-schema.json
  title: Backstage Entity JSON Schema
  type: JSONSchema
  url: json-schema/backstage-entity-schema.json
- group: design
  href: https://artifacts.apis.io/backstage/json-ld/backstage-context.jsonld
  title: Backstage JSON-LD Context
  type: JSONLD
  url: json-ld/backstage-context.jsonld
- group: design
  href: https://artifacts.apis.io/backstage/rules/backstage-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/backstage-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/backstage/vocabulary/backstage-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/backstage-vocabulary.yaml
created: '2024-12-01'
description: Backstage is an open-source developer portal platform created by Spotify. It provides a centralized software catalog, software templates (scaffolder), TechDocs, and a plugin ecosystem for building customizable developer portals. Backstage helps organizations manage their software ecosystem by cataloging services, APIs, resources, and infrastructure, and provides tooling for creating new projects from templates.
examples:
- key_count: 3
  name: Auth Auth Response Example
  slug: auth-auth-response-example
- key_count: 1
  name: Auth Jwks Response Example
  slug: auth-jwks-response-example
- key_count: 6
  name: Backstage Entity Example
  slug: backstage-entity-example
- key_count: 6
  name: Catalog Entity Example
  slug: catalog-entity-example
- key_count: 10
  name: Catalog Entity Metadata Example
  slug: catalog-entity-metadata-example
- key_count: 2
  name: Catalog Entity Relation Example
  slug: catalog-entity-relation-example
- key_count: 3
  name: Catalog Location Example
  slug: catalog-location-example
- key_count: 3
  name: Permissions Conditional Request Example
  slug: permissions-conditional-request-example
- key_count: 4
  name: Permissions Permission Decision Example
  slug: permissions-permission-decision-example
- key_count: 2
  name: Permissions Permission Request Example
  slug: permissions-permission-request-example
- key_count: 3
  name: Scaffolder Action Example
  slug: scaffolder-action-example
- key_count: 7
  name: Scaffolder Task Example
  slug: scaffolder-task-example
- key_count: 3
  name: Search Search Document Example
  slug: search-search-document-example
- key_count: 4
  name: Search Search Result Example
  slug: search-search-result-example
- key_count: 4
  name: Search Search Result Set Example
  slug: search-search-result-set-example
- key_count: 5
  name: Techdocs Tech Docs Metadata Example
  slug: techdocs-tech-docs-metadata-example
features:
- description: Central inventory of all software components, APIs, resources, systems, domains, groups, and users.
  name: Software Catalog
- description: Bootstrap new projects, services, and components from customizable templates.
  name: Software Templates (Scaffolder)
- description: Render and serve MkDocs-based technical documentation alongside catalog entities.
  name: TechDocs
- description: Extensible plugin architecture with 100+ open-source plugins for CI/CD, monitoring, cloud, and more.
  name: Plugin Ecosystem
- description: Full-text search across catalog entities, TechDocs, and any other indexed content.
  name: Search
- description: Policy-based authorization with conditional rules for resource-level access control.
  name: Permissions Framework
- description: Model ownership, dependencies, and API consumption relationships between services.
  name: Entity Relations
finops:
- has_sources: true
  method: generated
  name: Backstage Finops
  primary_unit: ''
  service_category: Developer Tools
  slug: backstage-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/backstage.png
integrations:
- description: Catalog ingestion from GitHub repos, GitHub Actions integration for CI/CD visibility.
  name: GitHub
- description: Show on-call information and incident status on catalog entity pages.
  name: PagerDuty
- description: Display Kubernetes workload status for catalog entities.
  name: Kubernetes
- description: Show metrics and alerts for services directly in the catalog.
  name: Prometheus
- description: Display security vulnerability information for catalog entities.
  name: Snyk
- description: Surface monitoring dashboards within Backstage.
  name: Datadog
json_schemas:
- name: AuthResponse
  property_count: 3
  slug: auth-auth-response
- name: JwksResponse
  property_count: 1
  slug: auth-jwks-response
- name: Backstage Catalog Entity
  property_count: 6
  slug: backstage-entity
- name: EntityMetadata
  property_count: 10
  slug: catalog-entity-metadata
- name: EntityRelation
  property_count: 2
  slug: catalog-entity-relation
- name: Entity
  property_count: 6
  slug: catalog-entity
- name: Location
  property_count: 3
  slug: catalog-location
- name: ConditionalRequest
  property_count: 3
  slug: permissions-conditional-request
- name: PermissionDecision
  property_count: 4
  slug: permissions-permission-decision
- name: PermissionRequest
  property_count: 2
  slug: permissions-permission-request
- name: Action
  property_count: 3
  slug: scaffolder-action
- name: Task
  property_count: 7
  slug: scaffolder-task
- name: SearchDocument
  property_count: 3
  slug: search-search-document
- name: SearchResult
  property_count: 4
  slug: search-search-result
- name: SearchResultSet
  property_count: 4
  slug: search-search-result-set
- name: TechDocsMetadata
  property_count: 5
  slug: techdocs-tech-docs-metadata
json_structures:
- name: Auth Auth Response Structure
  property_count: 3
  slug: auth-auth-response-structure
- name: Auth Jwks Response Structure
  property_count: 1
  slug: auth-jwks-response-structure
- name: Backstage Entity Structure
  property_count: 6
  slug: backstage-entity-structure
- name: Catalog Entity Metadata Structure
  property_count: 10
  slug: catalog-entity-metadata-structure
- name: Catalog Entity Relation Structure
  property_count: 2
  slug: catalog-entity-relation-structure
- name: Catalog Entity Structure
  property_count: 6
  slug: catalog-entity-structure
- name: Catalog Location Structure
  property_count: 3
  slug: catalog-location-structure
- name: Permissions Conditional Request Structure
  property_count: 3
  slug: permissions-conditional-request-structure
- name: Permissions Permission Decision Structure
  property_count: 4
  slug: permissions-permission-decision-structure
- name: Permissions Permission Request Structure
  property_count: 2
  slug: permissions-permission-request-structure
- name: Scaffolder Action Structure
  property_count: 3
  slug: scaffolder-action-structure
- name: Scaffolder Task Structure
  property_count: 7
  slug: scaffolder-task-structure
- name: Search Search Document Structure
  property_count: 3
  slug: search-search-document-structure
- name: Search Search Result Set Structure
  property_count: 4
  slug: search-search-result-set-structure
- name: Search Search Result Structure
  property_count: 4
  slug: search-search-result-structure
- name: Techdocs Tech Docs Metadata Structure
  property_count: 5
  slug: techdocs-tech-docs-metadata-structure
jsonld:
- class_count: 16
  name: Backstage Context
  property_count: 48
  slug: backstage-context
layout: provider
mcp_servers:
- description: 'Backstage ships a first-party MCP server as the @backstage/plugin-mcp-actions-backend plugin. It exposes every action registered with the Backstage Actions Registry as an MCP tool over the Streamable '
  name: Backstage MCP Actions Backend
  slug: backstage-mcp-actions-backend
modified: '2026-09-04'
name: Backstage
nav: Providers
network: true
overview: 'Backstage publishes 13 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Actions API, Authentication API, Authorization API, and 20 more. Tagged areas include Developer Portal, Internal Developer Platform, Software Catalog, Open Source, and Platform Engineering.


  The Backstage catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Backstage''s developer surface includes sandbox, changelog, CLI, API reference, support, authentication, documentation, and 43 more developer resources.'
plans:
- name: Backstage Plans Pricing
  plan_count: 4
  slug: backstage-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 6
  name: Backstage Rate Limits
  slug: backstage-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Backstage — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 6
  slug: backstage-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Backstage — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: backstage-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Backstage API Rules
  rule_count: 27
  severity_counts:
    error: 9
    hint: 0
    info: 4
    warn: 14
  slug: backstage-spectral-rules
scopes:
- name: Backstage Scopes
  scope_count: 1
  slug: backstage-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 60.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 15.1
      score: 31.7
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 54.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.5
  coverage:
    artifact_dirs: 42
    catalog_earned: 66.0
    catalog_earned_first_party: 0.0
    catalog_gap: 49.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 45.5
    contract_quality: 62.1
    developer_ergonomics: 87.2
    discoverability: 80.0
    operational_transparency: 54.8
  previous_composite: 60.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/backstage/backstage-2026-06-20T172918.png
security:
- kind: authentication
  name: Backstage Authentication
  slug: backstage-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Backstage Domain Security
  slug: backstage-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Backstage Vulnerability Disclosure
  slug: backstage-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 8
skills:
- name: app-frontend-system-migration
  slug: backstage-app-frontend-system-migration
  url: https://artifacts.apis.io/backstage/skills/backstage-app-frontend-system-migration.md
- name: mui-to-bui-migration
  slug: backstage-mui-to-bui-migration
  url: https://artifacts.apis.io/backstage/skills/backstage-mui-to-bui-migration.md
- name: onboard-to-openapi-server
  slug: backstage-onboard-to-openapi-server
  url: https://artifacts.apis.io/backstage/skills/backstage-onboard-to-openapi-server.md
- name: plugin-analytics-instrumentation
  slug: backstage-plugin-analytics-instrumentation
  url: https://artifacts.apis.io/backstage/skills/backstage-plugin-analytics-instrumentation.md
- name: plugin-full-frontend-system-migration
  slug: backstage-plugin-full-frontend-system-migration
  url: https://artifacts.apis.io/backstage/skills/backstage-plugin-full-frontend-system-migration.md
- name: plugin-new-frontend-system-support
  slug: backstage-plugin-new-frontend-system-support
  url: https://artifacts.apis.io/backstage/skills/backstage-plugin-new-frontend-system-support.md
- name: backstage-register-catalog-entity
  slug: backstage-register-catalog-entity
  url: https://artifacts.apis.io/backstage/skills/backstage-register-catalog-entity.md
- name: backstage-run-software-template
  slug: backstage-run-software-template
  url: https://artifacts.apis.io/backstage/skills/backstage-run-software-template.md
slug: backstage
tags:
- Developer Portal
- Internal Developer Platform
- Software Catalog
- Open Source
- Platform Engineering
- Software Templates
- CNCF
- Cloud-Native
- Incubating
use_cases:
- description: Build a unified portal for developers to discover services, read docs, and scaffold projects.
  name: Internal Developer Portal
- description: Maintain a complete, up-to-date inventory of all microservices, APIs, and infrastructure.
  name: Service Catalog
- description: Accelerate new developer onboarding with self-service project scaffolding and documentation.
  name: Developer Onboarding
- description: Track all internal and external APIs, their owners, and documentation in one place.
  name: API Governance
website: https://backstage.io/
---
