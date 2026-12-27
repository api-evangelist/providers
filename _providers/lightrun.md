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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 5
  name: Lightrun Agentic Access
  operation_count: 67
  slug: lightrun-agentic-access
  summary_line: 67 operations · 37 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: Actions API.
  name: Lightrun Actions API
  phrasing_intents:
  - id: listActions
    intent: List log and snapshot actions
    question: Which log and snapshot actions are set up in my agent pool?
  - id: createLogAction
    intent: Add a log action to a file
    question: How do I log a variable's value when a line of code runs?
  - id: getLogResults
    intent: Get log messages from a log action
    question: What log messages did a log action produce?
  - id: getLogAction
    intent: Get a log action
    question: What condition and format does a specific log action have?
  - id: createSnapshotAction
    intent: Add a snapshot action
    question: How do I capture a snapshot of a variable's value at a line?
  - id: getSnapshotHitData
    intent: Get the data captured by a snapshot hit
    question: What values were captured in a particular snapshot hit?
  - id: getSnapshotActionHits
    intent: List snapshot hits for an action
    question: Which agents triggered a snapshot action and what did they capture?
  - id: getSnapshotAction
    intent: Get a snapshot action
    question: What expressions does a snapshot action watch?
  phrasing_ops: 9
  slug: lightrun-actions-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: Agent Pools API.
  name: Lightrun Agent Pools API
  phrasing_intents:
  - id: listAgentPools
    intent: List agent pools
    question: Which agent pools are set up for my agents?
  - id: createAgentPool
    intent: Create an agent pool
    question: How do I create a new pool for my agents?
  - id: getAgentPool
    intent: Get an agent pool
    question: What is the description of a given agent pool?
  - id: updateAgentPool
    intent: Update an agent pool
    question: Can I rename an existing agent pool?
  - id: deleteAgentPool
    intent: Delete an agent pool
    question: How do I delete an agent pool?
  - id: detachAgents
    intent: Disable an agent pool
    question: How do I disconnect active agents from a pool?
  - id: enableAgents
    intent: Re-enable an agent pool
    question: Can I turn an agent pool back on after disabling it?
  phrasing_ops: 7
  slug: lightrun-agent-pools-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: Agents API.
  name: Lightrun Agents API
  phrasing_intents:
  - id: listAgents
    intent: List agents
    question: Which agents are running in my agent pool?
  phrasing_ops: 1
  slug: lightrun-agents-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: Custom sources API.
  name: Lightrun Custom sources API
  phrasing_intents:
  - id: listCustomSources
    intent: List custom sources
    question: Which custom sources have I created?
  phrasing_ops: 1
  slug: lightrun-custom-sources-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: Debug Cases API.
  name: Lightrun Debug Cases API
  phrasing_intents:
  - id: listDebugCases
    intent: List debug cases
    question: Which debug cases have been created in my agent pool?
  - id: createDebugCase
    intent: Create a debug case
    question: How do I start a new debug case?
  - id: getDebugCase
    intent: Get a debug case
    question: How do I look up one debug case by ID?
  phrasing_ops: 3
  slug: lightrun-debug-cases-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: The Debug Runbook methods API from Lightrun — 1 operation(s) for debug runbook methods.
  name: Lightrun Debug Runbook methods API
  phrasing_intents:
  - id: getRunbookMethod
    intent: Get one method in a runbook
    question: How do I read a single method inside a debug runbook?
  phrasing_ops: 1
  slug: lightrun-debug-runbook-methods-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: Debug Runbooks API.
  name: Lightrun Debug Runbooks API
  phrasing_intents:
  - id: addRunbook
    intent: Add a runbook to a debug case
    question: How do I add a new runbook to a debug case?
  - id: stopAllRunbooks
    intent: Stop all runbooks in a debug case
    question: How do I stop every runbook running in a debug case?
  - id: getRunbook
    intent: Get a runbook in a debug case
    question: What is the status of a runbook in a debug case?
  - id: getRunbookMethod
    intent: Get a method inside a runbook
    question: How do I see the steps of a single method in a runbook?
  - id: startRunbook
    intent: Start a runbook in a debug case
    question: How do I start a runbook that is attached to a debug case?
  - id: stopRunbook
    intent: Stop a runbook in a debug case
    question: How do I stop one runbook that is running in a debug case?
  phrasing_ops: 6
  slug: lightrun-debug-runbooks-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: Debug Runbooks Configuration API.
  name: Lightrun Debug Runbooks Configuration API
  phrasing_intents:
  - id: listRunbookConfigurations
    intent: List debug runbook configurations
    question: Which debug runbooks are configured for my app?
  phrasing_ops: 1
  slug: lightrun-debug-runbooks-configuration-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: Dynamic SBOM API.
  name: Lightrun Dynamic SBOM API
  phrasing_intents:
  - id: getSBOM
    intent: Get a software bill of materials
    question: How do I get the SBOM for a package version?
  phrasing_ops: 1
  slug: lightrun-dynamic-sbom-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: Identity Management (IdM) configuration API
  name: Lightrun Identity Management (IdM) configuration API
  phrasing_intents:
  - id: getAuthConfig
    intent: Get the IdM authentication settings
    question: What login method is configured for my identity management?
  - id: setAuthConfig
    intent: Set the IdM authentication settings
    question: How do I change the login method for identity management?
  - id: getProvisioningConfig
    intent: Get the IdM provisioning settings
    question: What provisioning settings are configured for identity management?
  - id: setProvisioningConfig
    intent: Set the IdM provisioning settings
    question: How do I enable just-in-time provisioning for identity management?
  phrasing_ops: 4
  slug: lightrun-identity-management-idm-configuration-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: Just-In-Time Access API.
  name: Lightrun Just-In-Time Access API
  phrasing_intents:
  - id: listTempAccesses
    intent: List active temporary access sessions
    question: Which temporary access sessions are currently active?
  - id: addTempAccess
    intent: Grant temporary access to users
    question: How do I give a few engineers temporary access to agent pools?
  - id: revokeTempAccess
    intent: Revoke temporary access
    question: How do I revoke a temporary access session?
  phrasing_ops: 3
  slug: lightrun-just-in-time-access-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: Company License API.
  name: Lightrun License API
  phrasing_intents:
  - id: getCompanyLicense
    intent: Get the company license
    question: What is the current license for my organization?
  - id: updateCompanyLicense
    intent: Update the company license
    question: How do I upload a new license for my organization?
  phrasing_ops: 2
  slug: lightrun-license-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: Lightrun feature flags status API.
  name: Lightrun feature flags status API
  phrasing_intents:
  - id: getFeatureConfig
    intent: Get the status of Lightrun feature flags
    question: Which Lightrun feature flags are currently turned on?
  - id: setFeatureConfig
    intent: Toggle feature flags on or off
    question: How do I turn on a feature flag for everyone in a deployment?
  phrasing_ops: 2
  slug: lightrun-lightrun-feature-flags-status-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: Loaded packages API.
  name: Lightrun Loaded packages API
  phrasing_intents:
  - id: listLoadedPackages
    intent: List packages loaded in agent pools
    question: Which npm packages are loaded in my agent pools right now?
  phrasing_ops: 1
  slug: lightrun-loaded-packages-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: SMTP connectivity configuration API
  name: Lightrun SMTP connectivity configuration API
  phrasing_intents:
  - id: get
    intent: Get the SMTP connectivity configuration
    question: What SMTP settings are currently configured for Lightrun connectivity?
  - id: set
    intent: Set the SMTP connectivity configuration
    question: How do I configure a custom SMTP server for Lightrun connectivity?
  phrasing_ops: 2
  slug: lightrun-smtp-connectivity-configuration-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: System access API key management API.
  name: Lightrun System access API key API
  phrasing_intents:
  - id: getSystemApiKeyList
    intent: List a company's system API keys
    question: Which system API keys exist for my company?
  - id: createSystemApiKey
    intent: Create a system API key
    question: How do I issue a new system API key for a company?
  - id: updateSystemApiKeyLabel
    intent: Rename a system API key
    question: Can I relabel an existing system API key?
  - id: deleteSystemApiKey
    intent: Delete a system API key
    question: How do I revoke a leaked system API key?
  phrasing_ops: 4
  slug: lightrun-system-access-api-key-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: Tags API.
  name: Lightrun Tags API
  phrasing_intents:
  - id: listTags
    intent: List tags
    question: What tags have been defined in my agent pool?
  phrasing_ops: 1
  slug: lightrun-tags-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: User Groups API.
  name: Lightrun User Groups API
  phrasing_intents:
  - id: listGroups
    intent: List user groups
    question: Which user groups exist in my company?
  - id: createGroup
    intent: Create a user group
    question: How do I create a new group of users?
  - id: getGroup
    intent: Get a user group
    question: What agent pools does a particular group have?
  - id: updateGroup
    intent: Update a user group
    question: Can I rename an existing group?
  - id: deleteGroup
    intent: Delete a user group
    question: How do I delete a user group?
  - id: addMembers
    intent: Add members to a group
    question: How do I add users to an existing group?
  - id: removeMembers
    intent: Remove members from a group
    question: How do I remove several users from a group at once?
  - id: updateMember
    intent: Update a group member's roles
    question: How do I make a member of a group an admin?
  phrasing_ops: 8
  slug: lightrun-user-groups-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: Users API.
  name: Lightrun Users API
  phrasing_intents:
  - id: listUsers
    intent: List company users
    question: Who are the users in my company?
  - id: createUser
    intent: Create a company user
    question: How do I add a new developer to my company?
  - id: getUser
    intent: Get a company user
    question: What roles and permissions does a particular user have?
  - id: updateUser
    intent: Update a company user
    question: How do I rename an existing user?
  - id: deleteUser
    intent: Delete a company user
    question: How do I permanently remove a user from my company?
  - id: disable
    intent: Disable a company user
    question: How do I deactivate a user without deleting them?
  - id: enable
    intent: Enable a disabled company user
    question: How do I reactivate a disabled user?
  phrasing_ops: 7
  slug: lightrun-users-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: Watched packages API.
  name: Lightrun Watched packages API
  phrasing_intents:
  - id: listWatchedPackages
    intent: List watched packages
    question: Which packages am I watching for runtime events?
  - id: addWatchedPackages
    intent: Add packages to the watch list
    question: How do I start watching a new package for runtime events?
  - id: removeWatchedPackages
    intent: Remove packages from the watch list
    question: How do I stop watching a package?
  - id: updateWatchedPackage
    intent: Update a watched package
    question: How do I change the classes a watched package is instrumented for?
  phrasing_ops: 4
  slug: lightrun-watched-packages-api
artifact_total: 53
asyncapis:
- description: ''
  name: Lightrun Webhooks
  slug: lightrun-webhooks
collections:
- collection_type: open
  name: Lightrun Actions API
  slug: open-lightrun-actions-api
- collection_type: open
  name: Lightrun Actions Agent Pools API
  slug: open-lightrun-agent-pools-api
- collection_type: open
  name: Lightrun Actions Agents API
  slug: open-lightrun-agents-api
- collection_type: open
  name: Lightrun Actions Custom sources API
  slug: open-lightrun-custom-sources-api
- collection_type: open
  name: Lightrun Actions Debug Cases API
  slug: open-lightrun-debug-cases-api
- collection_type: open
  name: Lightrun Actions Debug Runbook methods API
  slug: open-lightrun-debug-runbook-methods-api
- collection_type: open
  name: Lightrun Actions Debug Runbooks API
  slug: open-lightrun-debug-runbooks-api
- collection_type: open
  name: Lightrun Actions Debug Runbooks Configuration API
  slug: open-lightrun-debug-runbooks-configuration-api
- collection_type: open
  name: Lightrun Actions Dynamic SBOM API
  slug: open-lightrun-dynamic-sbom-api
- collection_type: open
  name: Lightrun Actions Identity Management (IdM) configuration API
  slug: open-lightrun-identity-management-idm-configuration-api
- collection_type: open
  name: Lightrun Actions Just-In-Time Access API
  slug: open-lightrun-just-in-time-access-api
- collection_type: open
  name: Lightrun Actions License API
  slug: open-lightrun-license-api
- collection_type: open
  name: Lightrun Actions Lightrun feature flags status API
  slug: open-lightrun-lightrun-feature-flags-status-api
- collection_type: open
  name: Lightrun Actions Loaded packages API
  slug: open-lightrun-loaded-packages-api
- collection_type: open
  name: Lightrun Actions SMTP connectivity configuration API
  slug: open-lightrun-smtp-connectivity-configuration-api
- collection_type: open
  name: Lightrun Actions System access API key API
  slug: open-lightrun-system-access-api-key-api
- collection_type: open
  name: Lightrun Actions Tags API
  slug: open-lightrun-tags-api
- collection_type: open
  name: Lightrun Actions User Groups API
  slug: open-lightrun-user-groups-api
- collection_type: open
  name: Lightrun Actions Users API
  slug: open-lightrun-users-api
- collection_type: open
  name: Lightrun Actions Watched packages API
  slug: open-lightrun-watched-packages-api
common:
- group: commercial
  href: https://artifacts.apis.io/lightrun/plans/lightrun-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lightrun-plans-pricing.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/lightrun/overview
- group: company
  title: ''
  type: BlogRSS
  url: https://lightrun.com/feed/
- group: other
  href: https://artifacts.apis.io/lightrun/capabilities/lightrun-capability-edges.yml
  title: Lightrun Business Capability Map
  type: CapabilityMap
  url: capabilities/lightrun-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://lightrun.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.lightrun.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lightrun.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lightrun.com/public-api/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.lightrun.com/get-started/
- group: company
  title: ''
  type: Blog
  url: https://lightrun.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lightrun-platform
- group: commercial
  title: ''
  type: Pricing
  url: https://lightrun.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.lightrun.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lightrun.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lightrun.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.lightrun.com/release_notes/functionality-changes-deprecations/
- group: operate
  href: https://artifacts.apis.io/lightrun/changelog/lightrun-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lightrun-changelog.yml
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://docs.lightrun.com/release_notes/lightrun-release-notes/
- group: design
  href: https://artifacts.apis.io/lightrun/lifecycle/lightrun-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lightrun-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/lightrun/mcp/lightrun-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lightrun-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lightrun/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/lightrun/agentic-access/lightrun-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lightrun-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/lightrun/cli/lightrun-cli.yml
  title: ''
  type: CLI
  url: cli/lightrun-cli.yml
- group: build
  href: https://artifacts.apis.io/lightrun/packages/lightrun-packages.yml
  title: ''
  type: Packages
  url: packages/lightrun-packages.yml
- group: build
  href: https://artifacts.apis.io/lightrun/packages/lightrun-packages.yml
  title: ''
  type: SDKs
  url: packages/lightrun-packages.yml
- group: design
  href: https://artifacts.apis.io/lightrun/asyncapi/lightrun-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/lightrun-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/lightrun/authentication/lightrun-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lightrun-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lightrun/scopes/lightrun-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lightrun-scopes.yml
- group: design
  href: https://artifacts.apis.io/lightrun/conventions/lightrun-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lightrun-conventions.yml
- group: design
  href: https://artifacts.apis.io/lightrun/errors/lightrun-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lightrun-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lightrun/data-model/lightrun-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lightrun-data-model.yml
- group: design
  href: https://artifacts.apis.io/lightrun/conformance/lightrun-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lightrun-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.lightrun.com/
- group: auth
  href: https://artifacts.apis.io/lightrun/security/lightrun-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lightrun-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/lightrun/security/lightrun-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lightrun-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lightrun/well-known/lightrun-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lightrun-well-known.yml
- group: other
  href: https://artifacts.apis.io/lightrun/well-known/lightrun-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/lightrun-openid-configuration.json
- group: agent
  href: https://artifacts.apis.io/lightrun/llms/lightrun-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lightrun-llms.txt
- group: other
  href: https://artifacts.apis.io/lightrun/overlays/lightrun-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lightrun-public-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/lightrun/privacy/lightrun-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lightrun-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/lightrun/deprecation/lightrun-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/lightrun-deprecation-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lightrun-platform/lightrun-ai
created: '2026-07-17'
description: Lightrun is a developer-native observability and live-debugging platform. Language agents embedded in a running JVM, Python, Node.js or .NET process accept dynamic actions — logs, snapshots, counters, tic-toc timings and custom metrics — placed on a file and line while the application keeps serving traffic, so engineers can inspect production behavior without redeploying, restarting or attaching a traditional debugger. The platform is driven from JetBrains, VS Code and Visual Studio plugins, a Java CLI, a bearer-authenticated Public REST API, and a published MCP server that gives AI coding assistants live runtime context. Around that core it adds agent-pool RBAC, PII redaction, SSO and SCIM provisioning, and a Dynamic SBOM surface that reports which third-party packages are actually reachable at runtime.
finops:
- has_sources: true
  method: derived
  name: Lightrun Finops
  primary_unit: ''
  service_category: ''
  slug: lightrun-finops
  template: true
image: https://lightrun.com/
layout: provider
mcp_servers:
- description: Connect AI assistants to live runtime context for production debugging.
  name: Lightrun MCP Server
  slug: com-lightrun-mcp-server
modified: '2026-10-06'
name: Lightrun
nav: Providers
network: true
overview: 'Lightrun publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Actions API, Agent Pools API, Agents API, and 17 more. Tagged areas include Company, Developer Tools, Observability, Debugging, and Monitoring.


  The Lightrun catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Lightrun''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, changelog, and 35 more developer resources.'
plans:
- name: Lightrun Plans Pricing
  plan_count: 5
  slug: lightrun-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Lightrun API Rules
  rule_count: 55
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 10
  slug: lightrun-rules
score:
  band: strong
  composite: 63.3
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
    base: 61.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.27
  coverage:
    artifact_dirs: 37
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 31.8
    contract_quality: 62.2
    developer_ergonomics: 75.6
    discoverability: 75.0
    operational_transparency: 45.2
  previous_composite: 63.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 20
    mcp: first-party
    skills: first-party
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
screenshot: https://apis.io/screenshots/lightrun/lightrun-2026-07-25T225125.png
security:
- kind: authentication
  name: Lightrun Authentication
  slug: lightrun-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Lightrun Domain Security
  slug: lightrun-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Lightrun Trust Center
  slug: lightrun-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 4
skills:
- name: lightrun-ask-prod
  slug: lightrun-ask-prod
  url: https://artifacts.apis.io/lightrun/skills/lightrun-ask-prod.md
- name: lightrun-error-remediation-automation
  slug: lightrun-error-remediation-automation
  url: https://artifacts.apis.io/lightrun/skills/lightrun-error-remediation-automation.md
- name: lightrun-live-runtime-debugging
  slug: lightrun-live-runtime-debugging
  url: https://artifacts.apis.io/lightrun/skills/lightrun-live-runtime-debugging.md
- name: lightrun-runtime-aware-pr-review
  slug: lightrun-runtime-aware-pr-review
  url: https://artifacts.apis.io/lightrun/skills/lightrun-runtime-aware-pr-review.md
slug: lightrun
tags:
- Company
- Developer Tools
- Observability
- Debugging
- Monitoring
- Logging
- Application Performance
- Agent Skills
- MCP
- DevOps
website: https://lightrun.com/
---
