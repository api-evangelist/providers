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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 63.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 104
  human_in_the_loop: 4
  name: Improvado Agentic Access
  operation_count: 190
  slug: improvado-agentic-access
  summary_line: 190 operations · 104 acting · 4 human-in-the-loop
api_count: 2
apis:
- description: Hosted, remote Model Context Protocol server exposing Improvado's marketing data platform to any MCP client (Claude, ChatGPT/Codex, Gemini CLI, Antigravity, Cursor) as published tools across categorie
  name: Improvado Customer MCP
  slug: improvado-customer-mcp
- baseURL: https://embedded.improvado.io
  baseurl_source: declared
  description: Manage connection accounts from which data is extracted. Accounts represent specific accounts within a data source platform. Each account is associated with a connection and can have multiple extracts
  name: Improvado Accounts API
  phrasing_intents:
  - id: api_v3_connection_accounts_list
    intent: List accounts for a connection (v3)
    question: Which account IDs can I use for a recipe with the v3 API?
  - id: api_v3_connection_accounts_update
    intent: Update many connection accounts (v3)
    question: Can I update several connection accounts at once with the v3 API?
  - id: api_v3_1_connection_accounts_list
    intent: List a connection's accounts (v3.1)
    question: Which account IDs does the v3.1 recipe endpoint accept?
  - id: api_v3_connection_account_update
    intent: Enable an account for embedded extraction
    question: How do I allow embedded extraction on one account?
  phrasing_ops: 4
  slug: improvado-accounts-api
- baseURL: https://embedded.improvado.io
  baseurl_source: declared
  description: Authentication and authorization endpoints for the Improvado Embedded API. Authentication supports Basic Auth (username:password) for initial token creation, then Bearer tokens for workspace-scoped op
  name: Improvado Authentication API
  phrasing_intents:
  - id: api_v3_token_create
    intent: Create an access token
    question: How do I get an access token to call the workspace API?
  phrasing_ops: 1
  slug: improvado-authentication-api
- baseURL: https://embedded.improvado.io
  baseurl_source: declared
  description: Deploy and operate automated recipes through the v3.1 API. An automated recipe turns a template into a SQL view in your workspace destination, built from the extractions the template needs. **Deployin
  name: Improvado Automated Recipes API
  phrasing_intents:
  - id: api_v3_1_automated_recipe_templates_list
    intent: List automated recipe templates
    question: Which recipe templates can my agency deploy through the API?
  - id: api_v3_1_automated_recipe_templates_retrieve
    intent: Get an automated recipe template
    question: What output columns does a recipe template produce?
  - id: api_v3_1_automated_recipes_list
    intent: List automated recipes
    question: Which automated recipes are failing in my workspace?
  - id: api_v3_1_automated_recipes_create
    intent: Create an automated recipe
    question: How do I create an empty recipe from a template through the API?
  - id: api_v3_1_automated_recipes_retrieve
    intent: Get an automated recipe
    question: Has my recipe finished building yet?
  - id: api_v3_1_automated_recipes_update
    intent: Configure an automated recipe
    question: How do I connect a recipe to data sources and accounts?
  - id: api_v3_1_automated_recipes_destroy
    intent: Delete an automated recipe
    question: How do I delete an automated recipe?
  - id: api_v3_1_automated_recipes_build
    intent: Start a recipe build
    question: How do I kick off a build of a configured recipe?
  phrasing_ops: 10
  slug: improvado-automated-recipes-api
- baseURL: https://embedded.improvado.io
  baseurl_source: declared
  description: Manage connections to data sources for authentication and data access. Connections handle authentication with data sources and maintain the credentials needed for data extraction. Connections are typi
  name: Improvado Data source connections API
  phrasing_intents:
  - id: api_v3_datasource_connections_list
    intent: List connections for a data source
    question: Which connections exist for a given data source in my workspace?
  - id: api_v3_datasource_connection_delete
    intent: Delete a data source connection
    question: How do I delete a connection to a data source?
  - id: api_v3_datasource_external_auth_links_create
    intent: Generate external auth links for a data source
    question: How can an agency request credentials from a client without giving them workspace access?
  - id: api_v3_datasource_external_auth_links_list
    intent: List external auth links for a data source
    question: Which external authentication links have been generated for a data source?
  - id: api_v3_datasource_external_auth_links_revoke
    intent: Revoke an external auth link
    question: Can I stop an external user from authenticating a data source with a link?
  - id: api_v3_connection_delete
    intent: Delete a connection by connection ID
    question: How do I delete a connection using its connection ID?
  phrasing_ops: 6
  slug: improvado-data-source-connections-api
- baseURL: https://embedded.improvado.io
  baseurl_source: declared
  description: Browse and configure available data sources for extraction. Data sources represent the marketing platforms, advertising networks, analytics tools, and other systems from which Improvado can extract da
  name: Improvado Data sources API
  phrasing_intents:
  - id: api_v3_datasources_list
    intent: List data sources available to connect to
    question: Which data sources can I connect to for data extraction?
  phrasing_ops: 1
  slug: improvado-data-sources-api
- baseURL: https://embedded.improvado.io
  baseurl_source: declared
  description: Manage data tables where extracted data is stored and organized. Data tables serve as centralized storage for extracted data. All extractions created from the same extract template are stored in the s
  name: Improvado Data tables API
  phrasing_intents:
  - id: api_v3_data_tables_list
    intent: List data tables
    question: Which data tables are available for delivery?
  - id: api_v3_data_table_detail
    intent: Get a data table's fields
    question: Which fields does a data table include, and which can I edit?
  - id: api_v3_data_table_update
    intent: Select which fields a data table delivers
    question: How do I choose which fields a data table delivers?
  phrasing_ops: 3
  slug: improvado-data-tables-api
- baseURL: https://embedded.improvado.io
  baseurl_source: declared
  description: 'Configure and manage connections to destinations for data loading. Destination connections define how and where data should be loaded within a destination system. They include: - Authentication creden'
  name: Improvado Destination connections API
  phrasing_intents:
  - id: api_v3_destination_connections_list
    intent: List connections to a destination
    question: Which connections are configured for a given destination?
  - id: api_v3_destination_connection_create
    intent: Create a connection to a destination
    question: How do I connect a destination like S3 to Improvado?
  - id: api_v3_destination_connection_retrieve
    intent: Get a destination connection
    question: What are the settings of one destination connection?
  - id: api_v3_destination_connection_update
    intent: Turn load-on-new-tables on or off for a connection
    question: Can I stop creating loads for new tables on a destination connection?
  - id: api_v3_destination_connection_update_params
    intent: Update a destination connection's parameters
    question: Can I change just one setting on a destination connection?
  - id: api_v3_destination_connection_recheck
    intent: Check a destination connection's credentials
    question: How do I verify that a destination connection's credentials still work?
  phrasing_ops: 6
  slug: improvado-destination-connections-api
- baseURL: https://embedded.improvado.io
  baseurl_source: declared
  description: 'Manage available destination options where Improvado can load your data. Destinations represent the target systems where extracted and transformed data is loaded, including: - Data warehouses (Snowfla'
  name: Improvado Destinations API
  phrasing_intents:
  - id: api_v3_destinations_list
    intent: List data destinations
    question: Which destinations can I load data into?
  phrasing_ops: 1
  slug: improvado-destinations-api
- baseURL: https://embedded.improvado.io
  baseurl_source: declared
  description: 'Work with predefined templates that define what data to extract from a data source. Extract templates are blueprints that specify: - Available fields from a data source - Default extraction settings a'
  name: Improvado Extraction templates API
  phrasing_intents:
  - id: api_v3_datasource_extract_templates_list
    intent: List extraction templates for a datasource
    question: Which extraction templates are available for a given datasource?
  - id: api_v3_datasource_extract_templates_create
    intent: Create a custom extraction template
    question: How do I create a custom extraction template from a global one?
  - id: api_v3_datasource_extract_template_retrieve
    intent: Get a datasource extraction template
    question: What fields and schedule does a specific extraction template use?
  - id: api_embedded_v3_extract_template_retrieve
    intent: Check if a template is a wide report
    question: Is a given extraction template a wide report template?
  - id: api_embedded_v3_extract_template_preview_create
    intent: Preview data a template would extract
    question: What would a template extract for my accounts before I create the extract?
  - id: api_embedded_v3_extract_template_validation_create
    intent: Validate template settings before creating an extract
    question: Will my chosen fields and accounts work with a template before I create the extract?
  - id: api_embedded_v3_custom_setting_options_create
    intent: Load options for a dynamic custom setting
    question: What values can I pick for a dynamic custom setting in a template?
  phrasing_ops: 7
  slug: improvado-extraction-templates-api
- baseURL: https://embedded.improvado.io
  baseurl_source: declared
  description: 'Create and manage data extraction orders that pull data from connected sources. An extract represents a configured instance of data extraction with specific settings: - Which connection and account to'
  name: Improvado Extracts API
  phrasing_intents:
  - id: api_v3_extracts_list
    intent: List extracts
    question: Which extracts have run for a given connection?
  - id: api_v3_1_extract_create
    intent: Create an extract
    question: How do I request a new extract from a connection and account?
  - id: api_v3_extract_retrieve
    intent: Get an extract
    question: What are the details of one extract?
  - id: api_v3_extract_update
    intent: Replace an extract's settings
    question: How do I overwrite an extract's scheduling and fields?
  - id: api_v3_extract_partial_update
    intent: Change some extract settings
    question: Can I change only the fields on an extract without resending everything?
  - id: api_v3_extract_run
    intent: Run an extract manually
    question: Can I run an extract for a custom date range?
  - id: api_v3_extract_pause
    intent: Pause an extract
    question: How do I stop an extract from downloading data?
  - id: api_v3_extract_unpause
    intent: Unpause an extract
    question: How do I resume a paused extract?
  phrasing_ops: 9
  slug: improvado-extracts-api
- baseURL: https://embedded.improvado.io
  baseurl_source: declared
  description: 'Generate secure iframe URLs for embedded UI components. iframe endpoints provide secure, embeddable UI components for: - Creating and managing data source connections (OAuth flows, credential input) -'
  name: Improvado Iframe API
  phrasing_intents:
  - id: api_v3_get_iframe_url
    intent: Get an iframe URL for connections
    question: How do I embed a datasource or destination connection flow in my site?
  phrasing_ops: 1
  slug: improvado-iframe-api
- baseURL: https://embedded.improvado.io
  baseurl_source: declared
  description: Configure and manage data loading from data tables to destinations. Load orders define the rules and settings for how data moves from Improvado's data tables to your destination systems. This includes
  name: Improvado Loads API
  phrasing_intents:
  - id: api_v3_loads_list
    intent: List data loads
    question: Which loads have been created in my account?
  - id: api_v3_load_create
    intent: Create a data load
    question: How do I load data from a data table into a destination table?
  - id: api_v3_load_retrieve
    intent: Get a load
    question: What destination and run policy does a specific load use?
  - id: api_v3_load_update
    intent: Change a load's run policy or schedule
    question: Can I change a load from a schedule to run after each extraction?
  - id: api_v3_load_delete
    intent: Delete a load
    question: Does deleting a load remove the data already loaded into my destination?
  - id: api_v3_load_pause
    intent: Pause a load
    question: How do I stop a load from running into my destination without deleting it?
  - id: api_v3_load_unpause
    intent: Resume a paused load
    question: How do I restart a load I paused earlier?
  - id: api_v3_load_run
    intent: Run a load manually
    question: Can I run a load for just a specific date range?
  phrasing_ops: 8
  slug: improvado-loads-api
- baseURL: https://embedded.improvado.io
  baseurl_source: declared
  description: 'Work with pre-built recipes that automate common data pipeline workflows. Recipes are templated workflows that combine multiple API operations into reusable patterns. They simplify common tasks like: '
  name: Improvado Recipes API
  phrasing_intents:
  - id: api_v3_workspace_enable_recipe
    intent: Enable a recipe in a workspace
    question: How do I turn on a recipe for a workspace?
  - id: api_v3_recipes_list
    intent: List recipes available to an agency
    question: Which recipes can my agency use?
  - id: api_v3_automated_recipe_templates_list
    intent: List automated recipe templates (deprecated v3)
    question: Can I still list automated recipe templates on v3?
  - id: api_v3_automated_recipe_templates_retrieve
    intent: Get an automated recipe template (deprecated v3)
    question: Can I still read an automated recipe template on v3?
  - id: api_v3_automated_recipes_list
    intent: List automated recipes (deprecated v3)
    question: Can I still list automated recipes on v3?
  - id: api_v3_automated_recipes_create
    intent: Create an automated recipe (deprecated v3)
    question: Can I still create an automated recipe from a template on v3?
  - id: api_v3_automated_recipes_retrieve
    intent: Get an automated recipe (deprecated)
    question: How do I view the details of an automated recipe with the legacy v3 endpoint?
  - id: api_v3_automated_recipes_update
    intent: Update an automated recipe (deprecated v3)
    question: Can I still update an automated recipe on v3?
  phrasing_ops: 12
  slug: improvado-recipes-api
- baseURL: https://embedded.improvado.io
  baseurl_source: declared
  description: Manage custom workspace roles and inspect the available permission catalog. Each agency ships with a fixed set of system roles (Workspace Admin, Editor, Viewer, Data Manager, Data Load Manager, Data A
  name: Improvado Roles API
  phrasing_intents:
  - id: api_v3_roles_list
    intent: List agency roles
    question: Which roles are available to my agency?
  - id: api_v3_roles_create
    intent: Create an agency role
    question: How do I create a custom role for my agency?
  - id: api_v3_roles_permissions_catalog
    intent: List role permissions
    question: What permissions can I assign to a role?
  - id: api_v3_roles_retrieve
    intent: Get an agency role
    question: What permissions does a specific role grant?
  - id: api_v3_roles_partial_update
    intent: Update an agency role
    question: Can I rename or change the permissions of an existing role?
  - id: api_v3_roles_destroy
    intent: Delete an agency role
    question: How do I delete a custom role?
  - id: api_v3_roles_users_list
    intent: List users assigned to a role
    question: Who holds a particular role?
  phrasing_ops: 7
  slug: improvado-roles-api
- baseURL: https://embedded.improvado.io
  baseurl_source: declared
  description: Manage webhook endpoints that receive event notifications from Improvado. Webhooks let your application react to platform events (extraction completion, load completion, etc.) in near real time, witho
  name: Improvado Webhooks API
  phrasing_intents:
  - id: api_v3_webhook_endpoints_list
    intent: List webhook endpoints
    question: Which webhook endpoints have I registered in my workspace?
  - id: api_v3_webhook_endpoints_create
    intent: Register a webhook endpoint
    question: How do I start receiving load or transformation events at my own URL?
  - id: api_v3_webhook_endpoints_retrieve
    intent: Get a webhook endpoint
    question: What URL and event types does a specific webhook endpoint subscribe to?
  - id: api_v3_webhook_endpoints_partial_update
    intent: Update a webhook endpoint
    question: Can I change the URL or event types of an existing webhook endpoint?
  - id: api_v3_webhook_endpoints_destroy
    intent: Delete a webhook endpoint
    question: How do I stop events from being delivered to an endpoint I no longer use?
  - id: api_v3_webhook_endpoints_verify
    intent: Verify a webhook endpoint
    question: How do I prove I own the URL my webhook endpoint points to?
  - id: api_v3_webhook_endpoints_regenerate_secret
    intent: Rotate a webhook endpoint's signing secret
    question: How do I rotate the signing secret on a webhook endpoint?
  - id: api_v3_webhook_event_types_list
    intent: List webhook event types
    question: Which event types can I subscribe a webhook endpoint to?
  phrasing_ops: 8
  slug: improvado-webhooks-api
- baseURL: https://embedded.improvado.io
  baseurl_source: declared
  description: Manage workspaces that provide isolated environments for organizing resources. Workspaces are fundamental to multi-tenancy in Improvado's Embedded API. Each workspace provides complete isolation of re
  name: Improvado Workspaces API
  phrasing_intents:
  - id: api_v3_workspaces_list
    intent: List workspaces
    question: Which workspaces can I access?
  - id: api_v3_workspaces_create
    intent: Create a workspace
    question: How do I create a new workspace?
  - id: api_v3_workspaces_retrieve
    intent: Get a workspace
    question: How do I look up one workspace?
  - id: api_v3_workspaces_update
    intent: Rename a workspace
    question: Can I rename an existing workspace?
  - id: api_v3_workspaces_dashboards_list
    intent: List a workspace's dashboards
    question: Which dashboards are available in a workspace?
  phrasing_ops: 5
  slug: improvado-workspaces-api
- baseURL: https://embedded.improvado.io
  baseurl_source: declared
  description: 'List published Dashboard templates, create Dashboards from them in a workspace, and issue temporary, read-only URLs for embedding Dashboards on external HTTPS sites. To automate setup, list templates '
  name: Improvado Dashboards API
  slug: improvado-dashboards-api
artifact_total: 92
asyncapis:
- description: ''
  name: Improvado Webhooks
  slug: improvado-webhooks
common:
- group: build
  href: https://artifacts.apis.io/improvado/mcp/improvado-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/improvado-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/improvado/agentic-access/improvado-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/improvado-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/improvado/finops/improvado-finops.yml
  title: ''
  type: FinOps
  url: finops/improvado-finops.yml
- group: design
  href: https://artifacts.apis.io/improvado/rules/improvado-rules.yml
  title: ''
  type: Spectral
  url: rules/improvado-rules.yml
- group: design
  href: https://artifacts.apis.io/improvado/json-ld/improvado-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/improvado-context.jsonld
- group: design
  href: https://artifacts.apis.io/improvado/vocabulary/improvado-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/improvado-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/improvado/errors/improvado-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/improvado-problem-types.yml
- group: other
  href: https://artifacts.apis.io/improvado/hosts/improvado-hosts.yml
  title: ''
  type: Hosts
  url: hosts/improvado-hosts.yml
- group: build
  href: https://artifacts.apis.io/improvado/integrations/improvado-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/improvado-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/improvado/vendors/improvado-vendors.yml
  title: ''
  type: Vendors
  url: vendors/improvado-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://improvado.io/news
- group: other
  title: ''
  type: Leadership
  url: https://improvado.io/solutions/leadership
- group: other
  href: https://artifacts.apis.io/improvado/capabilities/improvado-capability-edges.yml
  title: Improvado Business Capability Map
  type: CapabilityMap
  url: capabilities/improvado-capability-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://improvado.io/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://improvado.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.improvado.io/api
- group: docs
  title: ''
  type: Documentation
  url: https://developers.improvado.io/api
- group: docs
  title: ''
  type: APIReference
  url: https://developers.improvado.io/api
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.improvado.io/introduction
- group: company
  title: ''
  type: Blog
  url: https://improvado.io/blog
- group: operate
  title: ''
  type: Support
  url: https://improvado.io/help
- group: commercial
  title: ''
  type: Pricing
  url: https://improvado.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://improvado.io/register/talk-to-an-expert
- group: start
  title: ''
  type: Login
  url: https://report.improvado.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://improvado.io/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://improvado.io/company-legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.improvado.io
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.improvado.io/changelog
- group: build
  title: ''
  type: Integrations
  url: https://improvado.io/integrations
- group: auth
  href: https://artifacts.apis.io/improvado/security/improvado-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/improvado-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.improvado.io
- group: agent
  href: https://artifacts.apis.io/improvado/llms/improvado-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/improvado-llms.txt
- group: agent
  href: https://artifacts.apis.io/improvado/well-known/improvado-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/improvado-well-known.yml
- group: auth
  href: https://artifacts.apis.io/improvado/well-known/improvado-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/improvado-security.txt
- group: auth
  href: https://artifacts.apis.io/improvado/security/improvado-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/improvado-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/improvado/security/improvado-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/improvado-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://improvado.io/company-legal/responsible-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/improvado/authentication/improvado-authentication.yml
  title: ''
  type: Authentication
  url: authentication/improvado-authentication.yml
- group: design
  href: https://artifacts.apis.io/improvado/conventions/improvado-conventions.yml
  title: ''
  type: Conventions
  url: conventions/improvado-conventions.yml
- group: design
  href: https://artifacts.apis.io/improvado/conventions/improvado-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/improvado-conventions.yml
- group: design
  href: https://artifacts.apis.io/improvado/asyncapi/improvado-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/improvado-webhooks.yml
- group: design
  href: https://artifacts.apis.io/improvado/lifecycle/improvado-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/improvado-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/improvado/conformance/improvado-conformance.yml
  title: ''
  type: Conformance
  url: conformance/improvado-conformance.yml
- group: design
  href: https://artifacts.apis.io/improvado/errors/improvado-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/improvado-error-codes.yml
- group: design
  href: https://artifacts.apis.io/improvado/data-model/improvado-data-model.yml
  title: ''
  type: DataModel
  url: data-model/improvado-data-model.yml
- group: agent
  href: https://artifacts.apis.io/improvado/mcp/improvado-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/improvado-mcp.yml
- group: agent
  href: https://artifacts.apis.io/improvado/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/improvado/overlays/improvado-agent-ask-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/improvado-agent-ask-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/improvado/scopes/improvado-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/improvado-scopes.yml
- group: build
  href: https://artifacts.apis.io/improvado/packages/improvado-packages.yml
  title: ''
  type: Packages
  url: packages/improvado-packages.yml
- group: build
  href: https://artifacts.apis.io/improvado/packages/improvado-packages.yml
  title: ''
  type: SDKs
  url: packages/improvado-packages.yml
- group: commercial
  href: https://artifacts.apis.io/improvado/plans/improvado-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/improvado-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/improvado/rate-limits/improvado-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/improvado-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/improvado/components/improvado-components.yml
  title: ''
  type: Components
  url: components/improvado-components.yml
- group: agent
  href: https://artifacts.apis.io/improvado/llms/improvado-site-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/improvado-site-llms.txt
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/tekliner/improvado-agentic-frameworks-and-skills
- group: commercial
  href: https://artifacts.apis.io/improvado/terms/improvado-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/improvado-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/improvado/privacy/improvado-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/improvado-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/improvado/eligibility/improvado-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/improvado-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/improvado/data-license/improvado-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/improvado-data-license.yml
created: '2026-07-17'
description: Improvado is a marketing intelligence and AI-agent platform that connects, extracts, transforms, and loads data from 876+ marketing, advertising, sales, and analytics sources into governed data pipelines, warehouses, and BI tools. Its Embedded API v3 (base https://embedded.improvado.io, all paths under /api/v3/) gives agencies and platforms programmatic, workspace-scoped control over data sources, connections and accounts, extraction templates and extracts, destinations, data tables, loads, automated recipes, custom roles, and webhook endpoints for load, transformation, and extraction lifecycle events. Authentication is HTTP Basic for workspace management and short-lived Bearer tokens for workspace-scoped resources. The platform maintains a SOC 2 / HIPAA / GDPR trust center, a public status page, a dated API changelog, and a responsible-disclosure security program.
finops:
- has_sources: true
  method: derived
  name: Improvado Finops
  primary_unit: workspace
  service_category: ''
  slug: improvado-finops
  template: false
image: https://improvado.io/-/astro/logo.png
json_schemas:
- name: Account
  property_count: 11
  slug: improvado-account
- name: AutomatedRecipeCreateResponse
  property_count: 5
  slug: improvado-automated-recipe-create-response
- name: AutomatedRecipeDetail
  property_count: 13
  slug: improvado-automated-recipe-detail
- name: AutomatedRecipeExtractions
  property_count: 2
  slug: improvado-automated-recipe-extractions
- name: AutomatedRecipeTemplateDetail
  property_count: 10
  slug: improvado-automated-recipe-template-detail
- name: AutomatedRecipeUpdateRequest
  property_count: 3
  slug: improvado-automated-recipe-update-request
- name: ConnectionAccountPageV31
  property_count: 4
  slug: improvado-connection-account-page-v31
- name: Connection
  property_count: 12
  slug: improvado-connection
- name: CustomSettingOptionsRequest
  property_count: 7
  slug: improvado-custom-setting-options-request
- name: DashboardEmbedSessionRequest
  property_count: 1
  slug: improvado-dashboard-embed-session-request
- name: DashboardEmbedSessionResponse
  property_count: 2
  slug: improvado-dashboard-embed-session-response
- name: DashboardFromTemplateRequest
  property_count: 3
  slug: improvado-dashboard-from-template-request
- name: DashboardFromTemplateResponse
  property_count: 4
  slug: improvado-dashboard-from-template-response
- name: Dashboard
  property_count: 3
  slug: improvado-dashboard
- name: DashboardTemplateList
  property_count: 2
  slug: improvado-dashboard-template-list
- name: DataTableDetail
  property_count: 9
  slug: improvado-data-table-detail
- name: DeleteRoleResponse
  property_count: 1
  slug: improvado-delete-role-response
- name: DestinationConnection
  property_count: 8
  slug: improvado-destination-connection
- name: EmbeddableDashboardList
  property_count: 2
  slug: improvado-embeddable-dashboard-list
- name: ExternalAuthLinkListItem
  property_count: 9
  slug: improvado-external-auth-link-list-item
- name: ExternalAuthLinksCreateRequest
  property_count: 3
  slug: improvado-external-auth-links-create-request
- name: ExternalAuthLinksCreateResponse
  property_count: 2
  slug: improvado-external-auth-links-create-response
- name: Extract
  property_count: 19
  slug: improvado-extract
- name: ExtractTemplateCreateRequest
  property_count: 9
  slug: improvado-extract-template-create-request
- name: ExtractTemplatePreviewRequest
  property_count: 6
  slug: improvado-extract-template-preview-request
- name: ExtractTemplate
  property_count: 10
  slug: improvado-extract-template
- name: ExtractTemplateValidationRequest
  property_count: 2
  slug: improvado-extract-template-validation-request
- name: Load
  property_count: 10
  slug: improvado-load
- name: MigrateWideExtractRequest
  property_count: 5
  slug: improvado-migrate-wide-extract-request
- name: PaginatedAccountList
  property_count: 4
  slug: improvado-paginated-account-list
- name: PaginatedAutomatedRecipeTemplateList
  property_count: 4
  slug: improvado-paginated-automated-recipe-template-list
- name: PaginatedConnectionsList
  property_count: 4
  slug: improvado-paginated-connections-list
- name: PaginatedDataSourceList
  property_count: 4
  slug: improvado-paginated-data-source-list
- name: PaginatedDataTableList
  property_count: 4
  slug: improvado-paginated-data-table-list
- name: PaginatedDestinationConnectionList
  property_count: 4
  slug: improvado-paginated-destination-connection-list
- name: PaginatedDestinationList
  property_count: 4
  slug: improvado-paginated-destination-list
- name: PaginatedExternalAuthLinkList
  property_count: 4
  slug: improvado-paginated-external-auth-link-list
- name: PaginatedExtractList
  property_count: 4
  slug: improvado-paginated-extract-list
- name: PaginatedExtractTemplateList
  property_count: 4
  slug: improvado-paginated-extract-template-list
- name: PaginatedLoadList
  property_count: 4
  slug: improvado-paginated-load-list
- name: PaginatedWebhookEndpointList
  property_count: 4
  slug: improvado-paginated-webhook-endpoint-list
- name: PaginatedWorkspaceList
  property_count: 4
  slug: improvado-paginated-workspace-list
- name: PermissionsCatalogResponse
  property_count: 1
  slug: improvado-permissions-catalog-response
- name: RecipeExtractionTablesV31
  property_count: 2
  slug: improvado-recipe-extraction-tables-v31
- name: RecipePageV31
  property_count: 4
  slug: improvado-recipe-page-v31
- name: RecipeTemplateDetailV31
  property_count: 13
  slug: improvado-recipe-template-detail-v31
- name: RecipeTemplatePageV31
  property_count: 4
  slug: improvado-recipe-template-page-v31
- name: RecipeV31
  property_count: 18
  slug: improvado-recipe-v31
- name: RoleListResponse
  property_count: 1
  slug: improvado-role-list-response
- name: Role
  property_count: 7
  slug: improvado-role
- name: RoleUsersResponse
  property_count: 1
  slug: improvado-role-users-response
- name: RoleWriteRequest
  property_count: 3
  slug: improvado-role-write-request
- name: Scheduling
  property_count: 7
  slug: improvado-scheduling
- name: WebhookEndpointCreateRequest
  property_count: 2
  slug: improvado-webhook-endpoint-create-request
- name: WebhookEndpointDetail
  property_count: 8
  slug: improvado-webhook-endpoint-detail
- name: WebhookEndpointUpdateRequest
  property_count: 2
  slug: improvado-webhook-endpoint-update-request
- name: WebhookEventType
  property_count: 1
  slug: improvado-webhook-event-type
- name: Workspace
  property_count: 2
  slug: improvado-workspace
jsonld:
- class_count: 113
  name: Improvado Context
  property_count: 184
  slug: improvado-context
layout: provider
mcp_servers:
- description: Remote MCP server at ai.improvado.io over HTTP requiring OAuth; 83 tools listed.
  name: Improvado MCP Server
  slug: improvado-customer
modified: '2026-10-06'
name: Improvado
nav: Providers
network: true
overview: 'Improvado publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Accounts API, Authentication API, Automated Recipes API, and 15 more. Tagged areas include Company, Marketing, Marketing Intelligence, Marketing Analytics, and Data Pipeline.


  The Improvado catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Improvado''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 53 more developer resources.'
plans:
- name: Improvado Plans Pricing
  plan_count: 6
  slug: improvado-plans-pricing
- name: Improvado Price Estimates
  plan_count: 0
  slug: improvado-price-estimates
random_paper: 17
rate_limits:
- limit_count: 0
  name: Improvado Rate Limits
  slug: improvado-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Improvado API Rules
  rule_count: 61
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 17
  slug: improvado-rules
scopes:
- name: Improvado Scopes
  scope_count: 3
  slug: improvado-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: exemplar
  composite: 76.0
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
    base: 71.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 76.02
  coverage:
    artifact_dirs: 46
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 35.6
    contract_quality: 83.9
    developer_ergonomics: 69.8
    discoverability: 78.3
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 76.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 17
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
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
screenshot: https://apis.io/screenshots/improvado/improvado-2026-07-25T222205.png
security:
- kind: authentication
  name: Improvado Authentication
  slug: improvado-authentication
  summary_line: http/oauth2/none · 5 schemes
- kind: domain-security
  name: Improvado Domain Security
  slug: improvado-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Improvado Vulnerability Disclosure
  slug: improvado-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Improvado Trust Center
  slug: improvado-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 2
skills:
- name: connect-a-data-source-and-run-an-extract
  slug: improvado-connect-and-extract
  url: https://artifacts.apis.io/improvado/skills/improvado-connect-and-extract.md
- name: register-and-verify-a-webhook-endpoint
  slug: improvado-register-webhook
  url: https://artifacts.apis.io/improvado/skills/improvado-register-webhook.md
slug: improvado
tags:
- Company
- Marketing
- Marketing Intelligence
- Marketing Analytics
- Data Pipeline
- ETL
- Advertising Data
- Business Intelligence
- Data Integration
- AI Agents
- MCP
- Agent Readiness
website: https://improvado.io
---
