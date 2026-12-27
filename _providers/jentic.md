---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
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
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
- acting_count: 97
  human_in_the_loop: 7
  name: Jentic Agentic Access
  operation_count: 180
  slug: jentic-agentic-access
  summary_line: 180 operations · 97 acting · 7 human-in-the-loop
api_count: 1
apis:
- description: The Jentic Remote MCP Server is the hosted Model Context Protocol endpoint that exposes the Jentic catalog to MCP-capable clients (Claude Desktop, ChatGPT, Cursor, Windsurf, VS Code). It speaks the sa
  name: Jentic Remote MCP Server
  slug: jentic-mcp
- description: Open-source Python engine that executes Arazzo workflow specifications alongside OpenAPI operation definitions. Powers the Jentic platform's workflow execution and is also installable standalone as ar
  name: Arazzo Engine
  slug: arazzo-engine
- description: 'Open-source composable reasoning agent framework that plans, acts, and recovers from failures, preconfigured with Jentic tools and a ReWOO reasoning loop. Primary entry point is the ReWOOAgent Python '
  name: Jentic Standard Agent
  slug: standard-agent
- description: 'Free, open-source, self-hosted API execution layer that sits between an agent and the outside world. The agent says what it wants to do and Jentic Mini handles the how: finding the right API, injectin'
  name: Jentic Mini
  slug: jentic-mini
- description: Technical specification for evaluating how interpretable, operable, and trustworthy an API is for AI systems and autonomous agents. Defines the signals, dimensions, scoring model, and normalization ru
  name: Jentic API AI-Readiness Framework (JAIRF)
  slug: jairf
- baseURL: https://api.jentic.com/api/v1
  baseurl_source: declared
  description: Semantic search over the Jentic API and workflow catalog using natural language queries.
  name: Jentic Search API
  phrasing_intents:
  - id: searchOperations
    intent: Search registered API operations
    question: Which operations are registered for a given API?
  phrasing_ops: 1
  slug: jentic-search-api
- baseURL: https://api.jentic.com/mcp
  baseurl_source: declared
  description: 'Actor-agnostic, multi-item access-request surface (Core / Access bounded context). When an agent''s brokered call is rejected by a permission rule — or the agent needs access it doesn''t yet have — the '
  name: Jentic Access Requests API
  phrasing_intents:
  - id: listAccessRequests
    intent: List access requests
    question: Which access requests have been filed for a given actor?
  - id: fileAccessRequest
    intent: File an access request
    question: How do I request access to a registered API?
  - id: getAccessRequest
    intent: Get an access request
    question: What items are on a specific access request?
  - id: amendAccessRequest
    intent: Amend an access request
    question: Can I change the items on an access request that is still pending?
  - id: decideAccessRequest
    intent: Approve or deny items on an access request
    question: How do I approve or deny the items on an access request?
  - id: withdrawAccessRequest
    intent: Withdraw an access request
    question: How do I withdraw an access request I filed?
  phrasing_ops: 6
  slug: jentic-access-requests-api
- baseURL: https://api.jentic.com/mcp
  baseurl_source: declared
  description: Unified actor directory — a lightweight read-only view across all actor types (users, agents, service accounts). Returns ID-to-name mappings for UI cache hydration so dashboards can display friendly n
  name: Jentic Actors API
  phrasing_intents:
  - id: listActors
    intent: List actors (users, agents, service accounts)
    question: Which actors are registered in the control plane?
  phrasing_ops: 1
  slug: jentic-actors-api
- baseURL: https://api.jentic.com/mcp
  baseurl_source: declared
  description: Dynamic agent registration (RFC 7591-style) — register a new agent client, poll registration status, update, or delete a registration.
  name: Jentic Agent Registration API
  phrasing_intents:
  - id: registerEndpoint
    intent: Register an agent client
    question: How do I register a new agent client with Jentic?
  - id: deleteRegistrationEndpoint
    intent: Delete an agent registration (not supported)
    question: Can I delete an agent registration?
  - id: pollStatusEndpoint
    intent: Check an agent registration's status
    question: Has my agent client finished registering?
  - id: updateRegistrationEndpoint
    intent: Update an agent registration (not supported)
    question: Can I update an agent's registration after it is created?
  phrasing_ops: 4
  slug: jentic-agent-registration-api
- baseURL: https://api.jentic.com/mcp
  baseurl_source: declared
  description: Agent actors — autonomous principals that call the Broker. Covers the agent lifecycle (list, read, approve / deny, enable / disable, archive) and the toolkits bound to each agent.
  name: Jentic Agents API
  phrasing_intents:
  - id: listAgents
    intent: List agents
    question: Which agents are registered in my Jentic account?
  - id: createAgent
    intent: Create an agent
    question: How do I create a new agent to run my workflows?
  - id: archiveAgent
    intent: Archive an agent
    question: How do I retire an agent I no longer need?
  - id: getAgent
    intent: Get an agent
    question: What are the details of a specific agent?
  - id: updateAgent
    intent: Rename or reassign an agent
    question: How do I rename an existing agent?
  - id: getAgentApiKeyInfo
    intent: Get an agent's API key info
    question: What API key metadata is stored for an agent?
  - id: getAgentApiKeyHistory
    intent: Get an agent's API key audit history
    question: Who generated or revoked an agent's API key?
  - id: updateAgentJwks
    intent: Update an agent's public keys
    question: How does an agent authenticate with JWT-bearer assertions?
  phrasing_ops: 21
  slug: jentic-agents-api
- baseURL: https://api.jentic.com/mcp
  baseurl_source: declared
  description: Sub-resource of **APIs** (Registry bounded context). Enumerate the operations exposed by a registered API — either the live (`current_revision_id`) view or a specific revision. Complements `Search` (r
  name: Jentic API Operations API
  phrasing_intents:
  - id: listApiOperations
    intent: List live operations of an API
    question: What operations does a vendor's API currently support?
  - id: listApiRevisionOperations
    intent: List operations of an API revision
    question: Which operations did a specific revision of an API have?
  phrasing_ops: 2
  slug: jentic-api-operations-api
- baseURL: https://api.jentic.com/mcp
  baseurl_source: declared
  description: Sub-resource of **APIs** (Registry bounded context). Download the underlying OpenAPI document for a registered API — either the live (`current_revision_id`) view or a specific revision. Supports `appl
  name: Jentic API Spec API
  phrasing_intents:
  - id: getApiSpec
    intent: Download the live OpenAPI spec for an API
    question: How do I download the current live OpenAPI spec for an API?
  - id: getApiRevisionSpec
    intent: Download an older OpenAPI spec revision
    question: How do I download a specific older revision of an API's OpenAPI spec?
  phrasing_ops: 2
  slug: jentic-api-spec-api
- baseURL: https://api.jentic.com/mcp
  baseurl_source: declared
  description: The `Api` aggregate root — what APIs are registered for this deployment, addressable by the loose `(vendor, name, version)` tuple. Every successful import lands a new immutable `ApiRevision`; the `Api
  name: Jentic APIs API
  phrasing_intents:
  - id: listApis
    intent: List locally registered APIs
    question: Which APIs have I imported into this Jentic deployment?
  - id: importApis
    intent: Import OpenAPI/Arazzo content as revisions
    question: How do I import a new OpenAPI document as revisions?
  - id: deleteApi
    intent: Delete an API and all its revisions
    question: How do I remove an API and every revision of it?
  - id: getApi
    intent: Get an imported API
    question: What is the current revision of an imported API?
  - id: updateApi
    intent: Update an API's presentation fields
    question: Can I change the display name or icon of an imported API?
  - id: listApiRevisions
    intent: List an API's revisions
    question: Which revisions exist for an imported API?
  - id: deleteRevision
    intent: Delete an archived API revision
    question: How do I remove an archived revision?
  - id: getApiRevision
    intent: Get an API revision
    question: What does a specific revision of an imported API contain?
  phrasing_ops: 11
  slug: jentic-apis-api
- baseURL: https://api.jentic.com/mcp
  baseurl_source: declared
  description: Append-only administrative audit trail — who did what, when. Distinct from `Executions` (brokered upstream calls); this records control-plane mutations.
  name: Jentic Audit API
  phrasing_intents:
  - id: listAuditEntries
    intent: List audit trail entries
    question: Who changed what in the control plane and when?
  - id: getAuditEntry
    intent: Get one audit entry
    question: What exactly happened in a single audit event?
  phrasing_ops: 2
  slug: jentic-audit-api
- baseURL: https://api.jentic.com/mcp
  baseurl_source: declared
  description: 'The public API **catalog** — a registry-side browse/preview/import surface over the Jentic public-APIs GitHub manifest. Powers the Discover experience: list importable APIs (`GET /catalog`, keyset cur'
  name: Jentic Catalog API
  phrasing_intents:
  - id: listCatalog
    intent: Browse the API catalog
    question: Which APIs are registered in the catalog?
  - id: getCatalogEntry
    intent: Get one catalog entry
    question: What does a single catalog entry contain?
  - id: previewCatalogOperations
    intent: Preview an API's operations
    question: What operations does a catalog API expose?
  - id: importCatalogEntry
    intent: Import a catalog entry
    question: How do I bring an upstream API into the local registry?
  - id: snoozeCatalogEntry
    intent: Snooze an API's update notification
    question: How do I quiet the update available badge for an API?
  - id: unsnoozeCatalogEntry
    intent: Unsnooze an API's update notification
    question: How do I turn the update badge back on for an API?
  - id: refreshCatalog
    intent: Refresh the catalog cache
    question: How do I force the catalog to reload from upstream?
  phrasing_ops: 7
  slug: jentic-catalog-api
- baseURL: https://api.jentic.com/mcp
  baseurl_source: declared
  description: Runtime, DB-backed platform configuration. Lets an operator set, read, and list configuration that previously required hand-editing backend YAML and restarting the server — starting with credential pr
  name: Jentic Configuration API
  phrasing_intents:
  - id: listProviderConfigs
    intent: List credential provider configs
    question: Which credential provider configs are stored in the control plane?
  - id: getProviderConfig
    intent: Get a credential provider config
    question: How do I read one stored provider config by name?
  - id: setProviderConfig
    intent: Set a credential provider config
    question: How do I create or update a credential provider config at runtime?
  phrasing_ops: 3
  slug: jentic-configuration-api
- baseURL: https://api.jentic.com/mcp
  baseurl_source: declared
  description: Part of the **Core / Access** bounded context — the authoritative record of "who can call what, with which secret". A `Credential` is the auth secret + header configuration the Broker injects on the w
  name: Jentic Credentials API
  phrasing_intents:
  - id: listCredentials
    intent: List stored credentials
    question: Which API credentials are stored on Jentic?
  - id: createCredential
    intent: Create a credential
    question: How do I add a new API credential?
  - id: oauthCallback
    intent: Handle an OAuth callback
    question: What happens when the IdP redirects back after OAuth?
  - id: listProviders
    intent: List credential providers
    question: Which OAuth providers can I connect credentials to?
  - id: deleteCredential
    intent: Delete a credential
    question: How do I remove a credential?
  - id: getCredential
    intent: Get a credential
    question: What scopes and vendor does a credential have?
  - id: updateCredential
    intent: Update or rotate a credential
    question: How do I rotate an existing credential?
  - id: connectCredential
    intent: Start the OAuth connect flow for a credential
    question: How do I connect a credential to an IdP?
  phrasing_ops: 8
  slug: jentic-credentials-api
- baseURL: https://api.jentic.com/mcp
  baseurl_source: declared
  description: Unauthenticated metadata discovery — the JWKS document and OAuth authorization server metadata under `/.well-known/*`.
  name: Jentic Discovery API
  phrasing_intents:
  - id: jwks
    intent: Get the JWKS of the control plane
    question: Where are the public signing keys for the control plane?
  - id: oauthAuthorizationServer
    intent: Get OAuth authorization server metadata
    question: Which grant types and algorithms does the authorization server support?
  - id: mcpOauthAuthorizationServer
    intent: Get MCP OAuth authorization server metadata
    question: What grant types and algorithms does the MCP resource support?
  - id: mcpOauthProtectedResourceRootAlias
    intent: Get the root alias of the MCP protected resource
    question: What is the root-path alias for the MCP protected resource?
  - id: mcpOauthProtectedResource
    intent: Get MCP protected resource metadata
    question: Which authorization server and scopes does the MCP resource use?
  - id: authIdpDescriptor
    intent: Check whether IdP login is enabled
    question: Is external identity provider login enabled?
  phrasing_ops: 6
  slug: jentic-discovery-api
- baseURL: https://api.jentic.com/mcp
  baseurl_source: declared
  description: Curated, severity-tagged event stream surfaced to dashboards and operators. Each event is either **informational** (no action required, e.g. `import.completed`) or **actionable** (requires operator fo
  name: Jentic Events API
  phrasing_intents:
  - id: listEvents
    intent: List events from the control plane
    question: Which events have been recorded in the Jentic control plane?
  - id: streamEvents
    intent: Stream control plane events
    question: Can I get control plane events as they happen?
  - id: getEvent
    intent: Get a control plane event
    question: What details are recorded for one control plane event?
  - id: acknowledgeEvent
    intent: Acknowledge a control plane event
    question: How do I mark a control plane event as acknowledged?
  phrasing_ops: 4
  slug: jentic-events-api
- baseURL: https://api.jentic.com/mcp
  baseurl_source: declared
  description: Append-only audit log of every Broker call (sync or async) — timing, status, trace IDs, and the upstream API reference (`vendor:name:version`). Bodies are not stored. Records are written by the Broker
  name: Jentic Executions API
  phrasing_intents:
  - id: listExecutions
    intent: List execution records
    question: Which execution records ran a given toolkit?
  - id: getExecution
    intent: Get an execution record
    question: How do I look up one execution record?
  phrasing_ops: 2
  slug: jentic-executions-api
- baseURL: https://api.jentic.com/mcp
  baseurl_source: declared
  description: Identity introspection for the calling principal (human, agent, or service account) — `GET /me` returns the resolved subject, scopes, and permissions behind the presented token.
  name: Jentic Identity API
  phrasing_intents:
  - id: getMe
    intent: Get my own identity and context
    question: Which actor type am I, and what context does the control plane return for me?
  phrasing_ops: 1
  slug: jentic-identity-api
- baseURL: https://api.jentic.com/mcp
  baseurl_source: declared
  description: Resolve a single registered operation to its full structural detail — parameters, response schema, security scheme, server URL. Heavier than `Lookup` (which is the Broker hot path) and separate from `
  name: Jentic Inspect API
  phrasing_intents:
  - id: inspectOperation
    intent: Inspect an operation's structure
    question: What does a given operation resolve to in full detail?
  phrasing_ops: 1
  slug: jentic-inspect-api
- baseURL: https://api.jentic.com/mcp
  baseurl_source: declared
  description: In-flight async-job tracker for both Registry import jobs and Broker async-execution jobs — one uniform `Job` shape keyed by `kind`. Lifecycle only — type-specific result payloads (the imported revisi
  name: Jentic Jobs API
  phrasing_intents:
  - id: listJobs
    intent: List jobs
    question: Which jobs have run on my Jentic account?
  - id: getJob
    intent: Get a job
    question: What is the status of a specific job?
  - id: getJobResult
    intent: Get a job's result
    question: What did a completed job return?
  - id: cancelJob
    intent: Cancel a job
    question: How do I stop a job that is still running?
  phrasing_ops: 4
  slug: jentic-jobs-api
- baseURL: https://api.jentic.com/mcp
  baseurl_source: declared
  description: MCP (Model Context Protocol) transport reporting. The `jentic mcp` stdio server terminates all MCP protocol traffic locally; the control plane only sees plain HTTP. This tag covers the small reporting
  name: Jentic MCP API
  phrasing_intents:
  - id: reportMcpConfigRegistration
    intent: Record an MCP config registration
    question: How does the CLI report an MCP config entry for an agent runtime?
  phrasing_ops: 1
  slug: jentic-mcp-api
- baseURL: https://api.jentic.com/mcp
  baseurl_source: declared
  description: Dashboard-oriented aggregation endpoints — execution volume, success/failure ratios, and top operations over a bounded time window. Results are cached in-process (TTL ~120 s) so concurrent dashboard v
  name: Jentic Monitoring API
  phrasing_intents:
  - id: getExecutionStats
    intent: Get aggregated execution statistics
    question: How many executions has my toolkit had in the last 30 days?
  - id: getUsageStats
    intent: Get detailed usage statistics
    question: How much has a particular agent used the Broker over a date range?
  phrasing_ops: 2
  slug: jentic-monitoring-api
- baseURL: https://api.jentic.com/mcp
  baseurl_source: declared
  description: Free-form annotations attached to registry resources — an `Api`, an `ApiRevision`, a registered `operation_id`, an `ExecutionRecord`, or a `Credential`. Used to capture human or agent observations abo
  name: Jentic Notes API
  phrasing_intents:
  - id: listNotes
    intent: List notes on registry resources
    question: Which notes have been written on a particular API or operation?
  - id: createNote
    intent: Add a note to a registry resource
    question: How do I annotate a registry resource with a note?
  - id: deleteNote
    intent: Delete a note
    question: How do I delete a note?
  - id: getNote
    intent: Get a note by ID
    question: What does a specific note say?
  - id: updateNote
    intent: Edit a note
    question: Can I change the text of an existing note?
  phrasing_ops: 5
  slug: jentic-notes-api
- baseURL: https://api.jentic.com/mcp
  baseurl_source: declared
  description: OAuth 2.0 / OIDC endpoints exposed by the platform authorization server — the authorize, token, introspection, revocation, and assertion-mint endpoints plus the redirect callback.
  name: Jentic OAuth API
  phrasing_intents:
  - id: listOauthGrants
    intent: List OAuth grants across clients and agents
    question: Which OAuth grants have been issued by each client and agent?
  - id: authorizeEndpoint
    intent: Start the OAuth authorization flow with PKCE
    question: How does a user begin the OAuth consent flow with PKCE?
  - id: errorPage
    intent: Show an authorization failure page
    question: What happens when an OAuth authorization fails in the browser?
  - id: loginPage
    intent: Render the local-account login form
    question: How does a user log in to their local account during authorization?
  - id: loginSubmit
    intent: Submit a local-account login
    question: How do I authenticate a local account during authorization?
  - id: revokeOauthGrant
    intent: Revoke an OAuth grant
    question: How do I revoke an OAuth grant a user gave to an agent?
  - id: approvalDecisionEndpoint
    intent: Approve or deny a pending client registration
    question: How does an admin approve a client registration that is pending?
  - id: approvalStatusEndpoint
    intent: Poll a pending client registration's approval status
    question: Has the admin approved or denied my pending client registration?
  phrasing_ops: 16
  slug: jentic-oauth-api
- baseURL: https://api.jentic.com/mcp
  baseurl_source: declared
  description: Admin-managed registry of third-party OAuth clients (confidential, secret-bearing). Registered clients integrate with Jentic One via the standard Authorization Code + PKCE flow. Admins can create, lis
  name: Jentic OAuth Clients API
  phrasing_intents:
  - id: listOauthClients
    intent: List registered OAuth clients
    question: Which OAuth clients have I registered for third-party integrations?
  - id: createOauthClient
    intent: Register an OAuth client
    question: How do I register a new OAuth client for a third-party app?
  - id: deactivateOauthClient
    intent: Deactivate an OAuth client
    question: How do I stop an OAuth client from starting authorization flows?
  - id: getOauthClient
    intent: Get an OAuth client
    question: What redirect URIs and scopes are configured on a particular OAuth client?
  - id: updateOauthClient
    intent: Update an OAuth client
    question: Can I change the redirect URIs on an existing OAuth client?
  - id: rotateOauthClientSecret
    intent: Rotate an OAuth client's secret
    question: How do I rotate an OAuth client's secret so the old one stops working?
  - id: approveOauthClient
    intent: Approve an OAuth client
    question: How do I approve a pending OAuth client so it can be used?
  - id: denyOauthClient
    intent: Deny an OAuth client
    question: How do I deny an OAuth client that doesn't meet my security policy?
  phrasing_ops: 9
  slug: jentic-oauth-clients-api
- baseURL: https://api.jentic.com/mcp
  baseurl_source: declared
  description: OpenAPI Overlay 1.0 (`https://spec.openapis.org/overlay/v1.0.0`) documents that correct an imported spec without rewriting it. Overlays capture wrong required fields, missing security schemes, undocum
  name: Jentic Overlays API
  phrasing_intents:
  - id: listOverlays
    intent: List overlays for an API version
    question: Which overlays are submitted for a given API version?
  - id: submitOverlay
    intent: Submit a new overlay for an API version
    question: How do I submit a new overlay for an API version?
  - id: deprecateOverlay
    intent: Deprecate an overlay (soft delete)
    question: How do I soft delete an overlay?
  - id: getOverlay
    intent: Get an overlay by ID
    question: What is the status of a specific overlay?
  - id: updateOverlay
    intent: Edit an overlay's document or target revision
    question: Can I edit the document of an overlay that is still pending?
  - id: confirmOverlay
    intent: Confirm and materialize an overlay
    question: How do I make a submitted overlay live on the served spec?
  - id: rollbackOverlay
    intent: Un-confirm a materialized overlay
    question: How do I restore the revision an overlay replaced?
  phrasing_ops: 7
  slug: jentic-overlays-api
- baseURL: https://api.jentic.com/mcp
  baseurl_source: declared
  description: Part of the **Admin / Audit** bounded context — the catalogue of grantable permission strings. Permissions are namespaced `resource:action` strings (`users:write`, `capabilities:execute`, `credentials
  name: Jentic Permissions API
  phrasing_intents:
  - id: listPermissions
    intent: List the permission catalogue
    question: Which permissions can I grant to agents?
  phrasing_ops: 1
  slug: jentic-permissions-api
- baseURL: https://api.jentic.com/mcp
  baseurl_source: declared
  description: Machine principals for non-interactive integrations — lifecycle (create, list, read, approve / deny, enable / disable, archive) mirroring the agent surface.
  name: Jentic Service Accounts API
  phrasing_intents:
  - id: listServiceAccounts
    intent: List service accounts
    question: Which service accounts exist in my organization?
  - id: createServiceAccount
    intent: Create a service account
    question: How do I create a service account for an agent?
  - id: archiveServiceAccount
    intent: Archive a service account
    question: How do I retire a service account?
  - id: getServiceAccount
    intent: Get a service account
    question: What are the details of a service account?
  - id: getServiceAccountScopes
    intent: List a service account's scopes
    question: Which scopes are granted to a service account?
  - id: replaceServiceAccountScopes
    intent: Replace a service account's scopes
    question: How do I change all the scopes on a service account at once?
  - id: approveServiceAccount
    intent: Approve a pending service account
    question: How do I approve a service account that is waiting for review?
  - id: denyServiceAccount
    intent: Deny a pending service account
    question: How do I reject a service account request?
  phrasing_ops: 11
  slug: jentic-service-accounts-api
- baseURL: https://api.jentic.com/mcp
  baseurl_source: declared
  description: Operational endpoints for service health and platform tooling. Not part of any bounded context — surfaced here so orchestrators and load balancers have a stable probe target.
  name: Jentic System API
  phrasing_intents:
  - id: health
    intent: Check admin service health
    question: Is the admin service up?
  - id: authHealth
    intent: Check auth service health
    question: Is the auth service healthy?
  - id: controlHealth
    intent: Check control service health
    question: Is the control service up?
  - id: getHealth
    intent: Check combined control-plane health
    question: Is the combined control-plane app alive?
  - id: getInstance
    intent: Get the backend identity
    question: Which backend am I connected to?
  - id: registryHealth
    intent: Check registry service health
    question: Is the registry service healthy?
  - id: getVersion
    intent: Get the running and latest app version
    question: What version of the app is running?
  phrasing_ops: 7
  slug: jentic-system-api
- baseURL: https://api.jentic.com/mcp
  baseurl_source: declared
  description: Sub-resource of **Toolkits** (Core / Access bounded context). A toolkit doesn't own credentials directly — it **binds** to credentials that already exist in `/credentials`. The binding is the link rec
  name: Jentic Toolkit Credentials API
  phrasing_intents:
  - id: listBindings
    intent: List credentials bound to a toolkit
    question: Which credentials are bound to a particular toolkit?
  - id: bindCredential
    intent: Bind a credential to a toolkit
    question: How do I let a toolkit use an existing credential?
  - id: unbindCredential
    intent: Unbind a credential from a toolkit
    question: How do I stop a toolkit from using a credential?
  phrasing_ops: 3
  slug: jentic-toolkit-credentials-api
- baseURL: https://api.jentic.com/mcp
  baseurl_source: declared
  description: Sub-resource of **Toolkits** (Core / Access bounded context). A toolkit can hold many API keys at once — different agents, machines, or environments typically each get their own. Each key record (`ck_
  name: Jentic Toolkit Keys API
  phrasing_intents:
  - id: listKeys
    intent: List a toolkit's API keys
    question: Which API keys have been issued for my toolkit?
  - id: createKey
    intent: Issue a new API key for a toolkit
    question: How do I get a fresh API key for a toolkit?
  - id: deleteKey
    intent: Revoke a toolkit API key
    question: How do I immediately stop a toolkit key from working?
  - id: updateKey
    intent: Update a toolkit key
    question: Can I change the label or IP allowlist of an existing toolkit key?
  phrasing_ops: 4
  slug: jentic-toolkit-keys-api
- baseURL: https://api.jentic.com/mcp
  baseurl_source: declared
  description: Sub-resource of **Toolkits** (Core / Access bounded context). The fine-grained PBAC tier — per-`(toolkit, credential)` allow / deny / require-approval rules evaluated server-side. Rules use a priority
  name: Jentic Toolkit Permissions API
  phrasing_intents:
  - id: listToolkitPermissions
    intent: List a toolkit credential's permission rules
    question: Which permission rules apply to a credential bound to a toolkit?
  - id: patchPermissions
    intent: Add or remove permission rules on a toolkit binding
    question: Can I add a single permission rule to a toolkit binding without replacing the rest?
  - id: replacePermissions
    intent: Replace a toolkit credential's permission rules
    question: How do I overwrite all permission rules on a toolkit binding?
  - id: testToolkitPermissions
    intent: Dry-run permission evaluation for a toolkit binding
    question: What would the broker actually allow for a hypothetical request from a toolkit credential?
  phrasing_ops: 4
  slug: jentic-toolkit-permissions-api
- baseURL: https://api.jentic.com/mcp
  baseurl_source: declared
  description: 'Part of the **Core / Access** bounded context — a `Toolkit` is a scoped bundle of credentials and permissions issued to an agent or service. This tag covers **toolkit lifecycle**: list, create, read, '
  name: Jentic Toolkits API
  phrasing_intents:
  - id: listToolkits
    intent: List toolkits
    question: Which toolkits have I created?
  - id: createToolkit
    intent: Create a toolkit and issue its API key
    question: How do I create a toolkit and get its first API key?
  - id: deleteToolkit
    intent: Delete a toolkit and its keys
    question: How do I permanently delete a toolkit?
  - id: getToolkit
    intent: Get a toolkit
    question: What are the details of one toolkit?
  - id: updateToolkit
    intent: Rename, describe or activate a toolkit
    question: Can I rename a toolkit or change its description?
  - id: listToolkitAgents
    intent: List agents bound to a toolkit
    question: Which agents are bound to a toolkit?
  phrasing_ops: 6
  slug: jentic-toolkits-api
- baseURL: https://api.jentic.com/mcp
  baseurl_source: declared
  description: 'Part of the **Admin / Audit** bounded context — the human roster of the organisation. One organisation, many users; admin surfaces here cover create / list / read / update / delete plus the AIP-style '
  name: Jentic Users API
  phrasing_intents:
  - id: login
    intent: Log in with email and password
    question: How do I authenticate as a user and get a JWT token bundle?
  - id: refreshSession
    intent: Refresh the current session JWT
    question: Can I extend my current login session before it expires?
  - id: listUsers
    intent: List users with cursor pagination
    question: Who are all the users in the control plane?
  - id: createUser
    intent: Create a user and issue an invite
    question: How do I add a new user and send them an invite?
  - id: getCurrentUser
    intent: Get my own user profile
    question: What profile details are stored for the user I'm logged in as?
  - id: changePassword
    intent: Change my own password
    question: How do I change my password and get a fresh token?
  - id: deleteUser
    intent: Soft-delete a user
    question: How do I remove a user from the control plane?
  - id: getUser
    intent: Get a user by ID
    question: What are the details of a specific user?
  phrasing_ops: 15
  slug: jentic-users-api
artifact_total: 173
collections:
- collection_type: postman
  name: Jentic Authentication API
  slug: postman-jentic-authentication-api
- collection_type: postman
  name: Jentic Authentication Execution API
  slug: postman-jentic-execution-api
- collection_type: postman
  name: Jentic Authentication Search API
  slug: postman-jentic-search-api
- collection_type: open
  name: Jentic Authentication API
  slug: open-jentic-authentication-api
- collection_type: open
  name: Jentic Authentication Execution API
  slug: open-jentic-execution-api
- collection_type: open
  name: Jentic Authentication Search API
  slug: open-jentic-search-api
- collection_type: open
  name: Jentic API
  slug: open-jentic
common:
- group: design
  href: https://artifacts.apis.io/jentic/rules/jentic-rules.yml
  title: ''
  type: Spectral
  url: rules/jentic-rules.yml
- group: design
  href: https://artifacts.apis.io/jentic/rules/jentic-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/jentic-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/jentic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/jentic/data-model/jentic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jentic-data-model.yml
- group: build
  href: https://artifacts.apis.io/jentic/cli/jentic-cli.yml
  title: ''
  type: CLI
  url: cli/jentic-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://jentic.com/trust
- group: design
  href: https://artifacts.apis.io/jentic/errors/jentic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jentic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jentic/conformance/jentic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jentic-conformance.yml
- group: other
  href: https://artifacts.apis.io/jentic/overlays/jentic-access-requests-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/jentic-access-requests-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/jentic/llms/jentic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jentic-llms.txt
- group: agent
  href: https://artifacts.apis.io/jentic/mcp/jentic-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jentic-mcp.yml
- group: agent
  href: https://artifacts.apis.io/jentic/well-known/jentic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jentic-well-known.yml
- group: other
  href: https://artifacts.apis.io/jentic/hosts/jentic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jentic-hosts.yml
- group: build
  href: https://artifacts.apis.io/jentic/integrations/jentic-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/jentic-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/jentic/vendors/jentic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jentic-vendors.yml
- group: build
  href: https://artifacts.apis.io/jentic/packages/jentic-packages.yml
  title: ''
  type: SDKs
  url: packages/jentic-packages.yml
- group: build
  href: https://artifacts.apis.io/jentic/packages/jentic-packages.yml
  title: ''
  type: Packages
  url: packages/jentic-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://jentic.com/apis/apideck.com/webhook
- group: build
  title: ''
  type: Postman
  url: https://jentic.com/apis/getpostman.com/getpostman
- group: auth
  href: https://artifacts.apis.io/jentic/security/jentic-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/jentic-trust-center.yml
- group: other
  href: https://artifacts.apis.io/jentic/capabilities/jentic-capability-edges.yml
  title: Jentic Business Capability Map
  type: CapabilityMap
  url: capabilities/jentic-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/jentic/plans/jentic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jentic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jentic/rate-limits/jentic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jentic-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jentic/finops/jentic-finops.yml
  title: ''
  type: FinOps
  url: finops/jentic-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/jentic/overview
- group: agent
  href: https://artifacts.apis.io/jentic/agentic-access/jentic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jentic-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/jentic/security/jentic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jentic-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/jentic/authentication/jentic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jentic-authentication.yml
- group: company
  title: Jentic
  type: Website
  url: https://jentic.com/
- group: company
  title: Jentic Blog
  type: Blog
  url: https://jentic.com/blog
- group: docs
  title: Jentic Documentation
  type: Documentation
  url: https://docs.jentic.com/
- group: commercial
  title: Jentic Pricing
  type: Pricing
  url: https://jentic.com/pricing
- group: start
  title: Jentic Sign Up
  type: Signup
  url: https://app.jentic.com/sign-up
- group: start
  title: Jentic Console
  type: Console
  url: https://app.jentic.com/
- group: operate
  title: Jentic Contact
  type: Contact
  url: https://jentic.com/contact
- group: company
  title: About Jentic
  type: About
  url: https://jentic.com/company
- group: build
  title: Jentic GitHub Organization
  type: GitHubOrganization
  url: https://github.com/jentic
- group: commercial
  title: Jentic Privacy Policy
  type: PrivacyPolicy
  url: https://jentic.com/privacy
- group: commercial
  title: Jentic Terms of Service
  type: TermsOfService
  url: https://jentic.com/terms
- group: company
  title: Jentic LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/jentic
- group: learn
  title: Jentic YouTube
  type: YouTube
  url: https://youtube.com/@JenticAI
- group: operate
  title: Jentic Support
  type: Support
  url: https://docs.jentic.com/community/support/
- group: operate
  title: Jentic FAQ
  type: FAQ
  url: https://docs.jentic.com/community/faq/
- group: auth
  title: Jentic Security
  type: Security
  url: https://docs.jentic.com/community/security/
- group: other
  title: Jentic Contributing
  type: Contributing
  url: https://docs.jentic.com/community/contributing/
- group: company
  title: Jentic Press
  type: Press
  url: https://jentic.com/blog/press
- group: company
  title: Jentic Blog RSS Feed
  type: BlogFeed
  url: https://jentic.com/blog/feed.xml
- group: build
  title: Jentic Python Package
  type: PythonPackage
  url: https://pypi.org/project/jentic/
- group: build
  title: Arazzo Runner Python Package
  type: PythonPackage
  url: https://pypi.org/project/arazzo-runner/
- group: design
  href: https://artifacts.apis.io/jentic/vocabulary/jentic-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jentic-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/jentic/json-ld/jentic-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jentic-context.jsonld
- group: docs
  href: https://artifacts.apis.io/jentic/json-schema/jentic-operation-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/jentic-operation-schema.json
- group: docs
  href: https://artifacts.apis.io/jentic/json-schema/jentic-agent-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/jentic-agent-schema.json
- group: docs
  href: https://artifacts.apis.io/jentic/json-schema/jentic-workflow-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/jentic-workflow-schema.json
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/jentic/jentic-skills
- group: commercial
  href: https://artifacts.apis.io/jentic/terms/jentic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jentic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jentic/privacy/jentic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jentic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jentic/eligibility/jentic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jentic-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/jentic/ai-preferences/jentic-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/jentic-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/jentic/data-license/jentic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jentic-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/jentic/jentic-one
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/jentic/jentic-api-scorecard
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/jentic/jentic-claude-plugin
created: '2026-01-02'
description: Jentic is an AI infrastructure company building the agentic knowledge layer for APIs. Founded in late 2024 and backed by $4.5M in pre-seed funding, Jentic enables enterprises to confidently manage, scale, and govern AI agent initiatives in a unified platform built on open standards. The platform provides secure execution, managed authentication, unified permissions, and observability for AI agents accessing 1,500+ public APIs and 2,000+ agent-ready workflows. Jentic's bet is that AI agents need a standards-based control plane built on OpenAPI plus Arazzo workflows plus MCP, rather than ad-hoc tool wiring inside every agent framework. The platform ships the Jentic Public APIs catalog, the Arazzo Engine (workflow runner), the Standard Agent (a composable ReWOO-style reasoning agent), the Jentic Mini self-hosted execution layer, a hosted Remote MCP server at api.jentic.com/mcp, and the Jentic API AI-Readiness Framework (JAIRF) for scoring API readiness for agents.
examples:
- key_count: 5
  name: Jentic Execute Example
  slug: jentic-execute-example
- key_count: 5
  name: Jentic Load Example
  slug: jentic-load-example
- key_count: 5
  name: Jentic Register Example
  slug: jentic-register-example
- key_count: 5
  name: Jentic Search Example
  slug: jentic-search-example
- key_count: 6
  name: Jentic Workflow Execute Example
  slug: jentic-workflow-execute-example
finops:
- has_sources: true
  method: derived
  name: Jentic Finops
  primary_unit: ''
  service_category: ''
  slug: jentic-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jentic.png
json_schemas:
- name: AccessRequestFileRequest
  property_count: 2
  slug: jentic-access-request-file-request
- name: AccessRequestListResponse
  property_count: 3
  slug: jentic-access-request-list-response
- name: AccessRequestResponse
  property_count: 13
  slug: jentic-access-request-response
- name: ActorListResponse
  property_count: 3
  slug: jentic-actor-list-response
- name: AgentCreateRequest
  property_count: 3
  slug: jentic-agent-create-request
- name: AgentPatchRequest
  property_count: 3
  slug: jentic-agent-patch-request
- name: AgentResponse
  property_count: 13
  slug: jentic-agent-response
- name: Jentic Agent
  property_count: 9
  slug: jentic-agent
- name: AmendRequest
  property_count: 1
  slug: jentic-amend-request
- name: ApiImportRequest
  property_count: 1
  slug: jentic-api-import-request
- name: ApiImportResponse
  property_count: 3
  slug: jentic-api-import-response
- name: ApiKeyCreateRequest
  property_count: 9
  slug: jentic-api-key-create-request
- name: ApiKeyInfoResponse
  property_count: 5
  slug: jentic-api-key-info-response
- name: ApiKeyUpdateRequest
  property_count: 8
  slug: jentic-api-key-update-request
- name: ApiListResponse
  property_count: 3
  slug: jentic-api-list-response
- name: ApiResponse
  property_count: 15
  slug: jentic-api-response
- name: ApiUpdateRequest
  property_count: 3
  slug: jentic-api-update-request
- name: AuditListResponse
  property_count: 3
  slug: jentic-audit-list-response
- name: AuditResponse
  property_count: 19
  slug: jentic-audit-response
- name: CatalogEntryResponse
  property_count: 7
  slug: jentic-catalog-entry-response
- name: CatalogListResponse
  property_count: 7
  slug: jentic-catalog-list-response
- name: CatalogRefreshResponse
  property_count: 2
  slug: jentic-catalog-refresh-response
- name: CatalogSnoozeRequest
  property_count: 1
  slug: jentic-catalog-snooze-request
- name: CreateAdminRequest
  property_count: 4
  slug: jentic-create-admin-request
- name: CredentialRedactedResponse
  property_count: 13
  slug: jentic-credential-redacted-response
- name: CurrentUserResponse
  property_count: 9
  slug: jentic-current-user-response
- name: DecideRequest
  property_count: 1
  slug: jentic-decide-request
- name: EventAcknowledgeRequest
  property_count: 2
  slug: jentic-event-acknowledge-request
- name: EventListResponse
  property_count: 3
  slug: jentic-event-list-response
- name: EventResponse
  property_count: 15
  slug: jentic-event-response
- name: ExecutionListResponse
  property_count: 3
  slug: jentic-execution-list-response
- name: ExecutionResponse
  property_count: 19
  slug: jentic-execution-response
- name: ExecutionStatsResponse
  property_count: 4
  slug: jentic-execution-stats-response
- name: HealthResponse
  property_count: 4
  slug: jentic-health-response
- name: InstanceIdentityResponse
  property_count: 5
  slug: jentic-instance-identity-response
- name: IntrospectResponse
  property_count: 5
  slug: jentic-introspect-response
- name: DenyRequest
  property_count: 1
  slug: jentic-jentic-one-auth-web-schemas-service-accounts-deny-request
- name: PermissionRuleSchema
  property_count: 5
  slug: jentic-jentic-one-control-web-schemas-toolkits-permission-rule-schema
- name: JobListResponse
  property_count: 3
  slug: jentic-job-list-response
- name: JobResponse
  property_count: 8
  slug: jentic-job-response
- name: LoginResponse
  property_count: 4
  slug: jentic-login-response
- name: McpConfigRegistrationRequest
  property_count: 1
  slug: jentic-mcp-config-registration-request
- name: McpConfigRegistrationResponse
  property_count: 2
  slug: jentic-mcp-config-registration-response
- name: MeAgent
  property_count: 9
  slug: jentic-me-agent
- name: MeServiceAccount
  property_count: 8
  slug: jentic-me-service-account
- name: MeUser
  property_count: 8
  slug: jentic-me-user
- name: NoteCreateRequest
  property_count: 6
  slug: jentic-note-create-request
- name: NoteUpdateRequest
  property_count: 5
  slug: jentic-note-update-request
- name: OAuthApprovalDecisionRequest
  property_count: 2
  slug: jentic-oauth-approval-decision-request
- name: OAuthClientCreateRequest
  property_count: 7
  slug: jentic-oauth-client-create-request
- name: OAuthClientCreateResponse
  property_count: 18
  slug: jentic-oauth-client-create-response
- name: OAuthClientRegistrationRequest
  property_count: 9
  slug: jentic-oauth-client-registration-request
- name: OAuthClientRegistrationResponse
  property_count: 11
  slug: jentic-oauth-client-registration-response
- name: OAuthClientResponse
  property_count: 17
  slug: jentic-oauth-client-response
- name: OAuthClientUpdateRequest
  property_count: 6
  slug: jentic-oauth-client-update-request
- name: OAuthGrantListResponse
  property_count: 3
  slug: jentic-oauth-grant-list-response
- name: OAuthSessionContinueRequest
  property_count: 1
  slug: jentic-oauth-session-continue-request
- name: OAuthSessionContinueResponse
  property_count: 1
  slug: jentic-oauth-session-continue-response
- name: OAuth2CreateRequest
  property_count: 12
  slug: jentic-oauth2-create-request
- name: OperationPreviewListResponse
  property_count: 6
  slug: jentic-operation-preview-list-response
- name: Jentic Operation
  property_count: 10
  slug: jentic-operation
- name: OperationSummaryListResponse
  property_count: 3
  slug: jentic-operation-summary-list-response
- name: OverlayConfirmRequest
  property_count: 1
  slug: jentic-overlay-confirm-request
- name: OverlayListResponse
  property_count: 3
  slug: jentic-overlay-list-response
- name: OverlayResponse
  property_count: 16
  slug: jentic-overlay-response
- name: OverlaySubmitRequest
  property_count: 3
  slug: jentic-overlay-submit-request
- name: OverlayUpdateRequest
  property_count: 2
  slug: jentic-overlay-update-request
- name: PermissionListResponse
  property_count: 1
  slug: jentic-permission-list-response
- name: PermissionRuleListResponse
  property_count: 1
  slug: jentic-permission-rule-list-response
- name: PermissionTestRequest
  property_count: 3
  slug: jentic-permission-test-request
- name: PermissionTestResponse
  property_count: 6
  slug: jentic-permission-test-response
- name: PermissionsPatchRequest
  property_count: 2
  slug: jentic-permissions-patch-request
- name: ProviderConfigListResponse
  property_count: 1
  slug: jentic-provider-config-list-response
- name: ProviderConfigResponse
  property_count: 4
  slug: jentic-provider-config-response
- name: ProviderConfigSetRequest
  property_count: 1
  slug: jentic-provider-config-set-request
- name: RegisterRequest
  property_count: 5
  slug: jentic-register-request
- name: RegisterResponse
  property_count: 7
  slug: jentic-register-response
- name: RegistrationStatusResponse
  property_count: 4
  slug: jentic-registration-status-response
- name: RevokeRequest
  property_count: 3
  slug: jentic-revoke-request
- name: SecuritySchemeListResponse
  property_count: 1
  slug: jentic-security-scheme-list-response
- name: ServiceAccountCreateRequest
  property_count: 3
  slug: jentic-service-account-create-request
- name: ServiceAccountListResponse
  property_count: 3
  slug: jentic-service-account-list-response
- name: ServiceAccountResponse
  property_count: 11
  slug: jentic-service-account-response
- name: ServiceAccountScopesRequest
  property_count: 1
  slug: jentic-service-account-scopes-request
- name: ServiceAccountScopesResponse
  property_count: 1
  slug: jentic-service-account-scopes-response
- name: Sigv4CreateRequest
  property_count: 11
  slug: jentic-sigv4-create-request
- name: Sigv4UpdateRequest
  property_count: 11
  slug: jentic-sigv4-update-request
- name: TokenResponse
  property_count: 6
  slug: jentic-token-response
- name: ToolkitAgentListResponse
  property_count: 3
  slug: jentic-toolkit-agent-list-response
- name: ToolkitBindingResponse
  property_count: 4
  slug: jentic-toolkit-binding-response
- name: ToolkitCreateRequest
  property_count: 4
  slug: jentic-toolkit-create-request
- name: ToolkitCreateResponse
  property_count: 3
  slug: jentic-toolkit-create-response
- name: ToolkitCredentialBindRequest
  property_count: 3
  slug: jentic-toolkit-credential-bind-request
- name: ToolkitCredentialBindingResponse
  property_count: 10
  slug: jentic-toolkit-credential-binding-response
- name: ToolkitCredentialListResponse
  property_count: 3
  slug: jentic-toolkit-credential-list-response
- name: ToolkitKeyCreateRequest
  property_count: 2
  slug: jentic-toolkit-key-create-request
- name: ToolkitKeyCreateResponse
  property_count: 2
  slug: jentic-toolkit-key-create-response
- name: ToolkitKeyListResponse
  property_count: 3
  slug: jentic-toolkit-key-list-response
- name: ToolkitKeyResponse
  property_count: 8
  slug: jentic-toolkit-key-response
- name: ToolkitKeyUpdateRequest
  property_count: 3
  slug: jentic-toolkit-key-update-request
- name: ToolkitListResponse
  property_count: 3
  slug: jentic-toolkit-list-response
- name: ToolkitResponse
  property_count: 10
  slug: jentic-toolkit-response
- name: ToolkitUpdateRequest
  property_count: 3
  slug: jentic-toolkit-update-request
- name: UsageResponse
  property_count: 7
  slug: jentic-usage-response
- name: UserCreateRequest
  property_count: 4
  slug: jentic-user-create-request
- name: UserResponse
  property_count: 13
  slug: jentic-user-response
- name: UserUpdateRequest
  property_count: 3
  slug: jentic-user-update-request
- name: VersionResponse
  property_count: 3
  slug: jentic-version-response
- name: Jentic Workflow
  property_count: 10
  slug: jentic-workflow
json_structures:
- name: Jentic Operation Structure
  property_count: 0
  slug: jentic-operation-structure
jsonld:
- class_count: 0
  name: Jentic Context
  property_count: 6
  slug: jentic-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.jentic.com over HTTP; 4 tools listed.
  name: Jentic MCP Server
  slug: jentic
modified: '2026-05-19'
name: Jentic
nav: Providers
network: true
overview: 'Jentic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 37 APIs, including Search API, Access Requests API, Actors API, and 34 more. Tagged areas include AI Agents, Arazzo, OpenAPI, MCP, and Workflows.


  The Jentic catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Jentic''s developer surface includes CLI, authentication, engineering blog, documentation, pricing, signup flow, developer console, and 56 more developer resources.'
plans:
- name: Jentic Plans Pricing
  plan_count: 3
  slug: jentic-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 4
  name: Jentic Rate Limits
  slug: jentic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Jentic — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: jentic-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Jentic API Rules
  rule_count: 14
  severity_counts:
    error: 9
    hint: 0
    info: 0
    warn: 5
  slug: jentic-rules
score:
  band: exemplar
  composite: 68.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 15.1
      score: 28.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.32
  coverage:
    artifact_dirs: 44
    catalog_earned: 70.0
    catalog_earned_first_party: 12.0
    catalog_gap: 45.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 77.9
    developer_ergonomics: 76.2
    discoverability: 68.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 68.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 32
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/jentic/jentic-2026-06-20T183721.png
security:
- kind: authentication
  name: Jentic Authentication
  slug: jentic-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Jentic Domain Security
  slug: jentic-domain-security
  summary_line: TLSv1.2 · DMARC
- kind: trust-center
  name: Jentic Trust Center
  slug: jentic-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 3
skills:
- name: jentic-v1
  slug: jentic-v1
- name: jentic-workflows
  slug: jentic-workflows
- name: jentic
  slug: jentic
slug: jentic
tags:
- AI Agents
- Arazzo
- OpenAPI
- MCP
- Workflows
- Integration
- Agent Runtime
- Standard Agent
- Just In Time Tooling
- Credential Vault
- Agent Governance
- Observability
- API AI Readiness
website: https://jentic.com/
---
