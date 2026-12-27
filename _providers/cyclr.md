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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 82
  human_in_the_loop: 1
  name: Cyclr Agentic Access
  operation_count: 152
  slug: cyclr-agentic-access
  summary_line: 152 operations · 82 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: https://api.cyclr.com/v1.0
  baseurl_source: declared
  description: The Account Connector Custom Categories API from Cyclr, for account connector custom categories.
  name: Cyclr Account Connector Custom Categories API
  phrasing_intents:
  - id: AccountConnectorCustomCategories_Create_POST_v1.0/account/connectors/{accountConnectorId}/customcategories
    intent: Create a custom category on an account connector
    question: How do I add a custom category to an account connector?
  - id: AccountConnectorCustomCategories_All_GET_v1.0/account/connectors/{accountConnectorId}/customcategories
    intent: List custom categories on an account connector
    question: What custom categories have I created on an account connector?
  - id: AccountConnectorCustomCategories_One_GET_v1.0/account/connectors/{accountConnectorId}/customcategories/{customCategoryId}
    intent: Get one custom category on an account connector
    question: What are the details of a single custom category on an account connector?
  - id: AccountConnectorCustomCategories_Delete_DELETE_v1.0/account/connectors/{accountConnectorId}/customcategories/{customCategoryId}
    intent: Delete a custom category on an account connector
    question: How do I remove a custom category from an account connector?
  - id: AccountConnectorCustomCategories_Lookup_GET_v1.0/account/connectors/{accountConnectorId}/customcategories/{customizableCategoryId}/lookup
    intent: Get lookup values for a custom category
    question: What values can I pick for a custom category on an account connector?
  - id: AccountConnectorCustomCategories_Methods_GET_v1.0/account/connectors/{accountConnectorId}/customcategories/{customizableCategoryId}/methods/{methodId}
    intent: Get a method grouped by a custom category
    question: Which methods are grouped under a custom category on an account connector?
  phrasing_ops: 6
  slug: cyclr-account-connector-custom-categories-api
- baseURL: https://api.cyclr.com/v1.0
  baseurl_source: declared
  description: The Account Connector Properties API from Cyclr, for account connector properties.
  name: Cyclr Account Connector Properties API
  phrasing_intents:
  - id: AccountConnectorsProperties_GetProperties_GET_v1.0/account/connectors/{accountConnectorId}/properties
    intent: List properties of an account connector
    question: What custom properties are set on an account connector?
  - id: AccountConnectorsProperties_CreateProperty_POST_v1.0/account/connectors/{accountConnectorId}/properties
    intent: Set a property on an account connector
    question: How do I store a custom property on an account connector?
  - id: AccountConnectorsProperties_GetProperty_GET_v1.0/account/connectors/{accountConnectorId}/properties/{id}
    intent: Get one property of an account connector
    question: What value is stored in a specific property of an account connector?
  - id: AccountConnectorsProperties_UpdateProperty_PUT_v1.0/account/connectors/{accountConnectorId}/properties/{id}
    intent: Update a property of an account connector
    question: How do I change the value of an existing property on an account connector?
  - id: AccountConnectorsProperties_Delete_DELETE_v1.0/account/connectors/{accountConnectorId}/properties/{id}
    intent: Remove an account connector property
    question: How do I delete a property from a connected account connector?
  phrasing_ops: 5
  slug: cyclr-account-connector-properties-api
- baseURL: https://api.cyclr.com/v1.0
  baseurl_source: declared
  description: The Account Connectors API from Cyclr, for account connectors.
  name: Cyclr Account Connectors API
  phrasing_intents:
  - id: AccountConnectors_All_GET_v1.0/account/connectors
    intent: List installed account connectors
    question: Which account connectors are installed on my account?
  - id: AccountConnectors_Create_POST_v1.0/account/connectors
    intent: Install an account connector (deprecated)
    question: Can I still install an account connector using the deprecated install call?
  - id: AccountConnectors_One_GET_v1.0/account/connectors/{id}
    intent: Get an account connector
    question: How do I look up one installed account connector?
  - id: AccountConnectors_Update_PUT_v1.0/account/connectors/{id}
    intent: Update an account connector
    question: Can I change the authentication method on an existing account connector?
  - id: AccountConnectors_Delete_DELETE_v1.0/account/connectors/{id}
    intent: Delete an account connector
    question: How do I remove an account connector I no longer use?
  - id: AccountConnectors_AuthenticationTypes_GET_v1.0/account/connectors/{id}/authenticationtypes
    intent: List auth types for a connector
    question: Which authentication types can an account connector use?
  - id: AccountConnectors_ChangeAuthenticationType_PUT_v1.0/account/connectors/{id}/authenticationtype
    intent: Change a connector's auth type
    question: Can I switch an account connector to a different authentication type?
  - id: AccountConnectors_Deauthenticate_PUT_v1.0/account/connectors/{id}/deauthenticate
    intent: De-authenticate an account connector
    question: How do I disconnect a connector from its account?
  phrasing_ops: 16
  slug: cyclr-account-connectors-api
- baseURL: https://api.cyclr.com/v1.0
  baseurl_source: declared
  description: The Account Custom Connectors API from Cyclr, for account custom connectors.
  name: Cyclr Account Custom Connectors API
  phrasing_intents:
  - id: AccountConnectors_CustomAll_GET_v1.0/account/connectors/custom
    intent: List custom connectors in an account
    question: Which custom connectors have I built in my account?
  - id: AccountConnectors_CustomImport_POST_v1.0/account/connectors/custom
    intent: Import a custom connector into an account
    question: How do I import a custom connector I built into my account?
  - id: AccountConnectors_CustomExport_GET_v1.0/account/connectors/custom/{id}
    intent: Export a custom connector from an account
    question: Can I download a custom connector I built in my account?
  - id: AccountConnectors_CustomDelete_DELETE_v1.0/account/connectors/custom/{id}
    intent: Delete a custom connector from an account
    question: How do I remove a custom connector from my account?
  phrasing_ops: 4
  slug: cyclr-account-custom-connectors-api
- baseURL: https://api.cyclr.com/v1.0
  baseurl_source: declared
  description: The Accounts API from Cyclr, for accounts.
  name: Cyclr Accounts API
  phrasing_intents:
  - id: Accounts_CreateOneTimeToken_POST_v1.0/accounts/tokens
    intent: Create a one-time token for an account
    question: How do I get a one-time token for an account I'm calling?
  - id: Accounts_CreateOneTimeToken_POST_v1.0/accounts/{id}/signintoken
    intent: Create a one-time sign-in token for a user
    question: How do I give a user a one-time token to sign in to their account?
  - id: Accounts_All_GET_v1.0/accounts
    intent: List accounts
    question: Which accounts exist in my partner account?
  - id: Accounts_Create_POST_v1.0/accounts
    intent: Create an account
    question: How do I create a new account?
  - id: Accounts_One_GET_v1.0/accounts/{id}
    intent: Get an account
    question: What are the details of one account?
  - id: Accounts_Update_PUT_v1.0/accounts/{id}
    intent: Update an account
    question: How do I change an account's name or timezone?
  - id: Accounts_Delete_DELETE_v1.0/accounts/{id}
    intent: Delete an account
    question: How do I delete an account?
  - id: Accounts_SubAccounts_GET_v1.0/accounts/{id}/subaccounts
    intent: List an account's sub-accounts
    question: Which sub-accounts belong to an account?
  phrasing_ops: 14
  slug: cyclr-accounts-api
- baseURL: https://api.cyclr.com/v1.0
  baseurl_source: declared
  description: The Authentication API from Cyclr, for authentication.
  name: Cyclr Authentication API
  phrasing_intents:
  - id: Authentication_<UseCyclrOAuthTokenEndpoint>b__0_POST_~/oauth/token
    intent: Exchange an OAuth code for a Cyclr access token
    question: How do I turn an OAuth authorization code into a Cyclr access token?
  phrasing_ops: 1
  slug: cyclr-authentication-api
- baseURL: https://api.cyclr.com/v1.0
  baseurl_source: declared
  description: The Connectors API from Cyclr, for connectors.
  name: Cyclr Connectors API
  phrasing_intents:
  - id: Connectors_All_GET_v1.0/connectors
    intent: List connectors
    question: Which connectors are available to install?
  - id: Connectors_One_GET_v1.0/connectors/{id}
    intent: Get a connector
    question: What does one connector's definition include?
  - id: Connectors_GetConnectorsByName_GET_v1.0/connectors/{name}
    intent: Find connectors by name
    question: How do I find a connector when I only know its name?
  - id: Connectors_GetConnectorsByNameAndVersion_GET_v1.0/connectors/{name}/{version}
    intent: Get a connector by name and version
    question: How do I look up a specific connector version by name?
  - id: Connectors_Install_POST_v1.0/connectors/{id}/install
    intent: Install a connector by ID
    question: How do I install a connector by its ID?
  - id: Connectors_Install_POST_v1.0/connectors/{name}/install
    intent: Install a connector by its name
    question: How do I add a connector to my account when I know its name rather than its ID?
  - id: Connectors_Install_POST_v1.0/connectors/{name}/{version}/install
    intent: Install a connector by name and version
    question: Can I install a specific version of a connector by name?
  - id: Connectors_MethodsById_GET_v1.0/connectors/{id}/methods
    intent: List a connector's methods
    question: What methods does a connector expose?
  phrasing_ops: 10
  slug: cyclr-connectors-api
- baseURL: https://api.cyclr.com/v1.0
  baseurl_source: declared
  description: The Custom Fields API from Cyclr, for custom fields.
  name: Cyclr Custom Fields API
  phrasing_intents:
  - id: CustomFields_GetCustomFields_GET_v1.0/account/connectors/{accountConnectorId}/fields
    intent: List custom fields on an account connector
    question: What custom fields are defined on my account connector?
  - id: CustomFields_CreateCustomField_POST_v1.0/account/connectors/{accountConnectorId}/fields
    intent: Add a custom field to an account connector
    question: How do I add a custom field to an account connector?
  - id: CustomFields_GetCustomField_GET_v1.0/account/connectors/{accountConnectorId}/fields/{id}
    intent: Get a custom field on an account connector
    question: What data type and display name does one custom field on my connector have?
  - id: CustomFields_UpdateCustomField_PUT_v1.0/account/connectors/{accountConnectorId}/fields/{id}
    intent: Update a custom field on an account connector
    question: How do I change the display name of a custom field on an account connector?
  - id: CustomFields_DeleteCustomField_DELETE_v1.0/account/connectors/{accountConnectorId}/fields/{id}
    intent: Delete a custom field from an app connector
    question: How do I remove a custom field I added to an app connector?
  phrasing_ops: 5
  slug: cyclr-custom-fields-api
- baseURL: https://api.cyclr.com/v1.0
  baseurl_source: declared
  description: The Cycles API from Cyclr, for cycles.
  name: Cyclr Cycles API
  phrasing_intents:
  - id: Cycles_All_GET_v1.0/Cycles
    intent: List all cycles
    question: What cycles are set up in my account?
  - id: Cycles_Create_POST_v1.0/Cycles
    intent: Create a cycle
    question: How do I create a new cycle from a template?
  - id: Cycles_One_GET_v1.0/Cycles/{id}
    intent: Get a cycle
    question: What steps and settings does one cycle have?
  - id: Cycles_Delete_DELETE_v1.0/Cycles/{id}
    intent: Delete a cycle
    question: How do I delete a cycle I no longer use?
  - id: Cycles_Update_PUT_v1.0/Cycles/{id}
    intent: Update a cycle
    question: How do I change the steps in an existing cycle?
  - id: Cycles_Export_GET_v1.0/Cycles/{id}/export
    intent: Export a cycle
    question: Can I export a cycle's steps to reuse elsewhere?
  - id: Cycles_Import_POST_v1.0/Cycles/import
    intent: Import a cycle
    question: How do I import a cycle from an exported file?
  - id: Cycles_GetAllIncidents_GET_v1.0/Cycles/incidents
    intent: List incidents across all cycles
    question: Which cycles have incidents right now?
  phrasing_ops: 35
  slug: cyclr-cycles-api
- baseURL: https://api.cyclr.com/v1.0
  baseurl_source: declared
  description: The Edges API from Cyclr, for edges.
  name: Cyclr Edges API
  phrasing_intents:
  - id: Edges_All_GET_v1.0/cycles/{cycleId}/edges
    intent: List the edges of a cycle
    question: What edges connect the steps in a workflow cycle?
  - id: Edges_AddEdge_POST_v1.0/cycles/{cycleId}/edges
    intent: Add an edge between two steps in a cycle
    question: How do I connect two steps in a workflow cycle with an edge?
  - id: Edges_Once_GET_v1.0/cycles/{cycleId}/edges/{id}
    intent: Get one edge in a cycle
    question: What does a specific edge in a workflow cycle point to?
  - id: Edges_Delete_DELETE_v1.0/cycles/{cycleId}/edges/{id}
    intent: Delete an edge from a cycle
    question: How do I remove a connection between two steps in a cycle?
  phrasing_ops: 4
  slug: cyclr-edges-api
- baseURL: https://api.cyclr.com/v1.0
  baseurl_source: declared
  description: The MCP Servers API from Cyclr, for mcp servers.
  name: Cyclr MCP Servers API
  phrasing_intents:
  - id: Mcp_Servers_GET_v1.0/Mcp/servers
    intent: List MCP servers in an account
    question: Which MCP servers are registered in my account?
  - id: Mcp_CreateServer_POST_v1.0/Mcp/servers
    intent: Create an MCP server
    question: How do I register a new MCP server in my account?
  - id: Mcp_UpdateServer_PUT_v1.0/Mcp/servers/{id}
    intent: Update an MCP server
    question: How do I rename an MCP server?
  - id: Mcp_GetServer_GET_v1.0/Mcp/servers/{id}
    intent: Get one MCP server
    question: What are the details of a specific MCP server?
  - id: Mcp_DeleteServer_DELETE_v1.0/Mcp/servers/{id}
    intent: Delete an MCP server
    question: How do I remove an MCP server I no longer use?
  - id: Mcp_CopyServer_POST_v1.0/Mcp/servers/{id}/copy
    intent: Copy an MCP server to another partner
    question: How do I copy an MCP server to a different partner?
  - id: Mcp_Install_POST_v1.0/Mcp/servers/{id}/install/{accountId}
    intent: Install an MCP server into an account
    question: How do I install an MCP server into another account?
  - id: Mcp_Transactions_GET_v1.0/Mcp/servers/{id}/transactions
    intent: List transactions for an MCP server
    question: What transactions have been processed by an MCP server?
  phrasing_ops: 16
  slug: cyclr-mcp-servers-api
- baseURL: https://api.cyclr.com/v1.0
  baseurl_source: declared
  description: The Methods API from Cyclr, for methods.
  name: Cyclr Methods API
  phrasing_intents:
  - id: Methods_Method_GET_v1.0/Methods/{id}
    intent: Get a method by ID
    question: How do I look up one method by its ID?
  phrasing_ops: 1
  slug: cyclr-methods-api
- baseURL: https://api.cyclr.com/v1.0
  baseurl_source: declared
  description: The Steps API from Cyclr, for steps.
  name: Cyclr Steps API
  phrasing_intents:
  - id: Steps_Prerequisites_GET_v1.0/Steps/{id}/prerequisites
    intent: List setup prerequisites for a step
    question: What does a step need set up before it can run?
  - id: Steps_GetPreviousStepFieldsForFieldMapping_GET_v1.0/Steps/{id}/fieldsformapping
    intent: List fields from previous steps for mapping
    question: Which fields from earlier steps can I map to this step?
  - id: Steps_GetFieldMappings_GET_v1.0/Steps/{id}/fieldmappings
    intent: List a step's field mappings
    question: What field mappings are set up on a step?
  - id: Steps_UpdateFieldMappings_PUT_v1.0/Steps/{id}/fieldmappings
    intent: Update several field mappings on a step
    question: How do I change many field mappings on a step at once?
  - id: Steps_GetFieldMapping_GET_v1.0/Steps/{id}/fieldmappings/{fieldId}
    intent: Get one field mapping on a step
    question: What source field does a specific field mapping on a step use?
  - id: Steps_UpdateFieldMapping_PUT_v1.0/Steps/{id}/fieldmappings/{fieldId}
    intent: Update one field mapping on a step
    question: How do I change a single field mapping on a step?
  - id: Steps_FieldMappingLookup_POST_v1.0/Steps/{id}/fieldmappings/{fieldId}/lookup
    intent: Trigger a lookup on a field mapping
    question: How do I trigger a lookup on a field mapping?
  - id: Steps_GetParameters_GET_v1.0/Steps/{id}/parameters
    intent: List a step's parameter mappings
    question: What parameter mappings are set up on a step?
  phrasing_ops: 12
  slug: cyclr-steps-api
- baseURL: https://api.cyclr.com/v1.0
  baseurl_source: declared
  description: The Templates API from Cyclr, for templates.
  name: Cyclr Templates API
  phrasing_intents:
  - id: Templates_All_GET_v1.0/Templates
    intent: List templates
    question: Which templates are available in my Cyclr account?
  - id: Templates_One_GET_v1.0/Templates/{id}
    intent: Get a template
    question: What does a specific template contain?
  - id: Templates_Export_GET_v1.0/Templates/{id}/export
    intent: Export a template cycle
    question: How do I download the latest version of a template cycle?
  - id: Templates_Import_POST_v1.0/Templates/import
    intent: Import a template cycle
    question: How do I import a template cycle from a file?
  - id: Templates_Install_POST_v1.0/Templates/{id}/install
    intent: Install a template as a cycle
    question: How do I install a template as a new cycle?
  phrasing_ops: 5
  slug: cyclr-templates-api
- baseURL: https://api.cyclr.com/v1.0
  baseurl_source: declared
  description: The Transactions API from Cyclr, for transactions.
  name: Cyclr Transactions API
  phrasing_intents:
  - id: Transactions_All_GET_v1.0/cycles/{cycleId}/transactions
    intent: List a cycle's transactions
    question: What transactions have run in one of my cycles?
  - id: Transactions_All_GET_v1.0/cycles/{cycleId}/transactions/{id}
    intent: List the items of a cycle transaction
    question: What items make up a particular transaction in a cycle?
  - id: Transactions_Replay_PUT_v1.0/cycles/{cycleId}/transactions/{id}/replay
    intent: Replay a cycle transaction
    question: How do I replay a failed transaction in a cycle?
  - id: Transactions_AccountAll_GET_v1.0/cycles/transactions
    intent: List all transactions across cycles
    question: What transactions have run across all my cycles?
  phrasing_ops: 4
  slug: cyclr-transactions-api
- baseURL: https://api.cyclr.com/v1.0
  baseurl_source: declared
  description: The Users API from Cyclr, for users.
  name: Cyclr Users API
  phrasing_intents:
  - id: Users_All_GET_v1.0/accounts/{accountId}/users
    intent: List the users in an account
    question: Who has access to a given Cyclr account?
  - id: Users_AddUser_PUT_v1.0/accounts/{accountId}/users
    intent: Add a user to an account
    question: How do I give a user access to a Cyclr account?
  - id: Users_RemoveUser_DELETE_v1.0/accounts/{accountId}/users
    intent: Remove a user from an account
    question: How do I take a user's access away from an account?
  - id: Users_ChangePassword_PUT_v1.0/users
    intent: Set a new password for a user
    question: How do I change a user's password in Cyclr?
  - id: Users_CreateUserLaunchToken_POST_v1.0/users/launch
    intent: Generate a launch URL for a user
    question: How do I get a launch URL so a user can sign in to Cyclr?
  - id: Users_CreateUserMarketplaceToken_POST_v1.0/users/marketplace
    intent: Generate a Marketplace URL for a user
    question: How do I get a Marketplace URL for a user?
  - id: Users_CreateUserOrbitToken_POST_v1.0/users/orbit
    intent: Generate an Orbit URL for a user
    question: How do I get an Orbit URL for a user?
  phrasing_ops: 7
  slug: cyclr-users-api
artifact_total: 52
asyncapis:
- description: AsyncAPI specification for Cyclr webhook events. Cyclr is an embedded iPaaS/integration platform that emits webhook notifications when key events occur within accounts, cycles, connectors, and templat
  name: Cyclr Webhook Events
  slug: cyclr-cyclr-asyncapi
collections:
- collection_type: open
  name: Cyclr Accounts API
  slug: open-cyclr-accounts-api
- collection_type: open
  name: Cyclr Accounts Authentication API
  slug: open-cyclr-authentication-api
- collection_type: open
  name: Cyclr Accounts Connectors API
  slug: open-cyclr-connectors-api
- collection_type: open
  name: Cyclr Accounts Cycles API
  slug: open-cyclr-cycles-api
- collection_type: open
  name: Cyclr API
  slug: open-cyclr-cyclr
- collection_type: open
  name: Cyclr Accounts Data on Demand API
  slug: open-cyclr-data-on-demand-api
- collection_type: open
  name: Cyclr Accounts LAUNCH API
  slug: open-cyclr-launch-api
- collection_type: open
  name: Cyclr Accounts Marketplace API
  slug: open-cyclr-marketplace-api
- collection_type: open
  name: Cyclr Accounts Steps API
  slug: open-cyclr-steps-api
- collection_type: open
  name: Cyclr Accounts Templates API
  slug: open-cyclr-templates-api
common:
- group: other
  href: https://artifacts.apis.io/cyclr/capabilities/cyclr-capability-edges.yml
  title: Cyclr Business Capability Map
  type: CapabilityMap
  url: capabilities/cyclr-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/cyclr/rules/cyclr-rules.yml
  title: ''
  type: Spectral
  url: rules/cyclr-rules.yml
- group: design
  href: https://artifacts.apis.io/cyclr/rules/cyclr-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/cyclr-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/cyclr/rules/cyclr-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/cyclr-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/cyclr/rules/cyclr-api-rules.yml
  title: ''
  type: Spectral
  url: rules/cyclr-api-rules.yml
- group: agent
  href: https://artifacts.apis.io/cyclr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cyclr/data-model/cyclr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cyclr-data-model.yml
- group: operate
  href: https://artifacts.apis.io/cyclr/changelog/cyclr-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cyclr-changelog.yml
- group: design
  href: https://artifacts.apis.io/cyclr/conventions/cyclr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cyclr-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cyclr/scopes/cyclr-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cyclr-scopes.yml
- group: operate
  href: https://artifacts.apis.io/cyclr/lifecycle/cyclr-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cyclr-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cyclr/lifecycle/cyclr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cyclr-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cyclr/errors/cyclr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cyclr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cyclr/conformance/cyclr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cyclr-conformance.yml
- group: other
  href: https://artifacts.apis.io/cyclr/overlays/cyclr-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cyclr-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cyclr/llms/cyclr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cyclr-llms.txt
- group: auth
  href: https://artifacts.apis.io/cyclr/well-known/cyclr-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cyclr-support-security.txt
- group: agent
  href: https://artifacts.apis.io/cyclr/well-known/cyclr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cyclr-well-known.yml
- group: other
  href: https://artifacts.apis.io/cyclr/hosts/cyclr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cyclr-hosts.yml
- group: build
  href: https://artifacts.apis.io/cyclr/integrations/cyclr-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cyclr-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cyclr/vendors/cyclr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cyclr-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://cyclr.com/blog/accelerating-saas-onboarding-with-seamless-integration
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/cyclr/overview
- group: commercial
  href: https://artifacts.apis.io/cyclr/plans/cyclr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cyclr-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cyclr/rate-limits/cyclr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cyclr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cyclr/finops/cyclr-finops.yml
  title: ''
  type: FinOps
  url: finops/cyclr-finops.yml
- group: agent
  href: https://artifacts.apis.io/cyclr/agentic-access/cyclr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cyclr-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cyclr/security/cyclr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cyclr-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cyclr/authentication/cyclr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cyclr-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cyclr
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cyclr-systems-ltd
- group: company
  title: ''
  type: Website
  url: https://cyclr.com/
- group: docs
  title: ''
  type: Documentation
  url: https://community.cyclr.com/user-documentation/api/introduction-to-the-cyclr-api
- group: docs
  title: ''
  type: APIReference
  url: https://cyclr.com/developers/api-reference
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cyclr.com/resources/developer
- group: operate
  title: ''
  type: Support
  url: https://support.portal.cyclr.com/servicedesk/customer/portals
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cyclr.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.cyclr.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cyclr.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cyclr.com/terms-and-conditions
- group: build
  title: ''
  type: Integrations
  url: https://cyclr.com/connectors
- group: commercial
  title: ''
  type: Pricing
  url: https://cyclr.com/product/pricing
- group: other
  title: ''
  type: CaseStudies
  url: https://cyclr.com/case-studies
- group: learn
  title: ''
  type: Webinars
  url: https://cyclr.com/resources/webinars
- group: company
  title: ''
  type: Blog
  url: https://cyclr.com/blog
- group: other
  title: ''
  type: Branding
  url: https://cyclr.com/brand
- group: company
  title: ''
  type: Partners
  url: https://cyclr.com/become-a-partner
- group: auth
  title: ''
  type: Security
  url: https://cyclr.com/security-and-compliance
- group: auth
  title: ''
  type: GDPR
  url: https://cyclr.com/legal/gdpr-compliance
- group: commercial
  title: ''
  type: ServiceLevelAgreement
  url: https://cyclr.com/sla
- group: operate
  title: ''
  type: ChangeLog
  url: https://community.cyclr.com/user-documentation/release-notes/introduction-to-release-notes
- group: start
  title: ''
  type: Login
  url: https://my.cyclr.com/account/login
- group: other
  title: ''
  type: GetStarted
  url: https://cyclr.com/get-started
- group: design
  href: https://artifacts.apis.io/cyclr/vocabulary/cyclr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cyclr-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cyclr/rules/cyclr-api-rules.yml
  title: ''
  type: Rules
  url: rules/cyclr-api-rules.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://cyclr.com/llms.txt
- group: other
  href: https://artifacts.apis.io/cyclr/compliance/cyclr-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cyclr-compliance.yml
created: '2025-06-06'
description: Cyclr is an embedded iPaaS (integration platform as a service) used by SaaS vendors to deliver native integrations to their customers without each vendor building and maintaining one-off connectors. The platform provides a connector library covering hundreds of business applications (CRM, marketing, finance, support, ERP, e-commerce), drag-and-drop integration templates, embedded LAUNCH and Marketplace UIs, custom connector creation, fully managed authentication, and workflow orchestration. Cyclr exposes a public REST API at api.cyclr.com (with regional EU / AU / UK / US2 siblings) protected by OAuth 2.0 client credentials. Account-scoped calls require an X-Cyclr-Account header to identify the target Cyclr account.
finops:
- has_sources: true
  method: derived
  name: Cyclr Finops
  primary_unit: subscription
  service_category: ''
  slug: cyclr-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cyclr.png
json_schemas:
- name: Cyclr Account
  property_count: 7
  slug: cyclr-account
- name: Cyclr Connector
  property_count: 7
  slug: cyclr-connector
- name: Cyclr Cycle
  property_count: 8
  slug: cyclr-cycle
- name: Cyclr Installed Connector
  property_count: 6
  slug: cyclr-installed-connector
- name: Cyclr Step
  property_count: 5
  slug: cyclr-step
- name: Cyclr Template
  property_count: 5
  slug: cyclr-template
jsonld:
- class_count: 0
  name: Cyclr Context
  property_count: 6
  slug: cyclr-context
layout: provider
modified: '2026-05-19'
name: Cyclr
nav: Providers
network: true
overview: 'Cyclr publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Account Connector Custom Categories API, Account Connector Properties API, Account Connectors API, and 13 more. Tagged areas include Connectors, Custom Connectors, Data Synchronization, Embedded iPaaS, and Embedded SaaS Integration.


  The Cyclr catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 4 Spectral governance rulesets.


  Cyclr''s developer surface includes changelog, getting-started guide, authentication, documentation, API reference, support, pricing, and 50 more developer resources.'
plans:
- name: Cyclr Plans Pricing
  plan_count: 7
  slug: cyclr-plans-pricing
- name: Cyclr Price Estimates
  plan_count: 0
  slug: cyclr-price-estimates
random_paper: 21
rate_limits:
- limit_count: 4
  name: Cyclr Rate Limits
  slug: cyclr-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Cyclr — api rules
  rule_count: 6
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 3
  slug: cyclr-api-rules
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Cyclr — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: cyclr-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Cyclr — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: cyclr-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Cyclr API Rules
  rule_count: 48
  severity_counts:
    error: 32
    hint: 0
    info: 4
    warn: 12
  slug: cyclr-rules
scopes:
- name: Cyclr Scopes
  scope_count: 4
  slug: cyclr-scopes
  summary_line: 4 scopes · clientCredentials
score:
  band: exemplar
  composite: 72.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.63
      facet: regulatory
      mean: 15.1
      score: 39.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 67.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.96
  coverage:
    artifact_dirs: 46
    catalog_earned: 81.0
    catalog_earned_first_party: 24.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 45.5
    contract_quality: 60.9
    developer_ergonomics: 58.7
    discoverability: 89.3
    operational_transparency: 83.3
  previous_composite: 72.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 5.9
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/cyclr/cyclr-2026-06-20T175412.png
security:
- kind: authentication
  name: Cyclr Authentication
  slug: cyclr-authentication
  summary_line: oauth2 · 3 schemes
- kind: domain-security
  name: Cyclr Domain Security
  slug: cyclr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: cyclr-authenticate
  slug: cyclr-authenticate
  url: https://artifacts.apis.io/cyclr/skills/cyclr-authenticate.md
- name: cyclr-manage-account-connectors
  slug: cyclr-manage-account-connectors
  url: https://artifacts.apis.io/cyclr/skills/cyclr-manage-account-connectors.md
- name: cyclr-manage-cycles
  slug: cyclr-manage-cycles
  url: https://artifacts.apis.io/cyclr/skills/cyclr-manage-cycles.md
- name: cyclr-manage-mcp-server
  slug: cyclr-manage-mcp-server
  url: https://artifacts.apis.io/cyclr/skills/cyclr-manage-mcp-server.md
- name: cyclr-monitor-transactions
  slug: cyclr-monitor-transactions
  url: https://artifacts.apis.io/cyclr/skills/cyclr-monitor-transactions.md
- name: cyclr-provision-account
  slug: cyclr-provision-account
  url: https://artifacts.apis.io/cyclr/skills/cyclr-provision-account.md
slug: cyclr
tags:
- Connectors
- Custom Connectors
- Data Synchronization
- Embedded iPaaS
- Embedded SaaS Integration
- Embedded UI
- Integration Platform
- Integration
- Marketplace
- Authentication
- REST API
- Software-as-a-Service
- Templates
- Webhook
- White Label
- Workflows
website: https://cyclr.com/
---
