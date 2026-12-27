---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 0
  name: Pipedream Agentic Access
  operation_count: 62
  slug: pipedream-agentic-access
  summary_line: 62 operations · 31 acting
api_count: 2
apis:
- baseURL: https://api.pipedream.com/v1
  baseurl_source: declared
  description: The Accounts API from Pipedream — 4 operation(s) for accounts.
  name: Pipedream Accounts API
  phrasing_intents:
  - id: listAccounts
    intent: List connected accounts in a project
    question: Which external accounts are connected to my Pipedream project?
  - id: createAccount
    intent: Connect an external account to a project
    question: How do I connect a new Google account to my Pipedream project?
  - id: retrieveAccount
    intent: Get a connected account
    question: What are the details of one connected account?
  - id: deleteAccount
    intent: Disconnect an account
    question: How do I disconnect an account from my project?
  - id: deleteAccountByApp
    intent: Disconnect all accounts for an app
    question: Can I disconnect every account a user connected for one app?
  - id: deleteUserExternalUser
    intent: Remove an external user and their accounts
    question: How do I remove a user and all their connected accounts?
  phrasing_ops: 6
  slug: pipedream-accounts-api
- baseURL: https://api.pipedream.com/v1
  baseurl_source: declared
  description: The Actions API from Pipedream — 5 operation(s) for actions.
  name: Pipedream Actions API
  phrasing_intents:
  - id: listActions
    intent: List Connect actions in a project
    question: Which actions are available to build workflows with in my Pipedream project?
  - id: retrieveAction
    intent: Get an action's configuration
    question: What configuration does a specific action in my project expect?
  - id: configureActionProp
    intent: Fetch remote options for an action prop
    question: How do I get the dynamic options for an action's property before configuring it?
  - id: reloadActionProps
    intent: Reload an action's prop definitions
    question: How do I refresh an action's prop definitions after changing its configuration?
  - id: runAction
    intent: Run an action with configuration
    question: How do I execute an action in a workflow with my own settings?
  phrasing_ops: 5
  slug: pipedream-actions-api
- baseURL: https://api.pipedream.com/v1
  baseurl_source: declared
  description: The App Categories API from Pipedream — 2 operation(s) for app categories.
  name: Pipedream App Categories API
  phrasing_intents:
  - id: listAppCategories
    intent: List categories for integrated apps
    question: What categories are available for the apps I can connect to?
  - id: retrieveAppCategory
    intent: Get one app category
    question: What are the details of a specific app category?
  phrasing_ops: 2
  slug: pipedream-app-categories-api
- baseURL: https://api.pipedream.com/v1
  baseurl_source: declared
  description: The Apps API from Pipedream — 6 operation(s) for apps.
  name: Pipedream Apps API
  phrasing_intents:
  - id: listAppCategoriesBase
    intent: List integrated app categories
    question: What categories are available for integrated apps?
  - id: retrieveAppCategoryBase
    intent: Get an app category
    question: What are the details of a specific app category?
  - id: listAppsBase
    intent: List integrated apps
    question: Which integrated apps are available to add to workflows?
  - id: listApps
    intent: List Connect apps
    question: What apps can I connect to in Connect?
  - id: retrieveAppBase
    intent: Get an integrated app
    question: What does a specific integrated app offer?
  - id: retrieveApp
    intent: Get a Connect app
    question: What components does a Connect app have?
  phrasing_ops: 6
  slug: pipedream-apps-api
- baseURL: https://api.pipedream.com/v1
  baseurl_source: declared
  description: The Components API from Pipedream — 4 operation(s) for components.
  name: Pipedream Components API
  phrasing_intents:
  - id: listComponents
    intent: List available Connect components
    question: Which apps and components are available in my Pipedream project?
  - id: retrieveComponent
    intent: Get a Connect component's configuration
    question: What configuration does a specific component key need?
  - id: configureComponentProp
    intent: Fetch remote options for a component prop
    question: How do I get the dynamic options for a component's input field?
  - id: reloadComponentProps
    intent: Reload a component's prop definitions
    question: How do I refresh a component's prop definitions after changing its settings?
  phrasing_ops: 4
  slug: pipedream-components-api
- baseURL: https://api.pipedream.com/v1
  baseurl_source: declared
  description: The Deployed Triggers API from Pipedream — 7 operation(s) for deployed triggers.
  name: Pipedream Deployed Triggers API
  phrasing_intents:
  - id: listDeployedTriggers
    intent: List deployed triggers for an external user
    question: Which deployed triggers have I deployed for a given external user?
  - id: retrieveDeployedTrigger
    intent: Get a deployed trigger
    question: How do I see the configuration of one deployed trigger?
  - id: updateDeployedTrigger
    intent: Activate, rename or reconfigure a deployed trigger
    question: Can I turn a deployed trigger on or off?
  - id: deleteDeployedTrigger
    intent: Delete a deployed trigger
    question: How do I stop receiving events from a deployed trigger by deleting it?
  - id: listDeployedTriggerEvents
    intent: List recent events from a deployed trigger
    question: What events has a deployed trigger emitted recently?
  - id: listDeployedTriggerWorkflows
    intent: List workflows connected to a deployed trigger
    question: Which workflows receive events from a deployed trigger?
  - id: updateDeployedTriggerWorkflows
    intent: Connect or disconnect workflows from a deployed trigger
    question: How do I connect workflows to a deployed trigger so they receive events?
  - id: listDeployedTriggerWebhooks
    intent: List webhook URLs for a deployed trigger
    question: What webhook URLs are configured to receive events from a deployed trigger?
  phrasing_ops: 11
  slug: pipedream-deployed-triggers-api
- baseURL: https://api.pipedream.com/v1
  baseurl_source: declared
  description: The File Stash API from Pipedream — 1 operation(s) for file stash.
  name: Pipedream File Stash API
  phrasing_intents:
  - id: downloadFileStashFile
    intent: Download a file from File Stash
    question: How do I download a file I stored in File Stash?
  phrasing_ops: 1
  slug: pipedream-file-stash-api
- baseURL: https://api.pipedream.com/v1
  baseurl_source: declared
  description: The MCP API from Pipedream — 1 operation(s) for mcp.
  name: Pipedream MCP API
  phrasing_intents:
  - id: invokeMcp
    intent: Call an MCP tool or method
    question: How do I call a tool through the MCP server?
  phrasing_ops: 1
  slug: pipedream-mcp-api
- baseURL: https://api.pipedream.com/v1
  baseurl_source: declared
  description: The Projects API from Pipedream — 4 operation(s) for projects.
  name: Pipedream Projects API
  phrasing_intents:
  - id: listProjects
    intent: List Connect projects
    question: Which Connect projects are available to my workspace?
  - id: createProject
    intent: Create a Connect project
    question: How do I create a new Connect project for my workspace?
  - id: retrieveProject
    intent: Get a Connect project
    question: What are the details of one Connect project?
  - id: deleteProject
    intent: Delete a Connect project
    question: How do I delete a Connect project I no longer need?
  - id: updateProject
    intent: Update a Connect project
    question: Can I rename a Connect project or change its app name?
  - id: updateProjectLogo
    intent: Upload a logo for a Connect project
    question: How do I upload a logo for my Connect project?
  - id: retrieveProjectInfo
    intent: Get a Connect project's config and environment
    question: What configuration and environment details does a Connect project have?
  phrasing_ops: 7
  slug: pipedream-projects-api
- baseURL: https://api.pipedream.com/v1
  baseurl_source: declared
  description: The Proxy API from Pipedream — 1 operation(s) for proxy.
  name: Pipedream Proxy API
  phrasing_intents:
  - id: retrieveProxy
    intent: Proxy a GET request to an external API
    question: How do I fetch a record from an external API through my Pipedream Connect account?
  - id: postProxy
    intent: Proxy a POST request to an external API
    question: How do I create a record on an external API through my Connect account?
  - id: putProxy
    intent: Proxy a PUT request to an external API
    question: Can I update a record on an external API through my Connect account?
  - id: deleteProxy
    intent: Delete an entry via a proxy
    question: Can I delete an entry on an external site through a proxy?
  - id: patchProxy
    intent: Update an entry via a proxy
    question: Can I patch an entry on an external site through a proxy?
  phrasing_ops: 5
  slug: pipedream-proxy-api
- baseURL: https://api.pipedream.com/v1
  baseurl_source: declared
  description: The Tokens API from Pipedream — 2 operation(s) for tokens.
  name: Pipedream Tokens API
  phrasing_intents:
  - id: createToken
    intent: Create a Connect token for client-side auth
    question: How do I issue a Connect token for a user on my web app?
  - id: validateToken
    intent: Validate a Connect token
    question: Is a Connect token still valid?
  phrasing_ops: 2
  slug: pipedream-tokens-api
- baseURL: https://api.pipedream.com/v1
  baseurl_source: declared
  description: The Triggers API from Pipedream — 5 operation(s) for triggers.
  name: Pipedream Triggers API
  phrasing_intents:
  - id: listTriggers
    intent: List triggers in a project
    question: Which triggers are available in my Pipedream project?
  - id: retrieveTrigger
    intent: Get a trigger's configuration
    question: How do I see the configuration of one trigger in my project?
  - id: configureTriggerProp
    intent: Get options for a trigger prop
    question: What values can I set for a trigger's property?
  - id: reloadTriggerProps
    intent: Reload a trigger's prop definitions
    question: How do I refresh the prop definitions of a trigger?
  - id: deployTrigger
    intent: Deploy a trigger to emit events
    question: How do I start a trigger listening for events?
  phrasing_ops: 5
  slug: pipedream-triggers-api
- baseURL: https://api.pipedream.com/v1
  baseurl_source: declared
  description: The Usage API from Pipedream — 1 operation(s) for usage.
  name: Pipedream Usage API
  phrasing_intents:
  - id: listUsages
    intent: List Connect usage for a time window
    question: How many Connect calls did my account make between two timestamps?
  phrasing_ops: 1
  slug: pipedream-usage-api
- baseURL: https://api.pipedream.com/v1
  baseurl_source: declared
  description: The Users API from Pipedream — 1 operation(s) for users.
  name: Pipedream Users API
  phrasing_intents:
  - id: listUsers
    intent: List external users in a project
    question: Who are the external users connected to my Pipedream project?
  phrasing_ops: 1
  slug: pipedream-users-api
- baseURL: https://api.pipedream.com/v1
  baseurl_source: declared
  description: The Webhooks API from Pipedream — 2 operation(s) for webhooks.
  name: Pipedream Webhooks API
  phrasing_intents:
  - id: retrieveProjectEnvironmentWebhook
    intent: Get a project environment's webhook URL
    question: What URL is my project environment's webhook set to?
  - id: updateProjectEnvironmentWebhook
    intent: Set a project environment's webhook URL
    question: How do I point a project environment's webhook at my own server?
  - id: deleteProjectEnvironmentWebhook
    intent: Remove a project environment's webhook
    question: How do I stop a project environment from sending webhooks?
  - id: regenerateProjectEnvironmentWebhookSigningKey
    intent: Regenerate a project webhook signing key
    question: How do I rotate the signing key on a project webhook?
  phrasing_ops: 4
  slug: pipedream-webhooks-api
- baseURL: https://api.pipedream.com/v1
  baseurl_source: declared
  description: The OAuth API from Pipedream — 1 operation(s) for oauth.
  name: Pipedream O Auth API
  phrasing_intents:
  - id: createOauthToken
    intent: Exchange credentials for an OAuth access token
    question: How do I get an access token for the Pipedream API?
  phrasing_ops: 1
  slug: pipedream-oauth-api
arazzos:
- description: List a user's accounts for an app, inspect one, and remove all accounts for that app.
  name: Pipedream Audit and Clean Up Accounts by App
  slug: pipedream-account-audit-cleanup-workflow
- description: Browse app categories, search apps in a category, and retrieve one app's metadata.
  name: Pipedream App Discovery
  slug: pipedream-app-discovery-workflow
- description: Retrieve a component, then fetch the remote options for one of its props.
  name: Pipedream Configure a Component Prop
  slug: pipedream-configure-component-prop-workflow
- description: Mint a Connect token for an end user, connect their account, and confirm it landed.
  name: Pipedream Connect Account Onboarding
  slug: pipedream-connect-account-onboarding-workflow
- description: Find a trigger for an app, deploy it for an external user, and confirm deployment.
  name: Pipedream Deploy a Trigger
  slug: pipedream-deploy-trigger-workflow
- description: Retrieve a deployed trigger, then deactivate it via an update.
  name: Pipedream Pause a Deployed Trigger
  slug: pipedream-pause-deployed-trigger-workflow
- description: Set the project environment webhook URL, then read it back to confirm.
  name: Pipedream Configure Project Environment Webhook
  slug: pipedream-project-environment-webhook-workflow
- description: Create a Connect project, confirm it, and read its app configuration info.
  name: Pipedream Provision a Connect Project
  slug: pipedream-provision-project-workflow
- description: Retrieve a component, then reload its dynamic props from the current configuration.
  name: Pipedream Reload Dynamic Component Props
  slug: pipedream-reload-component-props-workflow
- description: Retrieve a trigger webhook, then regenerate its signing key and confirm the new key.
  name: Pipedream Rotate a Trigger Webhook Signing Key
  slug: pipedream-rotate-trigger-webhook-key-workflow
- description: Find an action for an app, inspect its props, and run it for an external user.
  name: Pipedream Discover and Run an Action
  slug: pipedream-run-action-for-app-workflow
- description: Confirm a deployed trigger, set its webhook listeners, then read them back.
  name: Pipedream Route Trigger Events to Webhooks
  slug: pipedream-set-trigger-webhooks-workflow
- description: Confirm a deployed trigger, bind it to Pipedream workflows, then read them back.
  name: Pipedream Route Trigger Events to Workflows
  slug: pipedream-set-trigger-workflows-workflow
- description: Create a Connect token for a user and validate it against a target app.
  name: Pipedream Connect Token Mint and Validate
  slug: pipedream-token-validation-workflow
- description: Retrieve a deployed trigger, then poll its most recent emitted events.
  name: Pipedream Inspect Deployed Trigger Events
  slug: pipedream-trigger-events-poll-workflow
- description: Read a project's current settings, apply updates, and confirm the new values.
  name: Pipedream Update Connect Project Settings
  slug: pipedream-update-project-settings-workflow
- description: List external users for a project, then pull Connect usage records for a window.
  name: Pipedream Connect Usage and Users Report
  slug: pipedream-usage-and-users-report-workflow
- description: List a user's accounts and deployed triggers, then delete the user and all their resources.
  name: Pipedream Offboard an External User
  slug: pipedream-user-offboarding-workflow
artifact_total: 254
collections:
- collection_type: postman
  name: Pipedream MCP Server Accounts API
  slug: postman-pipedream-accounts-api
- collection_type: postman
  name: Pipedream MCP Server Accounts Actions API
  slug: postman-pipedream-actions-api
- collection_type: postman
  name: Pipedream MCP Server Accounts App Categories API
  slug: postman-pipedream-app-categories-api
- collection_type: postman
  name: Pipedream MCP Server Accounts Apps API
  slug: postman-pipedream-apps-api
- collection_type: postman
  name: Pipedream MCP Server Accounts Components API
  slug: postman-pipedream-components-api
- collection_type: postman
  name: Pipedream MCP Server Accounts Deployed Triggers API
  slug: postman-pipedream-deployed-triggers-api
- collection_type: postman
  name: Pipedream MCP Server Accounts File Stash API
  slug: postman-pipedream-file-stash-api
- collection_type: postman
  name: Pipedream Server Accounts MCP API
  slug: postman-pipedream-mcp-api
- collection_type: postman
  name: Pipedream MCP Server Accounts OAuth API
  slug: postman-pipedream-oauth-api
- collection_type: postman
  name: Pipedream MCP Server Accounts Projects API
  slug: postman-pipedream-projects-api
- collection_type: postman
  name: Pipedream MCP Server Accounts Proxy API
  slug: postman-pipedream-proxy-api
- collection_type: postman
  name: Pipedream MCP Server Accounts Tokens API
  slug: postman-pipedream-tokens-api
- collection_type: postman
  name: Pipedream MCP Server Accounts Triggers API
  slug: postman-pipedream-triggers-api
- collection_type: postman
  name: Pipedream MCP Server Accounts Usage API
  slug: postman-pipedream-usage-api
- collection_type: postman
  name: Pipedream MCP Server Accounts Users API
  slug: postman-pipedream-users-api
- collection_type: postman
  name: Pipedream MCP Server Accounts Webhooks API
  slug: postman-pipedream-webhooks-api
- collection_type: open
  name: Pipedream MCP Server Accounts API
  slug: open-pipedream-accounts-api
- collection_type: open
  name: Pipedream MCP Server Accounts Actions API
  slug: open-pipedream-actions-api
- collection_type: open
  name: Pipedream MCP Server Accounts App Categories API
  slug: open-pipedream-app-categories-api
- collection_type: open
  name: Pipedream MCP Server Accounts Apps API
  slug: open-pipedream-apps-api
- collection_type: open
  name: Pipedream MCP Server Accounts Components API
  slug: open-pipedream-components-api
- collection_type: open
  name: Pipedream MCP Server Accounts Deployed Triggers API
  slug: open-pipedream-deployed-triggers-api
- collection_type: open
  name: Pipedream MCP Server Accounts File Stash API
  slug: open-pipedream-file-stash-api
- collection_type: open
  name: Pipedream Server Accounts MCP API
  slug: open-pipedream-mcp-api
- collection_type: open
  name: Pipedream MCP Server
  slug: open-pipedream-mcp
- collection_type: open
  name: Pipedream MCP Server Accounts OAuth API
  slug: open-pipedream-oauth-api
- collection_type: open
  name: Pipedream MCP Server Accounts Projects API
  slug: open-pipedream-projects-api
- collection_type: open
  name: Pipedream MCP Server Accounts Proxy API
  slug: open-pipedream-proxy-api
- collection_type: open
  name: Pipedream MCP Server Accounts Tokens API
  slug: open-pipedream-tokens-api
- collection_type: open
  name: Pipedream MCP Server Accounts Triggers API
  slug: open-pipedream-triggers-api
- collection_type: open
  name: Pipedream MCP Server Accounts Usage API
  slug: open-pipedream-usage-api
- collection_type: open
  name: Pipedream MCP Server Accounts Users API
  slug: open-pipedream-users-api
- collection_type: open
  name: Pipedream MCP Server Accounts Webhooks API
  slug: open-pipedream-webhooks-api
- collection_type: open
  name: Pipedream API
  slug: open-pipedream
common:
- group: design
  href: https://artifacts.apis.io/pipedream/rules/pipedream-rules.yml
  title: ''
  type: Spectral
  url: rules/pipedream-rules.yml
- group: design
  href: https://artifacts.apis.io/pipedream/rules/pipedream-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/pipedream-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/pipedream/json-ld/pipedream-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pipedream-context.jsonld
- group: agent
  href: https://artifacts.apis.io/pipedream/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pipedream/data-model/pipedream-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pipedream-data-model.yml
- group: operate
  href: https://artifacts.apis.io/pipedream/changelog/pipedream-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pipedream-changelog.yml
- group: design
  href: https://artifacts.apis.io/pipedream/errors/pipedream-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pipedream-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pipedream/conformance/pipedream-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pipedream-conformance.yml
- group: other
  href: https://artifacts.apis.io/pipedream/overlays/pipedream-accounts-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pipedream-accounts-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/pipedream/llms/pipedream-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pipedream-llms.txt
- group: other
  href: https://artifacts.apis.io/pipedream/a2a/pipedream-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/pipedream-a2a.yml
- group: agent
  href: https://artifacts.apis.io/pipedream/well-known/pipedream-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pipedream-well-known.yml
- group: other
  href: https://artifacts.apis.io/pipedream/hosts/pipedream-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pipedream-hosts.yml
- group: build
  href: https://artifacts.apis.io/pipedream/integrations/pipedream-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/pipedream-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pipedream/vendors/pipedream-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pipedream-vendors.yml
- group: build
  href: https://artifacts.apis.io/pipedream/packages/pipedream-packages.yml
  title: ''
  type: Packages
  url: packages/pipedream-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://pipedream.com/apps/trust
- group: docs
  title: ''
  type: APIReference
  url: https://pipedream.com/docs/connect/api-reference/introduction
- group: other
  href: https://artifacts.apis.io/pipedream/capabilities/pipedream-capability-edges.yml
  title: Pipedream Business Capability Map
  type: CapabilityMap
  url: capabilities/pipedream-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/pipedream/vendor-facets/pipedream-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/pipedream-vendor-facets.yml
- group: company
  title: ''
  type: Website
  url: https://www.pipedream.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/pipedream/overview
- group: agent
  href: https://artifacts.apis.io/pipedream/agentic-access/pipedream-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pipedream-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pipedream/security/pipedream-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pipedream-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pipedream/authentication/pipedream-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pipedream-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pipedream/scopes/pipedream-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pipedream-scopes.yml
- group: design
  href: https://artifacts.apis.io/pipedream/arazzo/pipedream-account-audit-cleanup-workflow.yml
  title: Pipedream Audit and Clean Up Accounts by App
  type: Arazzo
  url: arazzo/pipedream-account-audit-cleanup-workflow.yml
- group: design
  href: https://artifacts.apis.io/pipedream/arazzo/pipedream-app-discovery-workflow.yml
  title: Pipedream App Discovery
  type: Arazzo
  url: arazzo/pipedream-app-discovery-workflow.yml
- group: design
  href: https://artifacts.apis.io/pipedream/arazzo/pipedream-configure-component-prop-workflow.yml
  title: Pipedream Configure a Component Prop
  type: Arazzo
  url: arazzo/pipedream-configure-component-prop-workflow.yml
- group: design
  href: https://artifacts.apis.io/pipedream/arazzo/pipedream-connect-account-onboarding-workflow.yml
  title: Pipedream Connect Account Onboarding
  type: Arazzo
  url: arazzo/pipedream-connect-account-onboarding-workflow.yml
- group: design
  href: https://artifacts.apis.io/pipedream/arazzo/pipedream-deploy-trigger-workflow.yml
  title: Pipedream Deploy a Trigger
  type: Arazzo
  url: arazzo/pipedream-deploy-trigger-workflow.yml
- group: design
  href: https://artifacts.apis.io/pipedream/arazzo/pipedream-pause-deployed-trigger-workflow.yml
  title: Pipedream Pause a Deployed Trigger
  type: Arazzo
  url: arazzo/pipedream-pause-deployed-trigger-workflow.yml
- group: design
  href: https://artifacts.apis.io/pipedream/arazzo/pipedream-project-environment-webhook-workflow.yml
  title: Pipedream Configure Project Environment Webhook
  type: Arazzo
  url: arazzo/pipedream-project-environment-webhook-workflow.yml
- group: design
  href: https://artifacts.apis.io/pipedream/arazzo/pipedream-provision-project-workflow.yml
  title: Pipedream Provision a Connect Project
  type: Arazzo
  url: arazzo/pipedream-provision-project-workflow.yml
- group: design
  href: https://artifacts.apis.io/pipedream/arazzo/pipedream-reload-component-props-workflow.yml
  title: Pipedream Reload Dynamic Component Props
  type: Arazzo
  url: arazzo/pipedream-reload-component-props-workflow.yml
- group: design
  href: https://artifacts.apis.io/pipedream/arazzo/pipedream-rotate-trigger-webhook-key-workflow.yml
  title: Pipedream Rotate a Trigger Webhook Signing Key
  type: Arazzo
  url: arazzo/pipedream-rotate-trigger-webhook-key-workflow.yml
- group: design
  href: https://artifacts.apis.io/pipedream/arazzo/pipedream-run-action-for-app-workflow.yml
  title: Pipedream Discover and Run an Action
  type: Arazzo
  url: arazzo/pipedream-run-action-for-app-workflow.yml
- group: design
  href: https://artifacts.apis.io/pipedream/arazzo/pipedream-set-trigger-webhooks-workflow.yml
  title: Pipedream Route Trigger Events to Webhooks
  type: Arazzo
  url: arazzo/pipedream-set-trigger-webhooks-workflow.yml
- group: design
  href: https://artifacts.apis.io/pipedream/arazzo/pipedream-set-trigger-workflows-workflow.yml
  title: Pipedream Route Trigger Events to Workflows
  type: Arazzo
  url: arazzo/pipedream-set-trigger-workflows-workflow.yml
- group: design
  href: https://artifacts.apis.io/pipedream/arazzo/pipedream-token-validation-workflow.yml
  title: Pipedream Connect Token Mint and Validate
  type: Arazzo
  url: arazzo/pipedream-token-validation-workflow.yml
- group: design
  href: https://artifacts.apis.io/pipedream/arazzo/pipedream-trigger-events-poll-workflow.yml
  title: Pipedream Inspect Deployed Trigger Events
  type: Arazzo
  url: arazzo/pipedream-trigger-events-poll-workflow.yml
- group: design
  href: https://artifacts.apis.io/pipedream/arazzo/pipedream-update-project-settings-workflow.yml
  title: Pipedream Update Connect Project Settings
  type: Arazzo
  url: arazzo/pipedream-update-project-settings-workflow.yml
- group: design
  href: https://artifacts.apis.io/pipedream/arazzo/pipedream-usage-and-users-report-workflow.yml
  title: Pipedream Connect Usage and Users Report
  type: Arazzo
  url: arazzo/pipedream-usage-and-users-report-workflow.yml
- group: design
  href: https://artifacts.apis.io/pipedream/arazzo/pipedream-user-offboarding-workflow.yml
  title: Pipedream Offboard an External User
  type: Arazzo
  url: arazzo/pipedream-user-offboarding-workflow.yml
- group: start
  title: Pipedream Platform
  type: Portal
  url: https://pipedream.com/
- group: docs
  title: Pipedream Documentation
  type: Documentation
  url: https://pipedream.com/docs
- group: start
  title: Workflow Development Quickstart
  type: GettingStarted
  url: https://pipedream.com/docs/quickstart/
- group: auth
  title: API Authentication
  type: Authentication
  url: https://pipedream.com/docs/rest-api/auth
- group: docs
  title: Pipedream OpenAPI Spec (upstream)
  type: OpenAPI
  url: https://pipedream.com/docs/pipedream_openapi_swagger.json
- group: company
  title: Pipedream Blog
  type: Blog
  url: https://pipedream.com/blog/
- group: operate
  title: Product Changelog
  type: ChangeLog
  url: https://pipedream.com/docs/changelog
- group: operate
  title: Pipedream Status
  type: StatusPage
  url: https://status.pipedream.com/
- group: operate
  title: Pipedream Status Atom Feed
  type: StatusFeed
  url: https://status.pipedream.com/history.atom
- group: operate
  title: Pipedream Support
  type: Support
  url: https://pipedream.com/support
- group: operate
  title: Pipedream Community Forum
  type: Forums
  url: https://pipedream.com/community/
- group: commercial
  title: Pipedream Pricing
  type: Pricing
  url: https://pipedream.com/pricing/
- group: start
  title: Sign Up
  type: Signup
  url: https://pipedream.com/auth/signup
- group: start
  title: Log In
  type: Login
  url: https://pipedream.com/auth/login
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://pipedream.com/terms
- group: commercial
  title: Privacy Statement
  type: PrivacyPolicy
  url: https://pipedream.com/privacy
- group: auth
  title: Privacy and Security
  type: Security
  url: https://pipedream.com/docs/privacy-and-security
- group: company
  title: Pipedream on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/pipedreamhq
- group: build
  title: Pipedream GitHub Org
  type: GitHubOrg
  url: https://github.com/PipedreamHQ
- group: other
  title: Pipedream Components Monorepo (11,400+ stars)
  type: SourceRepo
  url: https://github.com/PipedreamHQ/pipedream
- group: build
  title: '@pipedream/sdk (TypeScript)'
  type: SDKs
  url: https://github.com/PipedreamHQ/pipedream-sdk-typescript
- group: build
  title: pipedream (Python)
  type: SDKs
  url: https://github.com/PipedreamHQ/pipedream-sdk-python
- group: build
  title: pipedream-java
  type: SDKs
  url: https://github.com/PipedreamHQ/pipedream-sdk-java
- group: build
  title: pipedream-go (community)
  type: SDKs
  url: https://github.com/PipedreamHQ/pipedream-go
- group: build
  title: Pipedream CLI (Homebrew)
  type: CLI
  url: https://github.com/PipedreamHQ/homebrew-pd-cli
- group: build
  title: Connect Examples
  type: SamplesRepo
  url: https://github.com/PipedreamHQ/pipedream-connect-examples
- group: build
  title: MCP Chat (184+ stars)
  type: SamplesRepo
  url: https://github.com/PipedreamHQ/mcp-chat
- group: commercial
  href: https://artifacts.apis.io/pipedream/plans/pipedream-plans-pricing.yml
  title: API Commons Plans
  type: Plans
  url: plans/pipedream-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pipedream/rate-limits/pipedream-rate-limits.yml
  title: API Commons Rate Limits
  type: RateLimits
  url: rate-limits/pipedream-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pipedream/finops/pipedream-finops.yml
  title: FOCUS-aligned FinOps profile
  type: FinOps
  url: finops/pipedream-finops.yml
- group: design
  href: https://artifacts.apis.io/pipedream/json-ld/pipedream-context.jsonld
  title: Pipedream JSON-LD context
  type: JSONLDContext
  url: json-ld/pipedream-context.jsonld
- group: design
  href: https://artifacts.apis.io/pipedream/vocabulary/pipedream-vocabulary.yml
  title: Pipedream Vocabulary
  type: Vocabulary
  url: vocabulary/pipedream-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pipedream/rules/pipedream-rules.yml
  title: Pipedream Spectral ruleset
  type: SpectralRules
  url: rules/pipedream-rules.yml
- group: other
  title: Pipedream to be acquired by Workday (2025-11-19)
  type: AcquisitionAnnouncement
  url: https://pipedream.com/blog/pipedream-to-be-acquired-by-workday/
- group: agent
  title: ''
  type: LlmsText
  url: https://pipedream.com/llms.txt
- group: other
  href: https://artifacts.apis.io/pipedream/privacy/pipedream-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pipedream-privacy-policy.yml
created: '2026-03-03'
description: 'Pipedream is a developer-centric integration platform providing three product lines: Workflows (code-level event-driven automation in Node.js/Python/Go/Bash), Connect (an embedded integration toolkit for adding customer-facing integrations and AI agents to applications, with managed OAuth for 3,000+ APIs), and a hosted MCP server exposing 10,000+ tools over JSON-RPC for AI agents. Pipedream announced an acquisition agreement with Workday on 2025-11-19.'
examples:
- key_count: 2
  name: Pipedream Create Connect Token Example
  slug: pipedream-create-connect-token-example
- key_count: 2
  name: Pipedream Deploy Trigger Example
  slug: pipedream-deploy-trigger-example
- key_count: 2
  name: Pipedream List Accounts Example
  slug: pipedream-list-accounts-example
- key_count: 2
  name: Pipedream List Apps Example
  slug: pipedream-list-apps-example
- key_count: 2
  name: Pipedream Mcp Tools Call Example
  slug: pipedream-mcp-tools-call-example
- key_count: 2
  name: Pipedream Mcp Tools List Example
  slug: pipedream-mcp-tools-list-example
- key_count: 2
  name: Pipedream Oauth Token Example
  slug: pipedream-oauth-token-example
- key_count: 2
  name: Pipedream Proxy Request Example
  slug: pipedream-proxy-request-example
- key_count: 2
  name: Pipedream Run Action Example
  slug: pipedream-run-action-example
features:
- 'Free: 100 credits/day (1 credit = 30 sec compute @ 256 MB)'
- 'Basic $29/mo: 2,000 credits/day, 30-day event history'
- 'Advanced $79/mo: 10,000 credits/day, 1-year history, custom domains'
- 'Business custom: unlimited credits, SSO/SAML, audit logs'
- 3,000+ integrated apps
- 10,000+ pre-built tools (exposed as MCP)
- Code-level workflow editor (Node.js, Python, Go, Bash)
- HTTP source endpoints (5 MB max event size)
- Schedule (cron) sources
- Webhook destinations with signing keys
- 'Connect: managed OAuth for 3,000+ APIs'
- 'Connect Proxy: signed custom HTTP requests on behalf of end-users'
- 'Connect File Stash: end-user file storage'
- 'MCP Server: hosted at remote.mcp.pipedream.net/v3 (SSE + streamable HTTP)'
- Native MCP support for OpenAI / Claude / Gemini / Vercel AI SDK
- 'REST API: 60 req/min/user limit'
- 'HTTP source: 100 req/sec/endpoint'
- Step caching for memoization
- Open-source workflow components (MIT)
finops:
- has_sources: true
  method: derived
  name: Pipedream Finops
  primary_unit: subscription
  service_category: ''
  slug: pipedream-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pipedream.png
json_schemas:
- name: Pipedream Account
  property_count: 14
  slug: pipedream-account
- name: AccountId
  property_count: 0
  slug: pipedream-accountid
- name: Pipedream App
  property_count: 9
  slug: pipedream-app
- name: AppAuthType
  property_count: 0
  slug: pipedream-appauthtype
- name: Pipedream AppCategory
  property_count: 3
  slug: pipedream-appcategory
- name: BackendClientOpts
  property_count: 4
  slug: pipedream-backendclientopts
- name: ClientOpts
  property_count: 3
  slug: pipedream-clientopts
- name: Pipedream Component
  property_count: 8
  slug: pipedream-component
- name: ComponentStash
  property_count: 0
  slug: pipedream-componentstash
- name: ComponentType
  property_count: 0
  slug: pipedream-componenttype
- name: ConfigurableProp
  property_count: 0
  slug: pipedream-configurableprop
- name: ConfigurablePropAirtableBaseId
  property_count: 2
  slug: pipedream-configurablepropairtablebaseid
- name: ConfigurablePropAirtableFieldId
  property_count: 2
  slug: pipedream-configurablepropairtablefieldid
- name: ConfigurablePropAirtableTableId
  property_count: 2
  slug: pipedream-configurablepropairtabletableid
- name: ConfigurablePropAirtableViewId
  property_count: 2
  slug: pipedream-configurablepropairtableviewid
- name: ConfigurablePropAlert
  property_count: 3
  slug: pipedream-configurablepropalert
- name: ConfigurablePropAlertType
  property_count: 0
  slug: pipedream-configurablepropalerttype
- name: ConfigurablePropAny
  property_count: 3
  slug: pipedream-configurablepropany
- name: ConfigurablePropApp
  property_count: 2
  slug: pipedream-configurablepropapp
- name: ConfigurablePropApphook
  property_count: 5
  slug: pipedream-configurablepropapphook
- name: ConfigurablePropBase
  property_count: 12
  slug: pipedream-configurablepropbase
- name: ConfigurablePropBoolean
  property_count: 3
  slug: pipedream-configurablepropboolean
- name: ConfigurablePropDataStore
  property_count: 1
  slug: pipedream-configurablepropdatastore
- name: ConfigurablePropDb
  property_count: 1
  slug: pipedream-configurablepropdb
- name: ConfigurablePropDir
  property_count: 3
  slug: pipedream-configurablepropdir
- name: ConfigurablePropDirAccessMode
  property_count: 0
  slug: pipedream-configurablepropdiraccessmode
- name: ConfigurablePropDiscord
  property_count: 1
  slug: pipedream-configurablepropdiscord
- name: ConfigurablePropDiscordChannel
  property_count: 2
  slug: pipedream-configurablepropdiscordchannel
- name: ConfigurablePropDiscordChannelArray
  property_count: 2
  slug: pipedream-configurablepropdiscordchannelarray
- name: ConfigurablePropHttp
  property_count: 2
  slug: pipedream-configurableprophttp
- name: ConfigurablePropHttpRequest
  property_count: 2
  slug: pipedream-configurableprophttprequest
- name: ConfigurablePropInteger
  property_count: 5
  slug: pipedream-configurablepropinteger
- name: ConfigurablePropIntegerArray
  property_count: 5
  slug: pipedream-configurablepropintegerarray
- name: ConfigurablePropObject
  property_count: 3
  slug: pipedream-configurablepropobject
- name: ConfigurablePropSql
  property_count: 4
  slug: pipedream-configurablepropsql
- name: ConfigurablePropSqlAuth
  property_count: 1
  slug: pipedream-configurablepropsqlauth
- name: ConfigurablePropString
  property_count: 5
  slug: pipedream-configurablepropstring
- name: ConfigurablePropStringArray
  property_count: 5
  slug: pipedream-configurablepropstringarray
- name: ConfigurablePropStringFormat
  property_count: 0
  slug: pipedream-configurablepropstringformat
- name: ConfigurablePropTimer
  property_count: 4
  slug: pipedream-configurableproptimer
- name: ConfigurablePropTimerDefault
  property_count: 0
  slug: pipedream-configurableproptimerdefault
- name: ConfigurablePropTimerOption
  property_count: 0
  slug: pipedream-configurableproptimeroption
- name: ConfigurablePropTimerStatic
  property_count: 0
  slug: pipedream-configurableproptimerstatic
- name: ConfiguredProps
  property_count: 0
  slug: pipedream-configuredprops
- name: ConfiguredPropValue
  property_count: 0
  slug: pipedream-configuredpropvalue
- name: ConfiguredPropValueAny
  property_count: 0
  slug: pipedream-configuredpropvalueany
- name: ConfiguredPropValueApp
  property_count: 1
  slug: pipedream-configuredpropvalueapp
- name: ConfiguredPropValueBoolean
  property_count: 0
  slug: pipedream-configuredpropvalueboolean
- name: ConfiguredPropValueInteger
  property_count: 0
  slug: pipedream-configuredpropvalueinteger
- name: ConfiguredPropValueObject
  property_count: 0
  slug: pipedream-configuredpropvalueobject
- name: ConfiguredPropValueSql
  property_count: 4
  slug: pipedream-configuredpropvaluesql
- name: ConfiguredPropValueString
  property_count: 0
  slug: pipedream-configuredpropvaluestring
- name: ConfiguredPropValueStringArray
  property_count: 0
  slug: pipedream-configuredpropvaluestringarray
- name: ConfigurePropOptions
  property_count: 0
  slug: pipedream-configurepropoptions
- name: ConfigurePropOpts
  property_count: 10
  slug: pipedream-configurepropopts
- name: ConfigurePropResponse
  property_count: 5
  slug: pipedream-configurepropresponse
- name: Pipedream ConnectToken
  property_count: 0
  slug: pipedream-connecttoken
- name: Pipedream ConnectUsage
  property_count: 6
  slug: pipedream-connectusage
- name: ConnectUsageResponse
  property_count: 1
  slug: pipedream-connectusageresponse
- name: CreateAccountOpts
  property_count: 5
  slug: pipedream-createaccountopts
- name: CreateOAuthTokenOpts
  property_count: 4
  slug: pipedream-createoauthtokenopts
- name: CreateOAuthTokenResponse
  property_count: 3
  slug: pipedream-createoauthtokenresponse
- name: CreateProjectOpts
  property_count: 4
  slug: pipedream-createprojectopts
- name: CreateTokenOpts
  property_count: 8
  slug: pipedream-createtokenopts
- name: CreateTokenResponse
  property_count: 3
  slug: pipedream-createtokenresponse
- name: DeleteTriggerOpts
  property_count: 1
  slug: pipedream-deletetriggeropts
- name: DeployedComponent
  property_count: 15
  slug: pipedream-deployedcomponent
- name: DeployTriggerOpts
  property_count: 8
  slug: pipedream-deploytriggeropts
- name: DeployTriggerResponse
  property_count: 1
  slug: pipedream-deploytriggerresponse
- name: DynamicProps
  property_count: 2
  slug: pipedream-dynamicprops
- name: EmittedEvent
  property_count: 4
  slug: pipedream-emittedevent
- name: Emitter
  property_count: 0
  slug: pipedream-emitter
- name: EmitterType
  property_count: 0
  slug: pipedream-emittertype
- name: ErrorResponse
  property_count: 3
  slug: pipedream-errorresponse
- name: ExternalUser
  property_count: 4
  slug: pipedream-externaluser
- name: GetAccountsResponse
  property_count: 2
  slug: pipedream-getaccountsresponse
- name: GetAppCategoryResponse
  property_count: 0
  slug: pipedream-getappcategoryresponse
- name: GetAppResponse
  property_count: 1
  slug: pipedream-getappresponse
- name: GetAppsResponse
  property_count: 2
  slug: pipedream-getappsresponse
- name: GetComponentResponse
  property_count: 1
  slug: pipedream-getcomponentresponse
- name: GetComponentsResponse
  property_count: 2
  slug: pipedream-getcomponentsresponse
- name: GetTriggerEventsResponse
  property_count: 1
  slug: pipedream-gettriggereventsresponse
- name: GetTriggerResponse
  property_count: 1
  slug: pipedream-gettriggerresponse
- name: GetTriggersResponse
  property_count: 2
  slug: pipedream-gettriggersresponse
- name: GetTriggerWebhooksResponse
  property_count: 2
  slug: pipedream-gettriggerwebhooksresponse
- name: GetTriggerWorkflowsResponse
  property_count: 1
  slug: pipedream-gettriggerworkflowsresponse
- name: GetUsersResponse
  property_count: 2
  slug: pipedream-getusersresponse
- name: GetWebhookResponse
  property_count: 1
  slug: pipedream-getwebhookresponse
- name: GetWebhookWithSigningKeyResponse
  property_count: 1
  slug: pipedream-getwebhookwithsigningkeyresponse
- name: HttpInterface
  property_count: 7
  slug: pipedream-httpinterface
- name: HttpRequestAuth
  property_count: 4
  slug: pipedream-httprequestauth
- name: HttpRequestBody
  property_count: 5
  slug: pipedream-httprequestbody
- name: HttpRequestConfig
  property_count: 7
  slug: pipedream-httprequestconfig
- name: HttpRequestField
  property_count: 2
  slug: pipedream-httprequestfield
- name: JsonRpcRequest
  property_count: 4
  slug: pipedream-jsonrpcrequest
- name: JsonRpcResponse
  property_count: 4
  slug: pipedream-jsonrpcresponse
- name: ListAccountsResponse
  property_count: 2
  slug: pipedream-listaccountsresponse
- name: ListAppCategoriesResponse
  property_count: 0
  slug: pipedream-listappcategoriesresponse
- name: ListAppsResponse
  property_count: 2
  slug: pipedream-listappsresponse
- name: ListProjectsResponse
  property_count: 2
  slug: pipedream-listprojectsresponse
- name: Observation
  property_count: 4
  slug: pipedream-observation
- name: ObservationError
  property_count: 3
  slug: pipedream-observationerror
- name: PageInfo
  property_count: 4
  slug: pipedream-pageinfo
- name: Pipedream Project
  property_count: 5
  slug: pipedream-project
- name: ProjectEnvironment
  property_count: 0
  slug: pipedream-projectenvironment
- name: ProjectInfoResponse
  property_count: 1
  slug: pipedream-projectinforesponse
- name: ProjectInfoResponseApp
  property_count: 2
  slug: pipedream-projectinforesponseapp
- name: PropOption
  property_count: 2
  slug: pipedream-propoption
- name: PropOptionNested
  property_count: 1
  slug: pipedream-propoptionnested
- name: PropOptionValue
  property_count: 0
  slug: pipedream-propoptionvalue
- name: ProxyResponse
  property_count: 0
  slug: pipedream-proxyresponse
- name: ProxyResponseBinary
  property_count: 0
  slug: pipedream-proxyresponsebinary
- name: ReloadPropsOpts
  property_count: 6
  slug: pipedream-reloadpropsopts
- name: ReloadPropsResponse
  property_count: 3
  slug: pipedream-reloadpropsresponse
- name: RunActionOpts
  property_count: 6
  slug: pipedream-runactionopts
- name: RunActionOptsStashId
  property_count: 0
  slug: pipedream-runactionoptsstashid
- name: RunActionResponse
  property_count: 4
  slug: pipedream-runactionresponse
- name: SetWebhookOpts
  property_count: 1
  slug: pipedream-setwebhookopts
- name: SetWebhookResponse
  property_count: 1
  slug: pipedream-setwebhookresponse
- name: StartConnectOpts
  property_count: 1
  slug: pipedream-startconnectopts
- name: StashId
  property_count: 0
  slug: pipedream-stashid
- name: TimerCron
  property_count: 1
  slug: pipedream-timercron
- name: TimerInterface
  property_count: 8
  slug: pipedream-timerinterface
- name: TimerInterval
  property_count: 1
  slug: pipedream-timerinterval
- name: ToolAnnotations
  property_count: 5
  slug: pipedream-toolannotations
- name: TriggerWebhook
  property_count: 4
  slug: pipedream-triggerwebhook
- name: UpdateProjectLogoOpts
  property_count: 1
  slug: pipedream-updateprojectlogoopts
- name: UpdateProjectOpts
  property_count: 4
  slug: pipedream-updateprojectopts
- name: UpdateTriggerOpts
  property_count: 4
  slug: pipedream-updatetriggeropts
- name: UpdateTriggerWebhooksOpts
  property_count: 1
  slug: pipedream-updatetriggerwebhooksopts
- name: UpdateTriggerWorkflowsOpts
  property_count: 1
  slug: pipedream-updatetriggerworkflowsopts
- name: ValidateTokenResponse
  property_count: 10
  slug: pipedream-validatetokenresponse
- name: Webhook
  property_count: 5
  slug: pipedream-webhook
- name: WebhookWithOptionalSigningKey
  property_count: 6
  slug: pipedream-webhookwithoptionalsigningkey
- name: WebhookWithSigningKey
  property_count: 6
  slug: pipedream-webhookwithsigningkey
json_structures:
- name: Pipedream Account Structure
  property_count: 14
  slug: pipedream-account-structure
- name: Pipedream App Structure
  property_count: 9
  slug: pipedream-app-structure
- name: Pipedream Appcategory Structure
  property_count: 3
  slug: pipedream-appcategory-structure
- name: Pipedream Component Structure
  property_count: 8
  slug: pipedream-component-structure
- name: Pipedream Connecttoken Structure
  property_count: 0
  slug: pipedream-connecttoken-structure
- name: Pipedream Connectusage Structure
  property_count: 6
  slug: pipedream-connectusage-structure
- name: Pipedream Project Structure
  property_count: 5
  slug: pipedream-project-structure
- name: Pipedream Structure
  property_count: 0
  slug: pipedream-structure
jsonld:
- class_count: 40
  name: Pipedream Context
  property_count: 1
  slug: pipedream-context
layout: provider
modified: '2026-05-22'
name: Pipedream
nav: Providers
network: true
overview: 'Pipedream publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Accounts API, Actions API, App Categories API, and 13 more. Tagged areas include Pipedream, Pro-Code-API-Composition, Workflows, Connect, and MCP.


  The Pipedream catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Pipedream''s developer surface includes changelog, API reference, authentication, developer portal, documentation, getting-started guide, engineering blog, and 73 more developer resources.'
plans:
- name: Pipedream Plans Pricing
  plan_count: 5
  slug: pipedream-plans-pricing
- name: Pipedream Price Estimates
  plan_count: 0
  slug: pipedream-price-estimates
random_paper: 31
rate_limits:
- limit_count: 4
  name: Pipedream Rate Limits
  slug: pipedream-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Pipedream — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: pipedream-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Pipedream API Rules
  rule_count: 9
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 7
  slug: pipedream-rules
scopes:
- name: Pipedream Scopes
  scope_count: 16
  slug: pipedream-scopes
  summary_line: 16 scopes · clientCredentials
score:
  band: exemplar
  composite: 71.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.0
      facet: regulatory
      mean: 12.1
      score: 32.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.61
  coverage:
    artifact_dirs: 45
    catalog_earned: 81.0
    catalog_earned_first_party: 12.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 78.7
    contract_governance: 31.8
    contract_quality: 76.3
    developer_ergonomics: 84.3
    discoverability: 73.2
    operational_transparency: 50.0
  previous_composite: 71.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 32.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pipedream/pipedream-2026-06-20T191726.png
security:
- kind: authentication
  name: Pipedream Authentication
  slug: pipedream-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Pipedream Domain Security
  slug: pipedream-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: pipedream-create-retrieve-delete-account
  slug: pipedream-create-retrieve-delete-account
  url: https://artifacts.apis.io/pipedream/skills/pipedream-create-retrieve-delete-account.md
- name: pipedream-deploy-trigger
  slug: pipedream-deploy-trigger
  url: https://artifacts.apis.io/pipedream/skills/pipedream-deploy-trigger.md
- name: pipedream-manage-project-environment-webhook
  slug: pipedream-manage-project-environment-webhook
  url: https://artifacts.apis.io/pipedream/skills/pipedream-manage-project-environment-webhook.md
- name: pipedream-run-action
  slug: pipedream-run-action
  url: https://artifacts.apis.io/pipedream/skills/pipedream-run-action.md
slug: pipedream
tags:
- Pipedream
- Pro-Code-API-Composition
- Workflows
- Connect
- MCP
- Embedded Integrations
- Managed Auth
- AI Agents
- Workflow Automation
- Integration
- Health
- Public APIs
website: https://www.pipedream.com/
---
