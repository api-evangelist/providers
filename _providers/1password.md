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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: 1Password Agentic Access
  operation_count: 66
  slug: 1password-agentic-access
  summary_line: 66 operations · 24 acting
api_count: 5
apis:
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Operations for managing partner billing accounts for customers, including creating, retrieving, updating, and deleting billing accounts.
  name: 1Password Accounts API
  phrasing_intents:
  - id: createPartnerAccount
    intent: Create a partner billing account for a customer
    question: How does a partner provision a customer's billing account through the partner billing service?
  - id: getPartnerAccount
    intent: Get a partner billing account
    question: What type and status is a partner billing account?
  - id: updatePartnerAccount
    intent: Change when a partner billing account ends
    question: Can I extend a partner billing account's end date?
  - id: deletePartnerAccount
    intent: Delete a partner billing account
    question: How do I deactivate a customer's partner billing account?
  phrasing_ops: 4
  slug: 1password-accounts-api
- baseURL: https://events.1password.com
  baseurl_source: declared
  description: Retrieve information about actions performed by team members within a 1Password account, including when an action was performed and by whom, along with details about the type and object of the action.
  name: 1Password Audit Events API
  phrasing_intents:
  - id: listAuditEventsV2
    intent: List audit events
    question: Who signed in to our account and when?
  phrasing_ops: 1
  slug: 1password-audit-events-api
- baseURL: https://events.1password.com
  baseurl_source: declared
  description: Retrieve information about the authentication token being used, including its features and permissions.
  name: 1Password Introspection API
  phrasing_intents:
  - id: introspectToken
    intent: Inspect the current authentication token
    question: Which account does my current 1Password token belong to?
  phrasing_ops: 1
  slug: 1password-introspection-api
- baseURL: https://events.1password.com
  baseurl_source: declared
  description: Retrieve information about items in shared vaults that have been modified, accessed, or used, including the user who accessed the item, when it was accessed, and the vault where the item is stored.
  name: 1Password Item Usages API
  phrasing_intents:
  - id: listItemUsagesV2
    intent: List item access and usage events
    question: Who accessed which shared items and when?
  phrasing_ops: 1
  slug: 1password-item-usages-api
- baseURL: https://events.1password.com
  baseurl_source: declared
  description: 'Retrieve information about sign-in attempts to 1Password accounts, including the name and IP address of the user who attempted to sign in, when the attempt was made, and for failed attempts the cause '
  name: 1Password Sign-In Attempts API
  phrasing_intents:
  - id: listSignInAttemptsV2
    intent: List sign-in attempts to 1Password accounts
    question: Who tried to sign in to our 1Password account and from where?
  phrasing_ops: 1
  slug: 1password-sign-in-attempts-api
- baseURL: https://app.trelica.com
  baseurl_source: declared
  description: List, search and manage applications, and list the accounts (users) on an application.
  name: 1Password Applications API
  phrasing_intents:
  - id: getApiAppsV1
    intent: List managed SaaS applications
    question: Which SaaS applications are managed in my organization?
  - id: postApiAppsV1
    intent: Add a managed SaaS application
    question: How do I add a new SaaS app to my organization's management?
  - id: getApiAppsV1ByAppId
    intent: Get a managed application
    question: What is the status and risk level of one managed application?
  - id: patchApiAppsV1ById
    intent: Update a managed application
    question: How do I change the status of a managed application?
  - id: getApiAppsV1ByAppIdUsers
    intent: List users on a managed application
    question: Who has accounts on a particular managed SaaS app?
  - id: getApiAppsV1Categories
    intent: List application categories
    question: What application categories and subcategories are defined?
  - id: getApiAppsV1Customfields
    intent: List application custom fields
    question: What custom fields are defined for managed applications?
  phrasing_ops: 7
  slug: 1password-applications-api
- baseURL: https://app.trelica.com
  baseurl_source: declared
  description: 'Read your organization''s audit log: a continuous, filterable stream of events.'
  name: 1Password Audit log API
  phrasing_intents:
  - id: getApiAuditV1Logs
    intent: List audit log events
    question: Who changed what in our SaaS Manager tenant recently?
  phrasing_ops: 1
  slug: 1password-audit-log-api
- baseURL: https://app.trelica.com
  baseurl_source: declared
  description: Obtain an OAuth 2.0 access token. Use the Client Credentials flow for machine-to-machine access, or the Authorization Code flow to act on behalf of a user.
  name: 1Password Authentication API
  phrasing_intents:
  - id: postConnectToken
    intent: Request an access token
    question: How do I get an access token for my SaaS Manager app?
  - id: getConnectAuthorize
    intent: Start the authorization code flow
    question: How do I send a user to the consent screen to get an authorization code?
  phrasing_ops: 2
  slug: 1password-authentication-api
- baseURL: https://app.trelica.com
  baseurl_source: declared
  description: List and manage contracts.
  name: 1Password Contracts API
  phrasing_intents:
  - id: getApiContractsV1
    intent: List contracts
    question: Which software contracts does my organization hold?
  - id: putApiContractsV1
    intent: Create or update a contract
    question: How do I add a new software contract to SaaS Manager?
  - id: getApiContractsV1ById
    intent: Get a contract
    question: What are the details of one contract?
  - id: deleteApiContractsV1ById
    intent: Delete a contract
    question: How do I remove a contract from SaaS Manager?
  phrasing_ops: 4
  slug: 1password-contracts-api
- baseURL: https://app.trelica.com
  baseurl_source: declared
  description: List and manage devices. The endpoints live under `/api/assets`.
  name: 1Password Devices API
  phrasing_intents:
  - id: getApiAssetsV1
    intent: List devices
    question: Which devices are in my organization?
  - id: getApiAssetsV1ById
    intent: Get a device
    question: What status and location is a particular device in?
  - id: putApiAssetsV1ById
    intent: Create or replace a device
    question: How do I add a new laptop to the asset inventory?
  - id: patchApiAssetsV1ById
    intent: Update selected device fields
    question: Can I change just a device's status or location?
  - id: deleteApiAssetsV1ById
    intent: Delete a device
    question: Can I remove a decommissioned device from inventory?
  - id: getApiAssetsV1Customfields
    intent: List device custom fields
    question: What custom fields are defined for devices in my organization?
  phrasing_ops: 6
  slug: 1password-devices-api
- baseURL: https://app.trelica.com
  baseurl_source: declared
  description: List, search and manage the people in your organization.
  name: 1Password People API
  phrasing_intents:
  - id: getApiPeopleV1
    intent: List people in the organization
    question: Who are the people in my organization?
  - id: getApiPeopleV1ById
    intent: Get a person by ID or email
    question: How do I look up a person's profile by email?
  - id: putApiPeopleV1ById
    intent: Create or replace a person
    question: How do I add a new employee to SaaS Manager?
  - id: patchApiPeopleV1ById
    intent: Update a person's details
    question: How do I change a person's job title or location?
  - id: getApiPeopleV1ByIdApps
    intent: List a person's applications
    question: Which applications does a given person have accounts on?
  phrasing_ops: 5
  slug: 1password-people-api
- baseURL: https://app.trelica.com
  baseurl_source: declared
  description: 'Provision and manage users via the SCIM 2.0 protocol (RFC 7644). These endpoints follow the SCIM standard rather than the conventions used by the rest of the SaaS Manager API: they use `startIndex`/`c'
  name: 1Password SCIM API
  phrasing_intents:
  - id: getApiScimV2ResourceTypes
    intent: List SCIM resource types
    question: Which SCIM resource types does SaaS Manager expose for provisioning?
  - id: getApiScimV2Users
    intent: List users via SCIM
    question: How do I list users provisioned through SCIM?
  - id: postApiScimV2Users
    intent: Create a user via SCIM
    question: How do I provision a new user through SCIM?
  - id: getApiScimV2UsersByUserId
    intent: Get a SCIM user
    question: How do I fetch one user's SCIM record?
  - id: putApiScimV2UsersByUserId
    intent: Replace a SCIM user's attributes
    question: How do I overwrite a user's attributes in SCIM?
  - id: patchApiScimV2UsersByUserId
    intent: Patch a SCIM user
    question: How do I change a user's password with a SCIM patch?
  - id: deleteApiScimV2UsersByUserId
    intent: Remove a SCIM user's access
    question: How do I revoke a user's SaaS Manager access with SCIM?
  - id: getApiScimV2ResourceTypesUser
    intent: Get the User resource type definition
    question: What attributes does the SCIM User resource type define?
  phrasing_ops: 8
  slug: 1password-scim-api
- baseURL: https://app.trelica.com
  baseurl_source: declared
  description: List and manage teams and the team hierarchy.
  name: 1Password Teams API
  phrasing_intents:
  - id: putApiPeopleV1Teams
    intent: Create or update a team
    question: How do I create a new team or rename an existing one?
  - id: getApiPeopleV1TeamsById
    intent: Get a team
    question: What is the parent team of a given team?
  - id: deleteApiPeopleV1TeamsById
    intent: Delete a team and its members
    question: How do I remove a team and all of its members?
  - id: getApiPeopleV1TeamsList
    intent: List all teams flat
    question: Can I get every team as a flat list with parent IDs?
  - id: getApiPeopleV1TeamsTree
    intent: Get the team hierarchy as a tree
    question: Can I see the team structure as nested trees from the root?
  phrasing_ops: 5
  slug: 1password-teams-api
- baseURL: https://app.trelica.com
  baseurl_source: declared
  description: List workflows (with their triggers and steps), list their runs, and fire signals on steps that are waiting for input.
  name: 1Password Workflows API
  phrasing_intents:
  - id: getApiWorkflowsV1
    intent: List published workflows
    question: Which published workflows exist in my organization?
  - id: getApiWorkflowsV1ByWorkflowId
    intent: Get a published workflow
    question: What trigger and steps does a specific workflow have?
  - id: getApiWorkflowsV1ByWorkflowIdRuns
    intent: List a workflow's runs
    question: Which runs have been executed for a workflow?
  - id: getApiWorkflowsV1ByWorkflowIdRunsByRunId
    intent: Get a workflow run
    question: What happened in a specific workflow run?
  - id: postApiWorkflowsV1ByWorkflowIdRunsByRunIdFiredSignalsByActivityIdBySignalName
    intent: Fire a signal on a waiting workflow step
    question: How do I approve or reject a waiting step in a workflow run?
  phrasing_ops: 5
  slug: 1password-workflows-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Operations for listing API requests made to the Connect server.
  name: 1Password Activity API
  phrasing_intents:
  - id: listActivity
    intent: List API activity on the Connect server
    question: Which API requests have been made to my 1Password Connect server recently?
  phrasing_ops: 1
  slug: 1password-activity-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Operations for listing and retrieving files attached to items.
  name: 1Password Files API
  phrasing_intents:
  - id: listFiles
    intent: List files attached to an item
    question: Which files are attached to a secret item in my vault?
  - id: getFileById
    intent: Get metadata for an item file
    question: What are the details of one file attached to an item?
  - id: getFileContent
    intent: Download the raw content of an item file
    question: How do I download the actual bytes of a file attached to a secret?
  phrasing_ops: 3
  slug: 1password-files-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Operations for checking the health and status of the Connect server.
  name: 1Password Health API
  phrasing_intents:
  - id: GetHeartbeat
    intent: Check that the Connect server is up
    question: Is my 1Password Connect server responding to requests?
  - id: GetServerHealth
    intent: Check the Connect server and its dependencies
    question: Is the Connect server healthy and connected to the 1Password service?
  phrasing_ops: 2
  slug: 1password-health-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Operations for creating, reading, updating, and deleting items within vaults.
  name: 1Password Items API
  phrasing_intents:
  - id: listItems
    intent: List items in a vault
    question: What secrets are stored in a particular vault?
  - id: createItem
    intent: Create a new item in a vault
    question: How do I add a new login or note to a vault?
  - id: getItemById
    intent: Get an item's full details
    question: How do I see the full fields and URLs of one item?
  - id: replaceItem
    intent: Replace an item's fields
    question: How do I overwrite every field of an item at once?
  - id: patchItem
    intent: Patch an item's fields
    question: Can I change just one field of an item without resending the rest?
  - id: deleteItem
    intent: Delete an item from a vault
    question: How do I permanently remove an item from a vault?
  phrasing_ops: 6
  slug: 1password-items-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Operations for retrieving Prometheus-style metrics from the Connect server.
  name: 1Password Metrics API
  phrasing_intents:
  - id: GetPrometheusMetrics
    intent: Get Connect server metrics
    question: How many requests has my Connect server handled?
  phrasing_ops: 1
  slug: 1password-metrics-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Operations for listing and retrieving vaults available to the Connect server.
  name: 1Password Vaults API
  phrasing_intents:
  - id: listVaults
    intent: List vaults Connect can access
    question: Which vaults has my Connect server been authorized to access?
  - id: getVaultById
    intent: Get a vault's details
    question: How many items are in a particular vault?
  phrasing_ops: 2
  slug: 1password-vaults-api
arazzos:
- description: Confirm an item exists, then permanently delete it from its vault.
  name: 1Password Decommission an Item
  slug: 1password-decommission-item-workflow
- description: Read an item, list its attached files, select one by name, and download its content.
  name: 1Password Download an Item File
  slug: 1password-download-item-file-workflow
- description: Create a new item in a vault and read it back to confirm it was stored.
  name: 1Password Provision an Item
  slug: 1password-provision-item-workflow
- description: Create a customer partner billing account, read it back, then schedule its end date.
  name: 1Password Provision Partner Billing
  slug: 1password-provision-partner-billing-workflow
- description: Resolve a vault, locate an item by title, and read its full field values.
  name: 1Password Read an Item Secret
  slug: 1password-read-item-secret-workflow
- description: Read an item, then apply a JSON Patch to replace its password field value.
  name: 1Password Rotate an Item Password
  slug: 1password-rotate-item-password-workflow
- description: Validate the Events token, open an audit event feed from a start time, then page with the cursor.
  name: 1Password Stream Audit Events
  slug: 1password-stream-audit-events-workflow
- description: Open an item usage feed from a start time, then continue paging with the cursor while more remain.
  name: 1Password Stream Item Usages
  slug: 1password-stream-item-usages-workflow
artifact_total: 208
collections:
- collection_type: postman
  name: 1Password Connect Server API
  slug: postman-1password-connect
- collection_type: postman
  name: 1Password Events API
  slug: postman-1password-events
- collection_type: postman
  name: 1Password Partnership API
  slug: postman-1password-partnership
- collection_type: open
  name: 1Password Connect Server Accounts API
  slug: open-1password-accounts-api
- collection_type: open
  name: 1Password Connect Server Accounts Activity API
  slug: open-1password-activity-api
- collection_type: open
  name: 1Password Connect Server Accounts Audit Events API
  slug: open-1password-audit-events-api
- collection_type: open
  name: 1Password Connect Server API
  slug: open-1password-connect
- collection_type: open
  name: 1Password Events API
  slug: open-1password-events
- collection_type: open
  name: 1Password Connect Server Accounts Files API
  slug: open-1password-files-api
- collection_type: open
  name: 1Password Connect Server Accounts Health API
  slug: open-1password-health-api
- collection_type: open
  name: 1Password Connect Server Accounts Introspection API
  slug: open-1password-introspection-api
- collection_type: open
  name: 1Password Connect Server Accounts Item Usages API
  slug: open-1password-item-usages-api
- collection_type: open
  name: 1Password Connect Server Accounts Items API
  slug: open-1password-items-api
- collection_type: open
  name: 1Password Connect Server Accounts Metrics API
  slug: open-1password-metrics-api
- collection_type: open
  name: 1Password Partnership API
  slug: open-1password-partnership
- collection_type: open
  name: 1Password Connect Server Accounts Sign-In Attempts API
  slug: open-1password-sign-in-attempts-api
- collection_type: open
  name: 1Password Connect Server Accounts Vaults API
  slug: open-1password-vaults-api
common:
- group: design
  href: https://artifacts.apis.io/1password/rules/1password-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/1password-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/1password/rules/1password-rules.yml
  title: ''
  type: Spectral
  url: rules/1password-rules.yml
- group: design
  href: https://artifacts.apis.io/1password/rules/1password-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/1password-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/1password/json-ld/1password-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/1password-context.jsonld
- group: design
  href: https://artifacts.apis.io/1password/vocabulary/1password-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/1password-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/1password/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Compliance
  url: https://1password.com/security
- group: operate
  href: https://artifacts.apis.io/1password/lifecycle/1password-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/1password-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.1password.com
- group: other
  href: https://artifacts.apis.io/1password/a2a/1password-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/1password-a2a.yml
- group: other
  href: https://artifacts.apis.io/1password/hosts/1password-hosts.yml
  title: ''
  type: Hosts
  url: hosts/1password-hosts.yml
- group: build
  href: https://artifacts.apis.io/1password/integrations/1password-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/1password-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/1password/vendors/1password-vendors.yml
  title: ''
  type: Vendors
  url: vendors/1password-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://1password.com/sign-up/eu/
- group: auth
  title: ''
  type: Security
  url: https://1password.com/security
- group: commercial
  title: ''
  type: Pricing
  url: https://1password.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://1password.com/press
- group: docs
  title: ''
  type: APIReference
  url: https://www.1password.dev/
- group: auth
  href: https://artifacts.apis.io/1password/scopes/1password-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/1password-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/1password/plans/1password-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/1password-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/1password/rate-limits/1password-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/1password-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/1password/finops/1password-finops.yml
  title: ''
  type: FinOps
  url: finops/1password-finops.yml
- group: other
  href: https://artifacts.apis.io/1password/capabilities/1password-capability-edges.yml
  title: 1Password Business Capability Map
  type: CapabilityMap
  url: capabilities/1password-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/1password/overlays/1password-connect-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/1password-connect-overlay.yaml
- group: build
  href: https://artifacts.apis.io/1password/packages/1password-packages.yml
  title: ''
  type: Packages
  url: packages/1password-packages.yml
- group: agent
  href: https://artifacts.apis.io/1password/well-known/1password-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/1password-well-known.yml
- group: auth
  href: https://artifacts.apis.io/1password/well-known/1password-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/1password-security.txt
- group: agent
  href: https://artifacts.apis.io/1password/mcp/1password-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/1password-mcp.yml
- group: agent
  href: https://artifacts.apis.io/1password/llms/1password-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/1password-llms.txt
- group: design
  href: https://artifacts.apis.io/1password/conformance/1password-conformance.yml
  title: ''
  type: Conformance
  url: conformance/1password-conformance.yml
- group: design
  href: https://artifacts.apis.io/1password/errors/1password-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/1password-problem-types.yml
- group: design
  href: https://artifacts.apis.io/1password/lifecycle/1password-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/1password-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/1password/conventions/1password-conventions.yml
  title: ''
  type: Conventions
  url: conventions/1password-conventions.yml
- group: operate
  href: https://artifacts.apis.io/1password/changelog/1password-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/1password-changelog.yml
- group: build
  href: https://artifacts.apis.io/1password/cli/1password-cli.yml
  title: ''
  type: CLI
  url: cli/1password-cli.yml
- group: design
  href: https://artifacts.apis.io/1password/data-model/1password-data-model.yml
  title: ''
  type: DataModel
  url: data-model/1password-data-model.yml
- group: agent
  href: https://artifacts.apis.io/1password/agentic-access/1password-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/1password-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/1password/security/1password-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/1password-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/1password/security/1password-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/1password-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/1password/security/1password-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/1password-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/1password/authentication/1password-authentication.yml
  title: ''
  type: Authentication
  url: authentication/1password-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/1password/overview
- group: design
  href: https://artifacts.apis.io/1password/arazzo/1password-decommission-item-workflow.yml
  title: 1Password Decommission an Item
  type: Arazzo
  url: arazzo/1password-decommission-item-workflow.yml
- group: design
  href: https://artifacts.apis.io/1password/arazzo/1password-download-item-file-workflow.yml
  title: 1Password Download an Item File
  type: Arazzo
  url: arazzo/1password-download-item-file-workflow.yml
- group: design
  href: https://artifacts.apis.io/1password/arazzo/1password-provision-item-workflow.yml
  title: 1Password Provision an Item
  type: Arazzo
  url: arazzo/1password-provision-item-workflow.yml
- group: design
  href: https://artifacts.apis.io/1password/arazzo/1password-provision-partner-billing-workflow.yml
  title: 1Password Provision Partner Billing
  type: Arazzo
  url: arazzo/1password-provision-partner-billing-workflow.yml
- group: design
  href: https://artifacts.apis.io/1password/arazzo/1password-read-item-secret-workflow.yml
  title: 1Password Read an Item Secret
  type: Arazzo
  url: arazzo/1password-read-item-secret-workflow.yml
- group: design
  href: https://artifacts.apis.io/1password/arazzo/1password-rotate-item-password-workflow.yml
  title: 1Password Rotate an Item Password
  type: Arazzo
  url: arazzo/1password-rotate-item-password-workflow.yml
- group: design
  href: https://artifacts.apis.io/1password/arazzo/1password-stream-audit-events-workflow.yml
  title: 1Password Stream Audit Events
  type: Arazzo
  url: arazzo/1password-stream-audit-events-workflow.yml
- group: design
  href: https://artifacts.apis.io/1password/arazzo/1password-stream-item-usages-workflow.yml
  title: 1Password Stream Item Usages
  type: Arazzo
  url: arazzo/1password-stream-item-usages-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/1password
- group: company
  title: ''
  type: Website
  url: https://1password.com/
- group: start
  title: ''
  type: Portal
  url: https://developer.1password.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.1password.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.1password.com/docs/get-started/
- group: auth
  title: ''
  type: Authentication
  url: https://developer.1password.com/docs/connect/connect-api-reference/#authentication
- group: build
  title: Official SDKs
  type: SDKs
  url: https://developer.1password.com/docs/sdks/
- group: build
  title: Python SDK
  type: SDKs
  url: https://pypi.org/project/onepassword-sdk/
- group: build
  title: JavaScript SDK
  type: SDKs
  url: https://www.npmjs.com/package/@1password/sdk
- group: build
  title: Go SDK
  type: SDKs
  url: https://pkg.go.dev/github.com/1Password/onepassword-sdk-go
- group: build
  title: Connect Python SDK
  type: SDKs
  url: https://pypi.org/project/onepassword-connect-sdk/
- group: build
  title: Connect Node.js SDK
  type: SDKs
  url: https://www.npmjs.com/package/@1password/connect
- group: build
  title: Connect Go SDK
  type: SDKs
  url: https://pkg.go.dev/github.com/1Password/connect-sdk-go
- group: build
  title: 1Password CLI
  type: CLI
  url: https://developer.1password.com/docs/cli/
- group: company
  title: ''
  type: Blog
  url: https://blog.1password.com/
- group: operate
  title: ''
  type: Support
  url: https://support.1password.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://1password.com/legal/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://1password.com/legal/terms-of-service/
- group: start
  title: ''
  type: Signup
  url: https://start.1password.com/sign-up/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.1password.com/docs/events-api/changelog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/1Password
- group: design
  href: https://artifacts.apis.io/1password/rules/1password-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/1password-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/1password/vocabulary/1password-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/1password-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/1password/terms/1password-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/1password-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/1password/privacy/1password-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/1password-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/1password/compliance/1password-compliance.yml
  title: ''
  type: Attestations
  url: compliance/1password-compliance.yml
- group: other
  href: https://artifacts.apis.io/1password/eligibility/1password-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/1password-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/1password/data-license/1password-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/1password-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/1password/cursor-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/1password/aws-marketplace-1password-saas-manager
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/1password/1password-claude-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/1password/1password-codex-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/1password/SCAM
created: '2025-02-08'
description: 1Password is a password manager that helps individuals and businesses securely store and manage passwords, credentials, and sensitive information. The platform provides a Connect Server API for programmatic secrets management, an Events API for security monitoring and audit logging, and a Partnership API for managing partner billing accounts.
examples:
- key_count: 6
  name: 1Password Connect Api Request Example
  slug: 1password-connect-api-request-example
- key_count: 9
  name: 1Password Connect Field Example
  slug: 1password-connect-field-example
- key_count: 6
  name: 1Password Connect File Example
  slug: 1password-connect-file-example
- key_count: 0
  name: 1Password Connect Full Item Example
  slug: 1password-connect-full-item-example
- key_count: 3
  name: 1Password Connect Generator Recipe Example
  slug: 1password-connect-generator-recipe-example
- key_count: 12
  name: 1Password Connect Item Example
  slug: 1password-connect-item-example
- key_count: 0
  name: 1Password Connect Json Patch Example
  slug: 1password-connect-json-patch-example
- key_count: 2
  name: 1Password Connect Section Example
  slug: 1password-connect-section-example
- key_count: 1
  name: 1Password Connect Section Ref Example
  slug: 1password-connect-section-ref-example
- key_count: 3
  name: 1Password Connect Server Health Example
  slug: 1password-connect-server-health-example
- key_count: 2
  name: 1Password Connect Url Example
  slug: 1password-connect-url-example
- key_count: 9
  name: 1Password Connect Vault Example
  slug: 1password-connect-vault-example
- key_count: 1
  name: 1Password Connect Vault Ref Example
  slug: 1password-connect-vault-ref-example
- key_count: 0
  name: 1Password Event Example
  slug: 1password-event-example
- key_count: 14
  name: 1Password Events Audit Event Example
  slug: 1password-events-audit-event-example
- key_count: 3
  name: 1Password Events Audit Event Response Example
  slug: 1password-events-audit-event-response-example
- key_count: 7
  name: 1Password Events Event Client Example
  slug: 1password-events-event-client-example
- key_count: 5
  name: 1Password Events Event Location Example
  slug: 1password-events-event-location-example
- key_count: 3
  name: 1Password Events Event Request Example
  slug: 1password-events-event-request-example
- key_count: 3
  name: 1Password Events Event User Example
  slug: 1password-events-event-user-example
- key_count: 9
  name: 1Password Events Item Usage Example
  slug: 1password-events-item-usage-example
- key_count: 3
  name: 1Password Events Item Usage Response Example
  slug: 1password-events-item-usage-response-example
- key_count: 8
  name: 1Password Events Sign In Attempt Example
  slug: 1password-events-sign-in-attempt-example
- key_count: 3
  name: 1Password Events Sign In Attempt Response Example
  slug: 1password-events-sign-in-attempt-response-example
- key_count: 2
  name: 1Password Events Token Introspection Example
  slug: 1password-events-token-introspection-example
- key_count: 14
  name: 1Password Item Example
  slug: 1password-item-example
- key_count: 7
  name: 1Password Partnership Account Example
  slug: 1password-partnership-account-example
- key_count: 4
  name: 1Password Partnership Create Account Request Example
  slug: 1password-partnership-create-account-request-example
- key_count: 1
  name: 1Password Partnership Update Account Request Example
  slug: 1password-partnership-update-account-request-example
features:
- description: Programmatic access to 1Password vaults and items via Connect Server API
  name: Secrets Management
- description: Real-time audit log streaming of sign-in events, item usage, and audit trails
  name: Security Monitoring
- description: Provision and deprovision 1Password accounts for partner customers
  name: Partner Billing Management
- description: Official SDKs for Python, JavaScript/TypeScript, Go, and Connect-specific clients
  name: SDKs
- description: 1Password CLI for command-line secrets management and automation
  name: CLI
- description: Kubernetes operator and secrets injector for cloud-native deployments
  name: Kubernetes Integration
- description: Terraform provider to manage 1Password vault items as infrastructure
  name: Terraform Provider
- description: Load secrets from 1Password directly into GitHub Actions CI/CD pipelines
  name: GitHub Actions
finops:
- has_sources: true
  method: generated
  name: 1Password Finops
  primary_unit: seat-month
  service_category: Identity
  slug: 1password-finops
  template: false
image: /assets/icons/1password.png
integrations:
- description: Native integration via operator and secrets injector for Kubernetes deployments
  name: Kubernetes
- description: Terraform provider for managing 1Password items as infrastructure resources
  name: Terraform
- description: Ansible collection for 1Password Connect integration
  name: Ansible
- description: GitHub Actions to load and install 1Password secrets in CI/CD workflows
  name: GitHub Actions
- description: Events API Splunk integration for security event streaming
  name: Splunk
- description: Vault plugin for 1Password Connect secrets retrieval
  name: HashiCorp Vault
- description: Official Helm charts for deploying 1Password Connect on Kubernetes
  name: Helm Charts
json_schemas:
- name: Account
  property_count: 7
  slug: 1password-account
- name: APIRequest
  property_count: 6
  slug: 1password-apirequest
- name: AppPatch
  property_count: 13
  slug: 1password-app-patch
- name: AppPost
  property_count: 8
  slug: 1password-app-post
- name: App
  property_count: 21
  slug: 1password-app
- name: AuditEventResponse
  property_count: 3
  slug: 1password-audit-event-response
- name: APIRequest
  property_count: 6
  slug: 1password-connect-api-request
- name: Field
  property_count: 9
  slug: 1password-connect-field
- name: File
  property_count: 6
  slug: 1password-connect-file
- name: FullItem
  property_count: 2
  slug: 1password-connect-full-item
- name: GeneratorRecipe
  property_count: 3
  slug: 1password-connect-generator-recipe
- name: Item
  property_count: 12
  slug: 1password-connect-item
- name: JsonPatch
  property_count: 0
  slug: 1password-connect-json-patch
- name: SectionRef
  property_count: 1
  slug: 1password-connect-section-ref
- name: Section
  property_count: 2
  slug: 1password-connect-section
- name: ServerHealth
  property_count: 3
  slug: 1password-connect-server-health
- name: Url
  property_count: 2
  slug: 1password-connect-url
- name: VaultRef
  property_count: 1
  slug: 1password-connect-vault-ref
- name: Vault
  property_count: 9
  slug: 1password-connect-vault
- name: ContractPage
  property_count: 2
  slug: 1password-contract-page
- name: Contract
  property_count: 20
  slug: 1password-contract
- name: CreateAccountRequest
  property_count: 4
  slug: 1password-create-account-request
- name: CustomerAppFieldPage
  property_count: 2
  slug: 1password-customer-app-field-page
- name: CustomerAppUserPage
  property_count: 2
  slug: 1password-customer-app-user-page
- name: DeviceCustomFieldPage
  property_count: 2
  slug: 1password-device-custom-field-page
- name: DevicePage
  property_count: 2
  slug: 1password-device-page
- name: DevicePatch
  property_count: 30
  slug: 1password-device-patch
- name: Device
  property_count: 32
  slug: 1password-device
- name: EventRequest
  property_count: 3
  slug: 1password-event-request
- name: 1Password Event
  property_count: 0
  slug: 1password-event
- name: AuditEventResponse
  property_count: 3
  slug: 1password-events-audit-event-response
- name: AuditEvent
  property_count: 14
  slug: 1password-events-audit-event
- name: EventClient
  property_count: 7
  slug: 1password-events-event-client
- name: EventLocation
  property_count: 5
  slug: 1password-events-event-location
- name: EventRequest
  property_count: 3
  slug: 1password-events-event-request
- name: EventUser
  property_count: 3
  slug: 1password-events-event-user
- name: ItemUsageResponse
  property_count: 3
  slug: 1password-events-item-usage-response
- name: ItemUsage
  property_count: 9
  slug: 1password-events-item-usage
- name: SignInAttemptResponse
  property_count: 3
  slug: 1password-events-sign-in-attempt-response
- name: SignInAttempt
  property_count: 8
  slug: 1password-events-sign-in-attempt
- name: TokenIntrospection
  property_count: 2
  slug: 1password-events-token-introspection
- name: File
  property_count: 6
  slug: 1password-file
- name: HierarchicalTag
  property_count: 4
  slug: 1password-hierarchical-tag
- name: 1Password Item
  property_count: 14
  slug: 1password-item
- name: LogEvents
  property_count: 2
  slug: 1password-log-events
- name: Account
  property_count: 7
  slug: 1password-partnership-account
- name: CreateAccountRequest
  property_count: 4
  slug: 1password-partnership-create-account-request
- name: UpdateAccountRequest
  property_count: 1
  slug: 1password-partnership-update-account-request
- name: PersonAppPage
  property_count: 2
  slug: 1password-person-app-page
- name: PersonPage
  property_count: 2
  slug: 1password-person-page
- name: PersonPatch
  property_count: 17
  slug: 1password-person-patch
- name: PersonPut
  property_count: 34
  slug: 1password-person-put
- name: Person
  property_count: 31
  slug: 1password-person
- name: ScimPatch
  property_count: 5
  slug: 1password-scim-patch
- name: ScimResourceType
  property_count: 9
  slug: 1password-scim-resource-type
- name: ScimResourceTypeScimListResponse
  property_count: 5
  slug: 1password-scim-resource-type-scim-list-response
- name: ScimUser
  property_count: 24
  slug: 1password-scim-user
- name: ScimUserScimListResponse
  property_count: 5
  slug: 1password-scim-user-scim-list-response
- name: ServerHealth
  property_count: 3
  slug: 1password-server-health
- name: TeamListItem
  property_count: 3
  slug: 1password-team-list-item
- name: TeamTree
  property_count: 3
  slug: 1password-team-tree
- name: TokenIntrospection
  property_count: 2
  slug: 1password-token-introspection
- name: TokenResponse
  property_count: 5
  slug: 1password-token-response
- name: UpdateAccountRequest
  property_count: 1
  slug: 1password-update-account-request
- name: WorkflowPage
  property_count: 2
  slug: 1password-workflow-page
- name: WorkflowRunPage
  property_count: 2
  slug: 1password-workflow-run-page
json_structures:
- name: 1Password Connect Api Request Structure
  property_count: 6
  slug: 1password-connect-api-request-structure
- name: 1Password Connect Field Structure
  property_count: 9
  slug: 1password-connect-field-structure
- name: 1Password Connect File Structure
  property_count: 6
  slug: 1password-connect-file-structure
- name: 1Password Connect Full Item Structure
  property_count: 0
  slug: 1password-connect-full-item-structure
- name: 1Password Connect Generator Recipe Structure
  property_count: 3
  slug: 1password-connect-generator-recipe-structure
- name: 1Password Connect Item Structure
  property_count: 12
  slug: 1password-connect-item-structure
- name: 1Password Connect Json Patch Structure
  property_count: 0
  slug: 1password-connect-json-patch-structure
- name: 1Password Connect Section Ref Structure
  property_count: 1
  slug: 1password-connect-section-ref-structure
- name: 1Password Connect Section Structure
  property_count: 2
  slug: 1password-connect-section-structure
- name: 1Password Connect Server Health Structure
  property_count: 3
  slug: 1password-connect-server-health-structure
- name: 1Password Connect Url Structure
  property_count: 2
  slug: 1password-connect-url-structure
- name: 1Password Connect Vault Ref Structure
  property_count: 1
  slug: 1password-connect-vault-ref-structure
- name: 1Password Connect Vault Structure
  property_count: 9
  slug: 1password-connect-vault-structure
- name: 1Password Event Structure
  property_count: 0
  slug: 1password-event-structure
- name: 1Password Events Audit Event Response Structure
  property_count: 3
  slug: 1password-events-audit-event-response-structure
- name: 1Password Events Audit Event Structure
  property_count: 14
  slug: 1password-events-audit-event-structure
- name: 1Password Events Event Client Structure
  property_count: 7
  slug: 1password-events-event-client-structure
- name: 1Password Events Event Location Structure
  property_count: 5
  slug: 1password-events-event-location-structure
- name: 1Password Events Event Request Structure
  property_count: 3
  slug: 1password-events-event-request-structure
- name: 1Password Events Event User Structure
  property_count: 3
  slug: 1password-events-event-user-structure
- name: 1Password Events Item Usage Response Structure
  property_count: 3
  slug: 1password-events-item-usage-response-structure
- name: 1Password Events Item Usage Structure
  property_count: 9
  slug: 1password-events-item-usage-structure
- name: 1Password Events Sign In Attempt Response Structure
  property_count: 3
  slug: 1password-events-sign-in-attempt-response-structure
- name: 1Password Events Sign In Attempt Structure
  property_count: 8
  slug: 1password-events-sign-in-attempt-structure
- name: 1Password Events Token Introspection Structure
  property_count: 2
  slug: 1password-events-token-introspection-structure
- name: 1Password Item Structure
  property_count: 14
  slug: 1password-item-structure
- name: 1Password Partnership Account Structure
  property_count: 7
  slug: 1password-partnership-account-structure
- name: 1Password Partnership Create Account Request Structure
  property_count: 4
  slug: 1password-partnership-create-account-request-structure
- name: 1Password Partnership Update Account Request Structure
  property_count: 1
  slug: 1password-partnership-update-account-request-structure
jsonld:
- class_count: 15
  name: 1Password Connect Context
  property_count: 46
  slug: 1password-connect-context
- class_count: 0
  name: 1Password Context
  property_count: 8
  slug: 1password-context
- class_count: 13
  name: 1Password Events Context
  property_count: 43
  slug: 1password-events-context
- class_count: 4
  name: 1Password Partnership Context
  property_count: 6
  slug: 1password-partnership-context
layout: provider
mcp_servers:
- description: Official 1Password MCP server (beta). Runs locally and communicates with the 1Password desktop app. Lets MCP clients (Codex, Kiro, and other MCP-compatible clients) manage 1Password Environments and a
  name: 1Password MCP Server
  slug: 1password-mcp
modified: '2026-06-20'
name: 1Password
nav: Providers
network: true
overview: '1Password publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Accounts API, Audit Events API, Introspection API, and 17 more. Tagged areas include Password Manager, Passwords, Security, Secrets, and Canada.


  The 1Password catalog on APIs.io includes 4 JSON-LD contexts and 3 Spectral governance rulesets.


  1Password''s developer surface includes signup flow, pricing, API reference, changelog, CLI, authentication, developer portal, and 76 more developer resources.'
plans:
- name: 1Password Plans Pricing
  plan_count: 5
  slug: 1password-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 4
  name: 1Password Rate Limits
  slug: 1password-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: 1Password — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: 1password-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: 1Password API Rules
  rule_count: 64
  severity_counts:
    error: 41
    hint: 0
    info: 10
    warn: 13
  slug: 1password-rules
- authorship: unmarked
  effective_rule_count: 30
  extends: []
  name: 1Password API Rules
  rule_count: 30
  severity_counts:
    error: 13
    hint: 0
    info: 6
    warn: 11
  slug: 1password-spectral-rules
scopes:
- name: 1Password Scopes
  scope_count: 17
  slug: 1password-scopes
  summary_line: 17 scopes · clientCredentials/authorizationCode
score:
  band: exemplar
  composite: 80.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 71.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 80.5
  coverage:
    artifact_dirs: 51
    catalog_earned: 73.0
    catalog_earned_first_party: 0.0
    catalog_gap: 42.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 31.8
    contract_quality: 79.4
    developer_ergonomics: 88.8
    discoverability: 70.0
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 80.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 55.0
      total: 20
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/1password/1password-2026-06-20T162519.png
security:
- kind: authentication
  name: 1Password Authentication
  slug: 1password-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: 1Password Domain Security
  slug: 1password-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: 1Password Vulnerability Disclosure
  slug: 1password-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: 1Password Trust Center
  slug: 1password-trust-center
  summary_line: SOC 2
skill_count: 1
skills:
- name: 1-password
  slug: 1password-1-password
  url: https://artifacts.apis.io/1password/skills/1password-1-password.md
slug: 1password
tags:
- Password Manager
- Passwords
- Security
- Secrets
- Canada
use_cases:
- description: Inject secrets from 1Password into applications and containers at runtime
  name: Secrets Injection
- description: Stream and analyze sign-in events and item usage for security incident response
  name: Security Audit
- description: Export audit trails for SOC2, GDPR, and other compliance frameworks
  name: Compliance Reporting
- description: Securely provide secrets to CI/CD pipelines without hardcoding credentials
  name: CI/CD Secrets
- description: Manage secrets as part of Terraform or Ansible automation workflows
  name: Infrastructure as Code
- description: Automate provisioning of 1Password accounts for partner customer bases
  name: Partner Account Provisioning
website: https://1password.com/
---
