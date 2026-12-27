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
    cli: full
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 63.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 296
  human_in_the_loop: 6
  name: Celigo Agentic Access
  operation_count: 623
  slug: integrator-io-agentic-access
  summary_line: 623 operations · 296 acting · 6 human-in-the-loop
api_count: 54
apis:
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: Endpoints for discovering what the current account has access to. Resolve a bearer token to the account, credential, and user behind it, list the external applications connected to the account, and ma
  name: Celigo Account API
  slug: integrator-io-account-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: 'AI agents are LLM-powered import steps that classify, extract, validate, or generate data within integration flows. They are stored as import resources with `adaptorType: AiAgentImport` and managed vi'
  name: Celigo AI Agents API
  slug: integrator-io-ai-agents-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: 'Proactive alerts define long-runtime thresholds and recipients for flows or whole integrations. Create, list, update, and delete alerts; bulk-update recipients across many alerts; and fetch per-alert '
  name: Celigo Alerts API
  slug: integrator-io-alerts-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: APIM management endpoints for publishing integrator.io APIs, exports, and imports to the APIM platform, retrieving console redirect URLs, and configuring APIM account settings. Most routes require the
  name: Celigo APIM API
  slug: integrator-io-apim-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: 'APIs expose integration logic as HTTP endpoints that external systems can invoke. Two modes: - **Builder** — visual configuration with request/response mapping, routing, and transformations - **Script'
  name: Celigo APIs API
  slug: integrator-io-apis-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: 'API for managing async helper resources in Celigo. Async helpers define how integrator.io polls an external system''s asynchronous job API: submitting a request, checking its status until completion, a'
  name: Celigo Async Helpers API
  slug: integrator-io-async-helpers-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: Audit logs are an append-only record of every configuration change and account event in Celigo. Each entry captures the user an action is recorded under and what sent it, what resource was affected, w
  name: Celigo Audit Logs API
  slug: integrator-io-audit-logs-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: Celigo-published BarTender (`.btw`) label templates synced daily from BarTender Cloud. List unique names, load selected template details and lookup-cache field mappings, or download a published `.btw`
  name: Celigo BarTender Templates API
  slug: integrator-io-bartender-templates-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: Connections are reusable authentication and connectivity resources that let integrations communicate securely with external systems — databases, APIs, file servers, and cloud applications. Each connec
  name: Celigo Connections API
  slug: integrator-io-connections-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: API for managing Integration App connectors and their licenses. **These endpoints are only available to Celigo Partners.** Connectors are packaged integration applications (e.g. "Shopify – NetSuite Co
  name: Celigo Connectors API
  slug: integrator-io-connectors-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: API for managing EDI profiles in Celigo. EDI profiles define the interchange envelope configuration for EDI X12, EDIFACT, and TRADACOMS document exchange between trading partners. They contain the con
  name: Celigo EDI Profiles API
  slug: integrator-io-edi-profiles-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: Query the EDI transaction log surfaced by the B2B Manager dashboard. Each record represents a single EDI document (one X12 transaction set or one EDIFACT message) that was processed through a Celigo f
  name: Celigo EDI Transactions API
  slug: integrator-io-edi-transactions-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: End users are people who consume an account's MCP servers without getting workspace access — they sign in through MCP OAuth, optionally via an external IdP. Use these endpoints to invite end users (si
  name: Celigo End Users API
  slug: integrator-io-end-users-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: Environments partition a Celigo account into separate, isolated spaces. Each environment has its own users, integrations, connections, and flows, functioning like independent accounts under a single l
  name: Celigo Environments API
  slug: integrator-io-environments-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: Event reports capture flow execution event data over a time window and produce a downloadable CSV once generation completes. Use them for compliance auditing, SLA reporting, and bulk error analysis. T
  name: Celigo Event Reports API
  slug: integrator-io-event-reports-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: 'Exports retrieve data from source systems — on a schedule, in delta mode, in real time, on demand, or as a file/blob transfer — package the results into ≤ 5-MB pages, and pass each page to downstream '
  name: Celigo Exports API
  slug: integrator-io-exports-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: Submit an EDI specification PDF (X12 or EDIFACT) and receive parsing and/or generation File Definition Rules JSON. Submit endpoints take the PDF as a `multipart/form-data` file part (or the legacy bas
  name: Celigo File Definition Rules API
  slug: integrator-io-file-definition-rules-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: File definitions describe the structure and parsing rules for structured files (CSV, fixed-width, EDI X12, EDI EDIFACT, EDI TRADACOMS). Exports and imports that process file-based data reference a fil
  name: Celigo File Definitions API
  slug: integrator-io-file-definitions-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: Each environment can run a Celigo-hosted SFTP file server. Enabling it claims a permanent `identifier` that becomes part of every partner login (`<username>@<identifier>`) and exposes the shared endpo
  name: Celigo File Server API
  slug: integrator-io-file-server-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: Celigo Storage is managed file storage built into integrator.io for staging files between flows and giving integrations persistent files to work with. Organize content into files and folders, transfer
  name: Celigo File Storage API
  slug: integrator-io-file-storage-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: Flows orchestrate how data moves between systems. A flow chains one or more page generators (exports that produce records) into a pipeline of page processors (lookups and imports), with optional route
  name: Celigo Flows API
  slug: integrator-io-flows-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: Groups bundle roles and resource grants so end-user access can be managed collectively. End users receive a group's access through membership, added manually or synced from an identity provider (group
  name: Celigo Groups API
  slug: integrator-io-groups-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: Guardrails are safety and compliance checks that evaluate data flowing through integrations — detecting PII, moderating content, or applying custom AI-powered rules. Guardrails are import resources wi
  name: Celigo Guardrails API
  slug: integrator-io-guardrails-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: HTTP Connector Endpoints define the individual API operations (method + URI) available under an HTTP Connector Resource. Each endpoint specifies its HTTP method, relative URI template, query/path para
  name: Celigo HTTP Connector Endpoints API
  slug: integrator-io-http-connector-endpoints-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: 'HTTP Connector Resources are the logical API groupings (for example "Account", "Contact", "Order") inside an HTTP Connector. Each resource belongs to one connector, is available in one or more of its '
  name: Celigo HTTP Connector Resources API
  slug: integrator-io-http-connector-resources-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: 'HTTP Connectors define reusable API frameworks — base URIs, versioning strategies, authentication presets, and supported-by rules — that HTTP connections, iClients, imports, and exports inherit. Each '
  name: Celigo HTTP Connectors API
  slug: integrator-io-http-connectors-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: iClients are shared OAuth 2.0 credential stores that hold client IDs, secrets, and token-endpoint configuration for a specific application or provider. Multiple connections can reference the same iCli
  name: Celigo I Clients API
  slug: integrator-io-iclients-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: Imports deliver data to destination systems. An import receives pages of records from upstream flow steps, applies field mappings and transformations, and writes the results to the target application,
  name: Celigo Imports API
  slug: integrator-io-imports-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: Integrations are the top-level containers that group flows, connections, exports, imports, and other resources into a logical unit. Each integration appears as a tile on the Celigo Home page. Two flav
  name: Celigo Integrations API
  slug: integrator-io-integrations-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: Jobs are read-only records of flow, export, and import executions, created by the platform whenever a run occurs. A parent flow job aggregates the run's counters while child export/import jobs carry p
  name: Celigo Jobs API
  slug: integrator-io-jobs-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: A knowledge base is a named set of PDF files, indexed for retrieval by the AI agents and guardrails that list it in `attachedKnowledgeBaseIds`. Files are uploaded to Storage first, then linked here; l
  name: Celigo Knowledge bases API
  slug: integrator-io-knowledge-bases-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: Lookup caches are in-memory key-value stores used during flow execution for fast lookups, deduplication, and cross-reference resolution. Lookup caches are account-level resources — they are not scoped
  name: Celigo Lookup Caches API
  slug: integrator-io-lookup-caches-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: 'Browse Celigo marketplace content. The marketplace contains two types of entries: - **Integration Apps** — licensed, Celigo-built connectors (e.g. Shopify–NetSuite) that install with managed updates. '
  name: Celigo Marketplace API
  slug: integrator-io-marketplace-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: MCP OAuth providers are reusable OAuth 2.0 configurations referenced by MCP servers. Each provider holds an issuer URL, audience, optional scopes, and optional introspection settings. Multiple MCP ser
  name: Celigo MCP OAuth Providers API
  slug: integrator-io-mcp-oauth-providers-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: Every account environment that has an MCP account alias has a registry at `https://api.integrator.io/mcp/{accountAlias}/registry` (the region's API host for EU / AU / CA) — one URL that lists the envi
  name: Celigo MCP Registry API
  slug: integrator-io-mcp-registry-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: MCP servers expose integration tools and builder-mode APIs as MCP-compatible endpoints consumed by AI agents and MCP clients. Each server has a unique `relativeURI`, a collection of tools and APIs (ea
  name: Celigo MCP Servers API
  slug: integrator-io-mcp-servers-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: Network policies are named IP allow and deny lists that control where API tokens, MCP servers, webhook listeners, and users may connect from. A policy takes effect only once it is assigned — through `
  name: Celigo Network Policies API
  slug: integrator-io-network-policies-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: Notification subscriptions control which users receive alerts for resource-level events (errors, status changes, schema drift, completions) on flows, connections, integrations, and syncs. Each subscri
  name: Celigo Notifications API
  slug: integrator-io-notifications-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: An on-premise agent group is an ordered set of agents that can each reach the same systems. A connection binds either `_agentId` (one agent) or `_agentGroupId` (a group) — never both. When a connectio
  name: Celigo On-premise agent groups API
  slug: integrator-io-on-premise-agent-groups-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: On-premise agents are software programs installed on a local server that establish a secure tunnel back to integrator.io. Connections configured with an `_agentId` route traffic through the agent, ena
  name: Celigo On-premise Agents API
  slug: integrator-io-on-premise-agents-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: Stateless data transformation processors that convert between raw formats (XML, CSV, EDI) and structured JSON. Parsers accept raw data and return JSON records; generators accept JSON and produce forma
  name: Celigo Parsers & Generators API
  slug: integrator-io-parsers-generators-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: 'Read and update the currently-authenticated user''s profile, including display name, email, timezone, and notification preferences. ## Preferences schema {% openapi-schemas spec="profile" schemas="Pref'
  name: Celigo Profile API
  slug: integrator-io-profile-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: The recycle bin holds soft-deleted resources for 30 days before automatic permanent purge. During this window, resources can be inspected, restored individually or with dependents (cascade restore), o
  name: Celigo Recycle Bin API
  slug: integrator-io-recycle-bin-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: 'Roles are named, reusable bundles of resource grants. Assign them to end users directly or pin them to groups; their grants are compiled into each member''s effective access. ## Role schema {% openapi-'
  name: Celigo Roles API
  slug: integrator-io-roles-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: 'Scripts are reusable JavaScript functions that extend integration behavior. Use them as hooks in flows, logic in APIs and tools, or prompts in AI agents. ## Script schema {% openapi-schemas spec="scri'
  name: Celigo Scripts API
  slug: integrator-io-scripts-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: 'Stacks are execution environments that run custom extension code for integrations. Two types are supported: **server** (self-hosted) and **lambda** (AWS Lambda). A stack can be shared with other integ'
  name: Celigo Stacks API
  slug: integrator-io-stacks-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: Key-value state store for persisting JSON objects or arrays across flow runs. Common use cases include tracking sequence numbers, storing cursors for delta syncs, caching lookup values, and passing st
  name: Celigo State API
  slug: integrator-io-state-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: Storage Query runs a single read-only SQL `SELECT` over CSV, JSON, NDJSON, and Parquet files held in Celigo Storage. A file or folder is referenced by its storage path, written where a table name woul
  name: Celigo Storage Query API
  slug: integrator-io-storage-query-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: 'Subscription (license) information and entitlement usage for the current account, including plan details, feature limits, and consumption metrics. ## License schema {% openapi-schemas spec="subscripti'
  name: Celigo Subscription & Entitlements API
  slug: integrator-io-subscription-entitlements-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: Every sync run produces a read-only sync job that tracks extraction, loading, and error counts across the sync's tables. Use these endpoints to trigger runs, monitor job progress and per-table familie
  name: Celigo Sync Jobs API
  slug: integrator-io-sync-jobs-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: Syncs continuously replicate data from source applications into a data warehouse. A sync belongs to an integration and pairs a source connection with a destination database/schema; its **datasets** ch
  name: Celigo Syncs API
  slug: integrator-io-syncs-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: 'API for managing the account-level tag catalog. Tags are short-code labels that can be applied to flow-step errors for classification and triage. ## Tag schema {% openapi-schemas spec="tag" schemas="T'
  name: Celigo Tags API
  slug: integrator-io-tags-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: 'Templates are pre-built integration configurations that Partners publish to the Celigo marketplace for other users to install. The template lifecycle is: create → upload zip (via `GET /v1/s3SignedURL`'
  name: Celigo Templates API
  slug: integrator-io-templates-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: 'Tools are reusable processing units within integrations that encapsulate input transformation, conditional routing, output mapping, and data enrichment logic behind an input/output contract. They can '
  name: Celigo Tools API
  slug: integrator-io-tools-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: 'Topics are durable event streams that decouple the flows that publish messages from the flows that consume them: a topic import step (or `POST /v1/topics/{_id}/publish`) appends messages, each subscri'
  name: Celigo Topics API
  slug: integrator-io-topics-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: Trading partner connectors are reusable templates for onboarding EDI trading partners. Each connector defines pre-configured field values and fields the user must set for connections, exports, imports
  name: Celigo Trading Partner Connectors API
  slug: integrator-io-trading-partner-connectors-api
- baseURL: https://api.integrator.io
  baseurl_source: declared
  description: 'Manage user access to a Celigo account. Each record represents a user''s access grant, including their access level and invitation status. Access is controlled at two levels: - **accessLevel** — accoun'
  name: Celigo Users API
  slug: integrator-io-users-api
artifact_total: 189
asyncapis:
- description: ''
  name: Integrator Io Webhooks
  slug: integrator-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/integrator-io/agentic-access/integrator-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/integrator-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/integrator-io/rate-limits/integrator-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/integrator-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/integrator-io/plans/integrator-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/integrator-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/integrator-io/rules/integrator-io-rules.yml
  title: ''
  type: Spectral
  url: rules/integrator-io-rules.yml
- group: design
  href: https://artifacts.apis.io/integrator-io/json-ld/integrator-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/integrator-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/integrator-io/vocabulary/integrator-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/integrator-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/integrator-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/integrator-io/asyncapi/integrator-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/integrator-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/integrator-io/data-model/integrator-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/integrator-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/integrator-io/cli/integrator-io-cli.yml
  title: ''
  type: CLI
  url: cli/integrator-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/integrator-io/changelog/integrator-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/integrator-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/integrator-io/conventions/integrator-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/integrator-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/integrator-io/sandbox/integrator-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/integrator-io-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/integrator-io/lifecycle/integrator-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/integrator-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/integrator-io/lifecycle/integrator-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/integrator-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/integrator-io/errors/integrator-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/integrator-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/integrator-io/errors/integrator-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/integrator-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/integrator-io/conformance/integrator-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/integrator-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/integrator-io/overlays/integrator-io-ai-agent-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/integrator-io-ai-agent-overlay.yaml
- group: build
  href: https://artifacts.apis.io/integrator-io/mcp/integrator-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/integrator-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/integrator-io/mcp/integrator-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/integrator-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/integrator-io/well-known/integrator-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/integrator-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/integrator-io/hosts/integrator-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/integrator-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/integrator-io/integrations/integrator-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/integrator-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/integrator-io/vendors/integrator-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/integrator-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/integrator-io/packages/integrator-io-packages.yml
  title: ''
  type: SDKs
  url: packages/integrator-io-packages.yml
- group: build
  href: https://artifacts.apis.io/integrator-io/packages/integrator-io-packages.yml
  title: ''
  type: Packages
  url: packages/integrator-io-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.celigo.com/api/getting-started
- group: auth
  href: https://artifacts.apis.io/integrator-io/authentication/integrator-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/integrator-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/integrator-io/security/integrator-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/integrator-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://integrator.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.celigo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.celigo.com/hc/en-us
- group: docs
  title: ''
  type: APIReference
  url: https://developer.celigo.com/api
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.celigo.com/changelog
- group: operate
  title: ''
  type: Support
  url: https://docs.celigo.com/hc/en-us/requests/new
- group: company
  title: ''
  type: Blog
  url: https://www.celigo.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.celigo.com/platform/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.celigo.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/celigo
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.celigo.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.celigo.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.celigo.com/privacy/
- group: commercial
  title: ''
  type: Legal
  url: https://www.celigo.com/legal/
- group: operate
  title: ''
  type: Contact
  url: https://www.celigo.com/contact-us/
- group: operate
  title: ''
  type: Community
  url: https://connective.celigo.com/
- group: learn
  title: ''
  type: Training
  url: https://training.celigo.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/celigo-inc
- group: company
  title: ''
  type: CompanyWebsite
  url: https://www.celigo.com/
created: '2026-12-25'
description: Celigo is an integration platform-as-a-service (iPaaS) company whose platform, integrator.io, lets businesses build, run and govern automations that connect SaaS applications, ERPs, databases, data and AI workflows. Its developer platform documents the Celigo REST API for managing integrations, flows, connections, exports and imports, alongside a Celigo CLI, a hosted Celigo Platform MCP server, and a changelog.
image: https://www.celigo.com/wp-content/uploads/2024/05/celigo-logo-white-on-black-square.jpg
json_schemas:
- name: AccessTokenResponse
  property_count: 1
  slug: integrator-io-access-token-response
- name: AgentGroup
  property_count: 9
  slug: integrator-io-agent-group
- name: Agent
  property_count: 14
  slug: integrator-io-agent
- name: AiAgent
  property_count: 30
  slug: integrator-io-ai-agent
- name: AlertBulkRecipientsFailed
  property_count: 1
  slug: integrator-io-alert-bulk-recipients-failed
- name: AlertBulkRecipientsRequest
  property_count: 4
  slug: integrator-io-alert-bulk-recipients-request
- name: AlertCreateRequest
  property_count: 5
  slug: integrator-io-alert-create-request
- name: Alert
  property_count: 12
  slug: integrator-io-alert
- name: AlertUpdateRequest
  property_count: 2
  slug: integrator-io-alert-update-request
- name: ApiLogDataRequest
  property_count: 4
  slug: integrator-io-api-log-data-request
- name: ApiLogDetail
  property_count: 6
  slug: integrator-io-api-log-detail
- name: API
  property_count: 25
  slug: integrator-io-api
- name: ApimApisListResponse
  property_count: 1
  slug: integrator-io-apim-apis-list-response
- name: ApisUsageEnvironmentsResponse
  property_count: 1
  slug: integrator-io-apis-usage-environments-response
- name: ApisUsageResponse
  property_count: 2
  slug: integrator-io-apis-usage-response
- name: ApplicationsResponse
  property_count: 1
  slug: integrator-io-applications-response
- name: AsyncHelperRequest
  property_count: 3
  slug: integrator-io-async-helper-request
- name: AsyncHelper
  property_count: 11
  slug: integrator-io-async-helper
- name: AuditDownloadRequest
  property_count: 7
  slug: integrator-io-audit-download-request
- name: AuditEntry
  property_count: 11
  slug: integrator-io-audit-entry
- name: AuditQueryFilters
  property_count: 4
  slug: integrator-io-audit-query-filters
- name: BarTenderTemplateCatalog
  property_count: 4
  slug: integrator-io-bar-tender-template-catalog
- name: BulkInviteResponse
  property_count: 2
  slug: integrator-io-bulk-invite-response
- name: BulkMoveResults
  property_count: 1
  slug: integrator-io-bulk-move-results
- name: ChatRequest
  property_count: 1
  slug: integrator-io-chat-request
- name: ChatStreamEvent
  property_count: 2
  slug: integrator-io-chat-stream-event
- name: CloneRequest
  property_count: 3
  slug: integrator-io-clone-request
- name: ConnectionMetadataRequest
  property_count: 3
  slug: integrator-io-connection-metadata-request
- name: Connection
  property_count: 50
  slug: integrator-io-connection
- name: Connector
  property_count: 31
  slug: integrator-io-connector
- name: DependencyResponse
  property_count: 0
  slug: integrator-io-dependency-response
- name: DocumentTypesResponse
  property_count: 1
  slug: integrator-io-document-types-response
- name: EDIProfile
  property_count: 38
  slug: integrator-io-ediprofile
- name: EDITransaction
  property_count: 27
  slug: integrator-io-editransaction
- name: EDITransactionsDownloadRequest
  property_count: 5
  slug: integrator-io-editransactions-download-request
- name: EDITransactionsQueryRequest
  property_count: 27
  slug: integrator-io-editransactions-query-request
- name: EDITransactionsQueryResponse
  property_count: 9
  slug: integrator-io-editransactions-query-response
- name: EDITransactionsSearchRequest
  property_count: 10
  slug: integrator-io-editransactions-search-request
- name: EDITransactionsSearchResponse
  property_count: 8
  slug: integrator-io-editransactions-search-response
- name: EffectiveAccess
  property_count: 7
  slug: integrator-io-effective-access
- name: EndUser
  property_count: 21
  slug: integrator-io-end-user
- name: Environment
  property_count: 10
  slug: integrator-io-environment
- name: EventReportCreateRequest
  property_count: 4
  slug: integrator-io-event-report-create-request
- name: EventReport
  property_count: 14
  slug: integrator-io-event-report
- name: EventReportSignedUrlResponse
  property_count: 1
  slug: integrator-io-event-report-signed-url-response
- name: ExecutionLogDataResponse
  property_count: 2
  slug: integrator-io-execution-log-data-response
- name: ExportPreviewResponse
  property_count: 6
  slug: integrator-io-export-preview-response
- name: Export
  property_count: 73
  slug: integrator-io-export
- name: FdrSubmitRequest
  property_count: 2
  slug: integrator-io-fdr-submit-request
- name: FdrSubmitUpload
  property_count: 2
  slug: integrator-io-fdr-submit-upload
- name: FileDefinitionGenerationJob
  property_count: 7
  slug: integrator-io-file-definition-generation-job
- name: FileDefinitionParsingJob
  property_count: 7
  slug: integrator-io-file-definition-parsing-job
- name: FileDefinitionRulesResult
  property_count: 4
  slug: integrator-io-file-definition-rules-result
- name: FileDefinition
  property_count: 22
  slug: integrator-io-file-definition
- name: FileServerAccountCreateRequest
  property_count: 4
  slug: integrator-io-file-server-account-create-request
- name: FileServerAccount
  property_count: 13
  slug: integrator-io-file-server-account
- name: FileServerAccountSshKeyRequest
  property_count: 2
  slug: integrator-io-file-server-account-ssh-key-request
- name: FileServerAccountUpdateRequest
  property_count: 4
  slug: integrator-io-file-server-account-update-request
- name: FileServerRequest
  property_count: 2
  slug: integrator-io-file-server-request
- name: FileServer
  property_count: 9
  slug: integrator-io-file-server
- name: FlowRunsStatsRequest
  property_count: 7
  slug: integrator-io-flow-runs-stats-request
- name: FlowRunsStatsResponse
  property_count: 2
  slug: integrator-io-flow-runs-stats-response
- name: FlowStepRequestResponse
  property_count: 5
  slug: integrator-io-flow-step-request-response
- name: FlowStepRetryData
  property_count: 10
  slug: integrator-io-flow-step-retry-data
- name: GroupRequest
  property_count: 7
  slug: integrator-io-group-request
- name: Group
  property_count: 12
  slug: integrator-io-group
- name: Guardrail
  property_count: 19
  slug: integrator-io-guardrail
- name: HTTPConnectorCatalogResponse
  property_count: 3
  slug: integrator-io-httpconnector-catalog-response
- name: HTTPConnectorEndpoint
  property_count: 18
  slug: integrator-io-httpconnector-endpoint
- name: HTTPConnectorResource
  property_count: 13
  slug: integrator-io-httpconnector-resource
- name: HTTPConnector
  property_count: 28
  slug: integrator-io-httpconnector
- name: iClient
  property_count: 25
  slug: integrator-io-i-client
- name: ImportPreviewResponse
  property_count: 3
  slug: integrator-io-import-preview-response
- name: ImportRecordResult
  property_count: 7
  slug: integrator-io-import-record-result
- name: Import
  property_count: 71
  slug: integrator-io-import
- name: InstallerSignedUrlResponse
  property_count: 1
  slug: integrator-io-installer-signed-url-response
- name: Integration
  property_count: 39
  slug: integrator-io-integration
- name: JobFilesSignedUrlRequest
  property_count: 1
  slug: integrator-io-job-files-signed-url-request
- name: Job
  property_count: 43
  slug: integrator-io-job
- name: JobsCurrentRequest
  property_count: 5
  slug: integrator-io-jobs-current-request
- name: JobsCurrentResponse
  property_count: 2
  slug: integrator-io-jobs-current-response
- name: KnowledgeBaseFile
  property_count: 13
  slug: integrator-io-knowledge-base-file
- name: KnowledgeBaseHealth
  property_count: 15
  slug: integrator-io-knowledge-base-health
- name: KnowledgeBase
  property_count: 8
  slug: integrator-io-knowledge-base
- name: LicenseCreateRequest
  property_count: 3
  slug: integrator-io-license-create-request
- name: License
  property_count: 6
  slug: integrator-io-license
- name: ListItem
  property_count: 15
  slug: integrator-io-list-item
- name: LookupCache
  property_count: 15
  slug: integrator-io-lookup-cache
- name: ManageApiCreateRequest
  property_count: 4
  slug: integrator-io-manage-api-create-request
- name: ManageApiResponse
  property_count: 8
  slug: integrator-io-manage-api-response
- name: ManageApiUpdateRequest
  property_count: 3
  slug: integrator-io-manage-api-update-request
- name: MappingPreviewRequest
  property_count: 3
  slug: integrator-io-mapping-preview-request
- name: MappingPreviewResponse
  property_count: 2
  slug: integrator-io-mapping-preview-response
- name: OpenApiSpecPublishRequest
  property_count: 1
  slug: integrator-io-open-api-spec-publish-request
- name: OpenApiSpecPublishResponse
  property_count: 4
  slug: integrator-io-open-api-spec-publish-response
- name: PageProcessorsPreviewRequest
  property_count: 6
  slug: integrator-io-page-processors-preview-request
- name: PatchRequest
  property_count: 4
  slug: integrator-io-patch-request
- name: PreviewCompareResult
  property_count: 6
  slug: integrator-io-preview-compare-result
- name: PreviewRequest
  property_count: 2
  slug: integrator-io-preview-request
- name: Request-3
  property_count: 6
  slug: integrator-io-request-3
- name: Request
  property_count: 2
  slug: integrator-io-request
- name: ResourceEndpointDetail
  property_count: 9
  slug: integrator-io-resource-endpoint-detail
- name: Revision
  property_count: 18
  slug: integrator-io-revision
- name: SharedAccount
  property_count: 12
  slug: integrator-io-shared-account
- name: SignedUrlResponse
  property_count: 2
  slug: integrator-io-signed-url-response
- name: SObjectTypeDetail
  property_count: 14
  slug: integrator-io-sobject-type-detail
- name: SObjectType
  property_count: 28
  slug: integrator-io-sobject-type
- name: Stack
  property_count: 5
  slug: integrator-io-stack
- name: StackShare
  property_count: 4
  slug: integrator-io-stack-share
- name: StorageActivityEntry
  property_count: 14
  slug: integrator-io-storage-activity-entry
- name: StorageActivityFilters
  property_count: 10
  slug: integrator-io-storage-activity-filters
- name: StorageAuditEntry
  property_count: 9
  slug: integrator-io-storage-audit-entry
- name: StorageItem
  property_count: 20
  slug: integrator-io-storage-item
- name: TokenInfo
  property_count: 5
  slug: integrator-io-token-info
- name: Topic
  property_count: 15
  slug: integrator-io-topic
- name: Usage
  property_count: 8
  slug: integrator-io-usage
- name: VirtualChatRequest
  property_count: 2
  slug: integrator-io-virtual-chat-request
jsonld:
- class_count: 120
  name: Integrator Io Context
  property_count: 428
  slug: integrator-io-context
layout: provider
mcp_servers:
- description: Celigo Platform MCP is a hosted, remote MCP server (Streamable HTTP) that lets an AI agent read, build, run and troubleshoot integrator.io integrations. It wraps the Celigo REST API with agent-tuned t
  name: Celigo Platform MCP
  slug: celigo-platform-mcp
modified: '2026-12-25'
name: Celigo
nav: Providers
network: true
overview: 'Celigo publishes 54 API contracts, indexed on the [APIs.io](https://apis.io/) network as 57 APIs, including Account API, AI Agents API, Alerts API, and 54 more. Tagged areas include Company, iPaaS, Integration, Automation, and Workflows.


  The Celigo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Celigo''s developer surface includes CLI, changelog, sandbox, getting-started guide, authentication, documentation, API reference, and 42 more developer resources.'
plans:
- name: Celigo Plans Pricing
  plan_count: 3
  slug: integrator-io-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 3
  name: Celigo Rate Limits
  slug: integrator-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Celigo API Rules
  rule_count: 66
  severity_counts:
    error: 41
    hint: 0
    info: 6
    warn: 19
  slug: integrator-io-rules
score:
  band: exemplar
  composite: 74.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.46
      facet: regulatory
      mean: 15.1
      score: 24.8
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 67.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.78
  coverage:
    artifact_dirs: 30
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 48.9
    contract_governance: 35.6
    contract_quality: 81.9
    developer_ergonomics: 80.8
    discoverability: 73.3
    operational_transparency: 76.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 57
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 61.1
security:
- kind: authentication
  name: Celigo Authentication
  slug: integrator-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Celigo Domain Security
  slug: integrator-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: build-a-flow
  slug: integrator-io-build-a-flow
  url: https://artifacts.apis.io/integrator-io/skills/integrator-io-build-a-flow.md
- name: install-a-marketplace-template
  slug: integrator-io-install-a-marketplace-template
  url: https://artifacts.apis.io/integrator-io/skills/integrator-io-install-a-marketplace-template.md
- name: manage-lookup-cache-data
  slug: integrator-io-manage-lookup-cache-data
  url: https://artifacts.apis.io/integrator-io/skills/integrator-io-manage-lookup-cache-data.md
- name: manage-storage-files
  slug: integrator-io-manage-storage-files
  url: https://artifacts.apis.io/integrator-io/skills/integrator-io-manage-storage-files.md
- name: run-a-flow-and-inspect-the-run
  slug: integrator-io-run-a-flow-and-inspect-the-run
  url: https://artifacts.apis.io/integrator-io/skills/integrator-io-run-a-flow-and-inspect-the-run.md
- name: triage-flow-errors
  slug: integrator-io-triage-flow-errors
  url: https://artifacts.apis.io/integrator-io/skills/integrator-io-triage-flow-errors.md
slug: integrator-io
tags:
- Company
- iPaaS
- Integration
- Automation
- Workflows
- Enterprise
- Artificial Intelligence
- MCP
website: https://integrator.io/
---
