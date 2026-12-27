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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
  score: 32.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 64
  human_in_the_loop: 0
  name: Onecli Agentic Access
  operation_count: 116
  slug: onecli-agentic-access
  summary_line: 116 operations · 64 acting
api_count: 1
apis:
- baseURL: https://api.onecli.sh/v1
  baseurl_source: declared
  description: Endpoints agents and orchestrators use to bootstrap gateway access (container config, credential stubs, gateway skill).
  name: Onecli Agent Setup API
  phrasing_intents:
  - id: getContainerConfig
    intent: Get the gateway config for an agent
    question: What proxy settings and CA certificate does an agent need to route through the gateway?
  - id: listCredentialStubs
    intent: List agent frameworks with credential stubs
    question: Which agent frameworks have credential stubs available?
  - id: getCredentialStub
    intent: Get a credential stub for an agent
    question: How do I get a placeholder credential file for an agent framework?
  - id: getGatewaySkill
    intent: Get the gateway skill instructions
    question: What instructions does a coding agent need to work behind the gateway?
  phrasing_ops: 4
  slug: onecli-agent-setup-api
- baseURL: https://api.onecli.sh/v1
  baseurl_source: declared
  description: Manage agents and their access tokens, secrets, and configuration.
  name: Onecli Agents API
  phrasing_intents:
  - id: listAgents
    intent: List agents in the project
    question: Which agents exist in my project?
  - id: createAgent
    intent: Create an agent
    question: How do I create a new agent?
  - id: getDefaultAgent
    intent: Get the project's default agent
    question: Which agent is the default for this project?
  - id: renameAgent
    intent: Rename an agent
    question: How do I rename an agent?
  - id: deleteAgent
    intent: Delete an agent
    question: How do I delete an agent?
  - id: setDefaultAgent
    intent: Set the project's default agent
    question: How do I make an agent the default?
  - id: regenerateAgentToken
    intent: Regenerate an agent's access token
    question: How do I rotate an agent's access token?
  - id: updateAgentSecretMode
    intent: Set which secrets an agent can access
    question: How do I let an agent use only selected secrets?
  phrasing_ops: 13
  slug: onecli-agents-api
- baseURL: https://api.onecli.sh/v1
  baseurl_source: declared
  description: Long-poll for pending manual-approval requests and submit approve/deny decisions.
  name: Onecli Approvals API
  phrasing_intents:
  - id: listPendingApprovals
    intent: Wait for pending approvals
    question: How do I wait for manual approvals to arrive in my project?
  - id: submitApprovalDecision
    intent: Approve or deny a pending approval
    question: How do I approve a manual approval request?
  phrasing_ops: 2
  slug: onecli-approvals-api
- baseURL: https://api.onecli.sh/v1
  baseurl_source: declared
  description: Manage app connections (OAuth and direct credentials), BYOC configuration, permission catalogs, and blocklists.
  name: Onecli Apps API
  phrasing_intents:
  - id: listApps
    intent: List all connected apps
    question: Which apps are connected to my OneCLI account?
  - id: getApp
    intent: Get details of one app
    question: What setup instructions does a particular app need?
  - id: authorizeApp
    intent: Start OAuth for an app
    question: How do I connect an app through its OAuth flow?
  - id: connectApp
    intent: Connect an app with credentials
    question: Can I connect an app using an API key instead of OAuth?
  - id: getAppConfig
    intent: Get an app's BYOC configuration
    question: What non-secret configuration is set for a BYOC app?
  - id: upsertAppConfig
    intent: Set the BYOC configuration for an app
    question: How do I register my own credentials for an app so it can connect?
  - id: deleteAppConfig
    intent: Delete an app's BYOC configuration
    question: Can I remove an app's BYOC configuration entirely?
  - id: toggleAppConfig
    intent: Enable or disable an app's BYOC config
    question: How do I temporarily turn off an app's BYOC configuration?
  phrasing_ops: 16
  slug: onecli-apps-api
- baseURL: https://api.onecli.sh/v1
  baseurl_source: declared
  description: App connections as a top-level resource.
  name: Onecli Connections API
  phrasing_intents:
  - id: listConnections
    intent: List app connections
    question: Which apps am I connected to, like Gmail or GitHub?
  - id: renameConnection
    intent: Rename an app connection
    question: Can I change the label shown for a connected app?
  - id: disconnectConnection
    intent: Disconnect an app connection
    question: How do I remove a connected app?
  phrasing_ops: 3
  slug: onecli-connections-api
- baseURL: https://api.onecli.sh/v1
  baseurl_source: declared
  description: Migrate data from a self-hosted instance to OneCLI Cloud.
  name: Onecli Migration API
  phrasing_intents:
  - id: migrateExport
    intent: Export self-hosted data to OneCLI Cloud
    question: How do I move my self-hosted secrets and agents to OneCLI Cloud?
  phrasing_ops: 1
  slug: onecli-migration-api
- baseURL: https://api.onecli.sh/v1
  baseurl_source: declared
  description: Connect apps (OAuth and direct credentials) and manage BYOC app configuration at the organization level. Available on OneCLI Cloud and self-hosted Enterprise.
  name: Onecli Organization App Config API
  slug: onecli-organization-app-config-api
- baseURL: https://api.onecli.sh/v1
  baseurl_source: declared
  description: Long-poll for manual-approval requests across every project in the organization. Available on OneCLI Cloud and self-hosted Enterprise.
  name: Onecli Organization Approvals API
  phrasing_intents:
  - id: listOrgPendingApprovals
    intent: Wait for pending approvals across the org
    question: How do I wait for manual approvals across every project in my organization?
  phrasing_ops: 1
  slug: onecli-organization-approvals-api
- baseURL: https://api.onecli.sh/v1
  baseurl_source: declared
  description: Manage app connections at the organization level. Available on OneCLI Cloud and self-hosted Enterprise.
  name: Onecli Organization Connections API
  phrasing_intents:
  - id: listOrgConnections
    intent: List organization app connections
    question: Which apps are connected to my organization?
  - id: renameOrgConnection
    intent: Rename an organization app connection
    question: Can I change the display name of an organization connection?
  - id: deleteOrgConnection
    intent: Disconnect an organization connection
    question: How do I remove a connection from my organization?
  phrasing_ops: 3
  slug: onecli-organization-connections-api
- baseURL: https://api.onecli.sh/v1
  baseurl_source: declared
  description: Inspect and detach an organization's partner relationship. Cloud only.
  name: Onecli Organization Partner API
  phrasing_intents:
  - id: listInheritedPartnerSecrets
    intent: List partner secrets inherited by the org
    question: Which partner-level secrets is my organization currently inheriting?
  - id: getPartnerStatus
    intent: Check partner management status
    question: Is my organization still managed by a partner?
  - id: detachFromPartner
    intent: Detach from partner without losing attribution
    question: How do I stop inheriting partner secrets but keep the partner attribution?
  phrasing_ops: 3
  slug: onecli-organization-partner-api
- baseURL: https://api.onecli.sh/v1
  baseurl_source: declared
  description: Manage policy rules at the organization level. Organization rules apply across all projects. Available on OneCLI Cloud and self-hosted Enterprise.
  name: Onecli Organization Rules API
  phrasing_intents:
  - id: listOrgRules
    intent: List organization policy rules
    question: Which organization-wide policy rules are configured?
  - id: createOrgRule
    intent: Create an organization policy rule
    question: How do I block all requests to a host pattern across the organization?
  - id: getOrgRule
    intent: Get an organization rule
    question: What host pattern and action does a specific organization rule use?
  - id: updateOrgRule
    intent: Update an organization rule
    question: Can I change the action of an existing organization rule?
  - id: deleteOrgRule
    intent: Delete an organization rule
    question: How do I remove an organization policy rule?
  - id: getAppPermissions
    intent: Get organization app permissions
    question: Which tools are allowed for a provider at the organization level?
  - id: setAppPermissions
    intent: Set organization app permissions
    question: How do I change the organization-wide permissions for a provider?
  - id: getOrgRuleOverlap
    intent: Count organization rules overlapping an app
    question: How many organization rules overlap the hosts of a given provider?
  phrasing_ops: 8
  slug: onecli-organization-rules-api
- baseURL: https://api.onecli.sh/v1
  baseurl_source: declared
  description: Manage secrets at the organization level. Organization secrets apply across all projects. Available on OneCLI Cloud and self-hosted Enterprise.
  name: Onecli Organization Secrets API
  phrasing_intents:
  - id: listOrgSecrets
    intent: List organization secrets
    question: Which secrets are scoped to my organization?
  - id: createOrgSecret
    intent: Create an organization secret
    question: How do I add a new secret that applies across all projects?
  - id: updateOrgSecret
    intent: Update an organization secret
    question: Can I rotate the value of an existing organization secret?
  - id: deleteOrgSecret
    intent: Delete an organization secret
    question: How do I remove a secret from my organization?
  phrasing_ops: 4
  slug: onecli-organization-secrets-api
- baseURL: https://api.onecli.sh/v1
  baseurl_source: declared
  description: Organization-wide policy settings. Available on OneCLI Cloud and self-hosted Enterprise.
  name: Onecli Organization Settings API
  phrasing_intents:
  - id: getOrgSettings
    intent: Get organization settings
    question: What policy mode is my organization on?
  - id: updateOrgSettings
    intent: Change the organization's policy mode
    question: How do I change the organization's policy mode?
  phrasing_ops: 2
  slug: onecli-organization-settings-api
- baseURL: https://api.onecli.sh/v1
  baseurl_source: declared
  description: Cap how much an organization can spend on a partner LLM key. Owner or admin only. Cloud only.
  name: Onecli Partner Budgets API
  phrasing_intents:
  - id: listPartnerOrgBudgets
    intent: List spend budgets for an organization
    question: How much has each of my partner organizations spent on my LLM keys this period?
  - id: setPartnerOrgBudget
    intent: Cap an organization's spend on an LLM key
    question: How do I cap how much one partner organization spends on a given LLM key?
  - id: clearPartnerOrgBudget
    intent: Remove an organization's spend budget
    question: How do I lift the spend cap on an LLM key for one organization?
  phrasing_ops: 3
  slug: onecli-partner-budgets-api
- baseURL: https://api.onecli.sh/v1
  baseurl_source: declared
  description: Manage who can sign in to your partner portal. Owner or admin only. Cloud only.
  name: Onecli Partner Members API
  phrasing_intents:
  - id: listPartnerMembers
    intent: List members of the partner portal
    question: Who are the people with access to our partner portal?
  - id: addPartnerMember
    intent: Add a member to the partner portal
    question: How do I invite a colleague to the partner portal by email?
  - id: changePartnerMemberRole
    intent: Promote or demote a partner member
    question: Can I make a partner member an admin?
  - id: removePartnerMember
    intent: Remove a member from the partner portal
    question: How do I revoke a partner member's access to the portal?
  phrasing_ops: 4
  slug: onecli-partner-members-api
- baseURL: https://api.onecli.sh/v1
  baseurl_source: declared
  description: Create and manage customer organizations as a partner. Requires a Partner API key. Cloud only.
  name: Onecli Partner Organizations API
  phrasing_intents:
  - id: listPartnerOrgs
    intent: List partner organizations
    question: Which organizations have I created as a partner?
  - id: createPartnerOrg
    intent: Create a partner organization
    question: How do I create an organization for a customer?
  - id: getPartnerOrg
    intent: Get a partner organization
    question: Is a particular organization claimed yet?
  - id: deletePartnerOrg
    intent: Delete an unclaimed organization
    question: Can I delete an organization that hasn't been claimed?
  - id: reissuePartnerClaimLink
    intent: Reissue a partner organization claim link
    question: How do I give a customer a fresh claim link?
  - id: rotatePartnerOrgTokens
    intent: Rotate a partner organization's tokens
    question: How do I rotate an unclaimed organization's API keys?
  phrasing_ops: 6
  slug: onecli-partner-organizations-api
- baseURL: https://api.onecli.sh/v1
  baseurl_source: declared
  description: Manage projects within an unclaimed partner organization. Cloud only.
  name: Onecli Partner Projects API
  phrasing_intents:
  - id: listPartnerProjects
    intent: List projects in an organization
    question: Which projects does my partner organization manage?
  - id: createPartnerProject
    intent: Add a project to an organization
    question: How do I add a new project to an unclaimed organization?
  - id: deletePartnerProject
    intent: Delete a project from an organization
    question: How do I remove a project from an unclaimed organization?
  phrasing_ops: 3
  slug: onecli-partner-projects-api
- baseURL: https://api.onecli.sh/v1
  baseurl_source: declared
  description: Manage partner-level secrets inherited by every organization you manage. Cloud only.
  name: Onecli Partner Secrets API
  phrasing_intents:
  - id: listPartnerSecrets
    intent: List partner secrets
    question: Which partner-level secrets are inherited by all my managed organizations?
  - id: createPartnerSecret
    intent: Create a partner secret
    question: How do I make a partner-level secret that every managed organization inherits?
  - id: updatePartnerSecret
    intent: Update a partner secret
    question: Can I rotate the value of an existing partner secret?
  - id: deletePartnerSecret
    intent: Delete a partner secret
    question: How do I remove a partner-level secret?
  phrasing_ops: 4
  slug: onecli-partner-secrets-api
- baseURL: https://api.onecli.sh/v1
  baseurl_source: declared
  description: Manage projects within your organization. Requires admin role for create/update and owner role for delete. Cloud only.
  name: Onecli Projects API
  phrasing_intents:
  - id: listProjects
    intent: List projects in the organization
    question: Which projects exist in my organization?
  - id: createProject
    intent: Create a project
    question: How do I create a new project?
  - id: getProject
    intent: Get a project
    question: How do I look up one project by ID?
  - id: updateProject
    intent: Rename or relabel a project
    question: How do I rename a project?
  - id: deleteProject
    intent: Delete a project and its data
    question: How do I permanently delete a project?
  phrasing_ops: 5
  slug: onecli-projects-api
- baseURL: https://api.onecli.sh/v1
  baseurl_source: declared
  description: Manage policy rules that control how agents interact with external services.
  name: Onecli Rules API
  phrasing_intents:
  - id: listRules
    intent: List policy rules
    question: Which policy rules are in effect for my project?
  - id: createRule
    intent: Create a policy rule
    question: How do I block requests to a host pattern?
  - id: getRule
    intent: Get a policy rule
    question: What host pattern and action does a specific rule use?
  - id: updateRule
    intent: Update a policy rule
    question: Can I change the action on an existing rule?
  - id: deleteRule
    intent: Delete a policy rule
    question: How do I remove a policy rule?
  - id: getRulePermissions
    intent: Get app permissions at project scope
    question: Which tools does a provider have at the project scope?
  - id: setRulePermissions
    intent: Set app permissions at project scope
    question: How do I grant a tool to all agents at project scope?
  - id: getRuleOverlap
    intent: Count custom rules overlapping an app
    question: How many custom rules overlap a provider's host?
  phrasing_ops: 8
  slug: onecli-rules-api
- baseURL: https://api.onecli.sh/v1
  baseurl_source: declared
  description: Manage credentials that the gateway injects into outbound requests.
  name: Onecli Secrets API
  phrasing_intents:
  - id: listSecrets
    intent: List project secrets
    question: Which secrets are configured in my project?
  - id: createSecret
    intent: Create a secret for host and path matching
    question: How do I inject an API key into requests to a particular host?
  - id: updateSecret
    intent: Update a secret
    question: Can I change the host pattern of an existing secret?
  - id: deleteSecret
    intent: Delete a secret
    question: How do I remove a secret from the project?
  phrasing_ops: 4
  slug: onecli-secrets-api
- baseURL: https://api.onecli.sh/v1
  baseurl_source: declared
  description: Provision team members programmatically. Requires admin role. Cloud only.
  name: Onecli Team API
  phrasing_intents:
  - id: provisionUser
    intent: Pre-create a team member account with an API key
    question: How do I create a team member account that already has its own API key?
  phrasing_ops: 1
  slug: onecli-team-api
- baseURL: https://api.onecli.sh/v1
  baseurl_source: declared
  description: Manage your user profile and API keys.
  name: Onecli User API
  phrasing_intents:
  - id: getUser
    intent: Get the current user's profile
    question: Who am I logged in as?
  - id: updateUser
    intent: Update my user profile
    question: Can I change my name?
  - id: getApiKey
    intent: Get my current API key
    question: What is my current API key?
  - id: regenerateApiKey
    intent: Regenerate my API key
    question: Can I get a new API key that invalidates the old one?
  phrasing_ops: 4
  slug: onecli-user-api
- baseURL: https://api.onecli.sh/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Health check and project resource summaries.
  name: Onecli Utility API
  phrasing_intents:
  - id: getHealth
    intent: Check the API health and version
    question: Is the OneCLI API up and what version is it on?
  - id: getCounts
    intent: Get the project's resource totals
    question: How many agents, secrets and policy rules do I have in the project?
  - id: listVaults
    intent: List external vault connections
    question: Which external vaults, like 1Password, are connected to my project?
  phrasing_ops: 3
  slug: onecli-utility-api
artifact_total: 59
collections:
- collection_type: open
  name: OneCLI Agent Setup API
  slug: open-onecli-agent-setup-api
- collection_type: open
  name: OneCLI Agent Setup Agents API
  slug: open-onecli-agents-api
- collection_type: open
  name: OneCLI Agent Setup Approvals API
  slug: open-onecli-approvals-api
- collection_type: open
  name: OneCLI Agent Setup Apps API
  slug: open-onecli-apps-api
- collection_type: open
  name: OneCLI Agent Setup Connections API
  slug: open-onecli-connections-api
- collection_type: open
  name: OneCLI Agent Setup Migration API
  slug: open-onecli-migration-api
- collection_type: open
  name: OneCLI Agent Setup Organization App Config API
  slug: open-onecli-organization-app-config-api
- collection_type: open
  name: OneCLI Agent Setup Organization Approvals API
  slug: open-onecli-organization-approvals-api
- collection_type: open
  name: OneCLI Agent Setup Organization Connections API
  slug: open-onecli-organization-connections-api
- collection_type: open
  name: OneCLI Agent Setup Organization Partner API
  slug: open-onecli-organization-partner-api
- collection_type: open
  name: OneCLI Agent Setup Organization Rules API
  slug: open-onecli-organization-rules-api
- collection_type: open
  name: OneCLI Agent Setup Organization Secrets API
  slug: open-onecli-organization-secrets-api
- collection_type: open
  name: OneCLI Agent Setup Organization Settings API
  slug: open-onecli-organization-settings-api
- collection_type: open
  name: OneCLI Agent Setup Partner Budgets API
  slug: open-onecli-partner-budgets-api
- collection_type: open
  name: OneCLI Agent Setup Partner Members API
  slug: open-onecli-partner-members-api
- collection_type: open
  name: OneCLI Agent Setup Partner Organizations API
  slug: open-onecli-partner-organizations-api
- collection_type: open
  name: OneCLI Agent Setup Partner Projects API
  slug: open-onecli-partner-projects-api
- collection_type: open
  name: OneCLI Agent Setup Partner Secrets API
  slug: open-onecli-partner-secrets-api
- collection_type: open
  name: OneCLI Agent Setup Projects API
  slug: open-onecli-projects-api
- collection_type: open
  name: OneCLI Agent Setup Rules API
  slug: open-onecli-rules-api
- collection_type: open
  name: OneCLI Agent Setup Secrets API
  slug: open-onecli-secrets-api
- collection_type: open
  name: OneCLI Agent Setup Team API
  slug: open-onecli-team-api
- collection_type: open
  name: OneCLI Agent Setup User API
  slug: open-onecli-user-api
- collection_type: open
  name: OneCLI Agent Setup Utility API
  slug: open-onecli-utility-api
common:
- group: operate
  href: https://artifacts.apis.io/onecli/rate-limits/onecli-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/onecli-rate-limits.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://onecli.sh/pricing
- group: commercial
  href: https://artifacts.apis.io/onecli/plans/onecli-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/onecli-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.onecli.sh/
- group: other
  href: https://artifacts.apis.io/onecli/capabilities/onecli-capability-edges.yml
  title: Onecli Business Capability Map
  type: CapabilityMap
  url: capabilities/onecli-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/onecli/overlays/onecli-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/onecli-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/onecli/security/onecli-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onecli-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/onecli/agentic-access/onecli-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/onecli-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/onecli/authentication/onecli-authentication.yml
  title: ''
  type: Authentication
  url: authentication/onecli-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://onecli.sh
- group: docs
  title: ''
  type: Documentation
  url: https://onecli.sh/docs
- group: docs
  title: ''
  type: APIReference
  url: https://onecli.sh/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://onecli.sh/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://onecli.sh/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.onecli.sh
- group: commercial
  title: ''
  type: TermsOfService
  url: https://onecli.sh/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://onecli.sh/privacy
- group: company
  title: ''
  type: Blog
  url: https://onecli.sh/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/onecli
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/PSztzsQB3g
- group: build
  href: https://artifacts.apis.io/onecli/packages/onecli-packages.yml
  title: ''
  type: Packages
  url: packages/onecli-packages.yml
- group: build
  href: https://artifacts.apis.io/onecli/packages/onecli-packages.yml
  title: ''
  type: SDKs
  url: packages/onecli-packages.yml
- group: build
  href: https://artifacts.apis.io/onecli/cli/onecli-cli.yml
  title: ''
  type: CLI
  url: cli/onecli-cli.yml
- group: agent
  href: https://artifacts.apis.io/onecli/mcp/onecli-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/onecli-mcp.yml
- group: agent
  href: https://artifacts.apis.io/onecli/llms/onecli-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onecli-llms.txt
- group: design
  href: https://artifacts.apis.io/onecli/conventions/onecli-conventions.yml
  title: ''
  type: Conventions
  url: conventions/onecli-conventions.yml
- group: design
  href: https://artifacts.apis.io/onecli/errors/onecli-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/onecli-error-codes.yml
- group: design
  href: https://artifacts.apis.io/onecli/lifecycle/onecli-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/onecli-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/onecli/changelog/onecli-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/onecli-changelog.yml
- group: design
  href: https://artifacts.apis.io/onecli/conformance/onecli-conformance.yml
  title: ''
  type: Conformance
  url: conformance/onecli-conformance.yml
- group: design
  href: https://artifacts.apis.io/onecli/data-model/onecli-data-model.yml
  title: ''
  type: DataModel
  url: data-model/onecli-data-model.yml
- group: agent
  href: https://artifacts.apis.io/onecli/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/onecli/terms/onecli-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/onecli-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/onecli/privacy/onecli-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/onecli-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/onecli/eligibility/onecli-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/onecli-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/onecli/ai-preferences/onecli-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/onecli-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/onecli/data-license/onecli-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/onecli-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/onecli/onecli-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.onecli.sh/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://onecli.sh/.well-known/agent-skills/index.json
created: '2026-07-17'
description: OneCLI is an open-source credential gateway and identity layer for AI agents. Agents connect to Gmail, GitHub, Slack, AWS, Jira and 50+ other services through a network-layer proxy that injects real API keys and OAuth tokens at request time, so the agent only ever sees placeholder credential stubs and a compromised or misbehaving agent can never leak secrets. Teams get per-agent access control, policy rules (allow, block, rate-limit, manual approval), a built-in encrypted secrets vault, and full audit logs. The REST API manages agents, secrets, policy rules, and app connections programmatically; OneCLI runs as hosted Cloud or as a self-hosted (Docker) community edition. Founded by ex-Argon Security / Aqua Security engineers and backed by Y Combinator; licensed Apache-2.0.
finops:
- has_sources: true
  method: derived
  name: Onecli Finops
  primary_unit: subscription
  service_category: ''
  slug: onecli-finops
  template: false
image: https://onecli.sh/og.png
layout: provider
modified: '2026-07-20'
name: Onecli
nav: Providers
network: true
overview: 'Onecli publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Agent Setup API, Agents API, Approvals API, and 21 more. Tagged areas include Company, Security, Identity, AI Agents, and Secrets Management.


  The Onecli catalog on APIs.io includes 1 Spectral governance ruleset.


  Onecli''s developer surface includes pricing, authentication, documentation, API reference, getting-started guide, signup flow, engineering blog, and 33 more developer resources.'
plans:
- name: Onecli Plans Pricing
  plan_count: 4
  slug: onecli-plans-pricing
- name: Onecli Price Estimates
  plan_count: 0
  slug: onecli-price-estimates
random_paper: 34
rate_limits:
- limit_count: 0
  name: Onecli Rate Limits
  slug: onecli-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Onecli API Rules
  rule_count: 53
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 12
  slug: onecli-rules
score:
  band: strong
  composite: 57.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.58
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 57.0
    developer_ergonomics: 73.8
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 57.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 24
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/onecli/onecli-2026-08-07T190306.png
security:
- kind: authentication
  name: Onecli Authentication
  slug: onecli-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Onecli Domain Security
  slug: onecli-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Connect an app and enforce a policy rule
  slug: onecli-connect-app-and-govern
  url: https://artifacts.apis.io/onecli/skills/onecli-connect-app-and-govern.md
- name: Handle manual-approval requests
  slug: onecli-handle-approvals
  url: https://artifacts.apis.io/onecli/skills/onecli-handle-approvals.md
- name: Provision a OneCLI agent with scoped credentials
  slug: onecli-provision-agent
  url: https://artifacts.apis.io/onecli/skills/onecli-provision-agent.md
slug: onecli
tags:
- Company
- Security
- Identity
- AI Agents
- Secrets Management
- Credentials
- Gateways
- OAuth
- Developer Tools
- MCP
- Vault
- Authentication
website: https://www.onecli.sh/
---
