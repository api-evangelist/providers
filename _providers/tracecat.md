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
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 425
  human_in_the_loop: 15
  name: Tracecat Agentic Access
  operation_count: 767
  slug: tracecat-agentic-access
  summary_line: 767 operations · 425 acting · 15 human-in-the-loop
api_count: 2
apis:
- description: Remote MCP server that lets agent harnesses such as Claude Code, Codex, Copilot and Cursor build, edit and run Tracecat workflows, cases, tables, integrations and agent presets. Authenticates with a b
  name: Tracecat MCP
  slug: tracecat-mcp
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: Action management
  name: Tracecat Actions API
  slug: tracecat-actions-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The admin:agent API from Tracecat, for admin:agent.
  name: Tracecat Admin:agent API
  slug: tracecat-admin-agent-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The admin API from Tracecat, for admin.
  name: Tracecat Admin API
  slug: tracecat-admin-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The admin:build API from Tracecat, for admin:build.
  name: Tracecat Admin:build API
  slug: tracecat-admin-build-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The admin:maintenance API from Tracecat, for admin:maintenance.
  name: Tracecat Admin:maintenance API
  slug: tracecat-admin-maintenance-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The admin:managed-resources API from Tracecat, for admin:managed-resources.
  name: Tracecat Admin:managed Resources API
  slug: tracecat-admin-managed-resources-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The admin:organizations API from Tracecat, for admin:organizations.
  name: Tracecat Admin:organizations API
  slug: tracecat-admin-organizations-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The admin:registry API from Tracecat, for admin:registry.
  name: Tracecat Admin:registry API
  slug: tracecat-admin-registry-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The admin:settings API from Tracecat, for admin:settings.
  name: Tracecat Admin:settings API
  slug: tracecat-admin-settings-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The admin:slack-app API from Tracecat, for admin:slack-app.
  name: Tracecat Admin:slack App API
  slug: tracecat-admin-slack-app-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The admin:tiers API from Tracecat, for admin:tiers.
  name: Tracecat Admin:tiers API
  slug: tracecat-admin-tiers-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The admin:users API from Tracecat, for admin:users.
  name: Tracecat Admin:users API
  slug: tracecat-admin-users-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The agent API from Tracecat, for agent.
  name: Tracecat Agent API
  slug: tracecat-agent-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The agent-catalog API from Tracecat, for agent-catalog.
  name: Tracecat Agent Catalog API
  slug: tracecat-agent-catalog-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The agent-channel-bots API from Tracecat, for agent-channel-bots.
  name: Tracecat Agent Channel Bots API
  slug: tracecat-agent-channel-bots-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The agent-channel-users API from Tracecat, for agent-channel-users.
  name: Tracecat Agent Channel Users API
  slug: tracecat-agent-channel-users-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The agent-channels API from Tracecat, for agent-channels.
  name: Tracecat Agent Channels API
  slug: tracecat-agent-channels-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The agent-custom-providers API from Tracecat, for agent-custom-providers.
  name: Tracecat Agent Custom Providers API
  slug: tracecat-agent-custom-providers-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The agent-folders API from Tracecat, for agent-folders.
  name: Tracecat Agent Folders API
  slug: tracecat-agent-folders-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The agent-model-access API from Tracecat, for agent-model-access.
  name: Tracecat Agent Model Access API
  slug: tracecat-agent-model-access-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The agent-peer-groups API from Tracecat, for agent-peer-groups.
  name: Tracecat Agent Peer Groups API
  slug: tracecat-agent-peer-groups-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The agent-presets API from Tracecat, for agent-presets.
  name: Tracecat Agent Presets API
  slug: tracecat-agent-presets-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The agent-session-views API from Tracecat, for agent-session-views.
  name: Tracecat Agent Session Views API
  slug: tracecat-agent-session-views-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The agent-sessions API from Tracecat, for agent-sessions.
  name: Tracecat Agent Sessions API
  slug: tracecat-agent-sessions-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The agent-skills API from Tracecat, for agent-skills.
  name: Tracecat Agent Skills API
  slug: tracecat-agent-skills-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The agent-tags API from Tracecat, for agent-tags.
  name: Tracecat Agent Tags API
  slug: tracecat-agent-tags-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The approvals API from Tracecat, for approvals.
  name: Tracecat Approvals API
  slug: tracecat-approvals-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The auth API from Tracecat, for auth.
  name: Tracecat Auth API
  slug: tracecat-auth-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The bitbucket API from Tracecat, for bitbucket.
  name: Tracecat Bitbucket API
  slug: tracecat-bitbucket-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The case-attachments API from Tracecat, for case-attachments.
  name: Tracecat Case Attachments API
  slug: tracecat-case-attachments-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The case-dropdowns API from Tracecat, for case-dropdowns.
  name: Tracecat Case Dropdowns API
  slug: tracecat-case-dropdowns-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The case-durations API from Tracecat, for case-durations.
  name: Tracecat Case Durations API
  slug: tracecat-case-durations-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The case-tags API from Tracecat, for case-tags.
  name: Tracecat Case Tags API
  slug: tracecat-case-tags-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The case-types API from Tracecat, for case-types.
  name: Tracecat Case Types API
  slug: tracecat-case-types-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The case-views API from Tracecat, for case-views.
  name: Tracecat Case Views API
  slug: tracecat-case-views-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The cases API from Tracecat, for cases.
  name: Tracecat Cases API
  slug: tracecat-cases-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The editor API from Tracecat, for editor.
  name: Tracecat Editor API
  slug: tracecat-editor-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The feature-flags API from Tracecat, for feature-flags.
  name: Tracecat Feature Flags API
  slug: tracecat-feature-flags-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The folders API from Tracecat, for folders.
  name: Tracecat Folders API
  slug: tracecat-folders-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The forms API from Tracecat, for forms.
  name: Tracecat Forms API
  slug: tracecat-forms-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The github API from Tracecat, for github.
  name: Tracecat GitHub API
  slug: tracecat-github-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The gitlab API from Tracecat, for gitlab.
  name: Tracecat GitLab API
  slug: tracecat-gitlab-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The graph API from Tracecat, for graph.
  name: Tracecat Graph API
  slug: tracecat-graph-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The info API from Tracecat, for info.
  name: Tracecat Info API
  slug: tracecat-info-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The integrations API from Tracecat, for integrations.
  name: Tracecat Integrations API
  slug: tracecat-integrations-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The invitations API from Tracecat, for invitations.
  name: Tracecat Invitations API
  slug: tracecat-invitations-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The managed-resources API from Tracecat, for managed-resources.
  name: Tracecat Managed Resources API
  slug: tracecat-managed-resources-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The mcp_access API from Tracecat, for mcp_access.
  name: Tracecat MCP Access API
  slug: tracecat-mcp-access-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The mcp-integrations API from Tracecat, for mcp-integrations.
  name: Tracecat MCP Integrations API
  slug: tracecat-mcp-integrations-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The mcp_personal_access_tokens API from Tracecat, for mcp_personal_access_tokens.
  name: Tracecat MCP Personal Access Tokens API
  slug: tracecat-mcp-personal-access-tokens-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The organization API from Tracecat, for organization.
  name: Tracecat Organization API
  slug: tracecat-organization-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The organization-secret-stores API from Tracecat, for organization-secret-stores.
  name: Tracecat Organization Secret Stores API
  slug: tracecat-organization-secret-stores-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The organization-secrets API from Tracecat, for organization-secrets.
  name: Tracecat Organization Secrets API
  slug: tracecat-organization-secrets-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The providers API from Tracecat, for providers.
  name: Tracecat Providers API
  slug: tracecat-providers-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: Public facing endpoints
  name: Tracecat Public API
  slug: tracecat-public-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The rbac API from Tracecat, for rbac.
  name: Tracecat Rbac API
  slug: tracecat-rbac-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The registry-actions API from Tracecat, for registry-actions.
  name: Tracecat Registry Actions API
  slug: tracecat-registry-actions-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The registry-repositories API from Tracecat, for registry-repositories.
  name: Tracecat Registry Repositories API
  slug: tracecat-registry-repositories-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The response-actions API from Tracecat, for response-actions.
  name: Tracecat Response Actions API
  slug: tracecat-response-actions-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The schedules API from Tracecat, for schedules.
  name: Tracecat Schedules API
  slug: tracecat-schedules-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The scim API from Tracecat, for scim.
  name: Tracecat SCIM API
  slug: tracecat-scim-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The search API from Tracecat, for search.
  name: Tracecat Search API
  slug: tracecat-search-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: Secret management
  name: Tracecat Secrets API
  slug: tracecat-secrets-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The service_accounts API from Tracecat, for service_accounts.
  name: Tracecat Service Accounts API
  slug: tracecat-service-accounts-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The settings API from Tracecat, for settings.
  name: Tracecat Settings API
  slug: tracecat-settings-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The skill-folders API from Tracecat, for skill-folders.
  name: Tracecat Skill Folders API
  slug: tracecat-skill-folders-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The skill-tags API from Tracecat, for skill-tags.
  name: Tracecat Skill Tags API
  slug: tracecat-skill-tags-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The table-folders API from Tracecat, for table-folders.
  name: Tracecat Table Folders API
  slug: tracecat-table-folders-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The tables API from Tracecat, for tables.
  name: Tracecat Tables API
  slug: tracecat-tables-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The tags API from Tracecat, for tags.
  name: Tracecat Tags API
  slug: tracecat-tags-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: Workflow triggers
  name: Tracecat Triggers API
  slug: tracecat-triggers-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The tunnels API from Tracecat, for tunnels.
  name: Tracecat Tunnels API
  slug: tracecat-tunnels-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The users API from Tracecat, for users.
  name: Tracecat Users API
  slug: tracecat-users-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: Workspace variable management
  name: Tracecat Variables API
  slug: tracecat-variables-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The vcs API from Tracecat, for vcs.
  name: Tracecat VCS API
  slug: tracecat-vcs-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The workflow-executions API from Tracecat, for workflow-executions.
  name: Tracecat Workflow Executions API
  slug: tracecat-workflow-executions-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The workflow-run-views API from Tracecat, for workflow-run-views.
  name: Tracecat Workflow Run Views API
  slug: tracecat-workflow-run-views-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: Workflow management
  name: Tracecat Workflows API
  slug: tracecat-workflows-api
- baseURL: https://platform.tracecat.com/api
  baseurl_source: declared
  description: The workspaces API from Tracecat, for workspaces.
  name: Tracecat Workspaces API
  slug: tracecat-workspaces-api
artifact_total: 101
common:
- group: agent
  href: https://artifacts.apis.io/tracecat/agentic-access/tracecat-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tracecat-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tracecat/plans/tracecat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tracecat-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tracecat/rules/tracecat-rules.yml
  title: ''
  type: Spectral
  url: rules/tracecat-rules.yml
- group: design
  href: https://artifacts.apis.io/tracecat/json-ld/tracecat-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tracecat-context.jsonld
- group: design
  href: https://artifacts.apis.io/tracecat/vocabulary/tracecat-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tracecat-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tracecat/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tracecat/data-model/tracecat-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tracecat-data-model.yml
- group: operate
  href: https://artifacts.apis.io/tracecat/changelog/tracecat-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tracecat-changelog.yml
- group: design
  href: https://artifacts.apis.io/tracecat/conventions/tracecat-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tracecat-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.tracecat.com/
- group: auth
  href: https://artifacts.apis.io/tracecat/security/tracecat-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tracecat-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/TracecatHQ/tracecat/security/policy
- group: auth
  href: https://artifacts.apis.io/tracecat/security/tracecat-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tracecat-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/tracecat/lifecycle/tracecat-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/tracecat-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tracecat/lifecycle/tracecat-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tracecat-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tracecat/errors/tracecat-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tracecat-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tracecat/conformance/tracecat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tracecat-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tracecat/llms/tracecat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tracecat-llms.txt
- group: other
  href: https://artifacts.apis.io/tracecat/a2a/tracecat-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tracecat-a2a.yml
- group: build
  href: https://artifacts.apis.io/tracecat/mcp/tracecat-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/tracecat-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tracecat/mcp/tracecat-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tracecat-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tracecat/well-known/tracecat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tracecat-well-known.yml
- group: other
  href: https://artifacts.apis.io/tracecat/hosts/tracecat-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tracecat-hosts.yml
- group: build
  href: https://artifacts.apis.io/tracecat/integrations/tracecat-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tracecat-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tracecat/vendors/tracecat-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tracecat-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tracecat/authentication/tracecat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tracecat-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tracecat/security/tracecat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tracecat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tracecat.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tracecat.com/overview/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tracecat.com/api-reference/authentication
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tracecat.com/overview/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.tracecat.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.tracecat.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tracecat.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tracecat.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tracecat.com/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TracecatHQ
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/TracecatHQ/tracecat
- group: start
  title: ''
  type: SignUp
  url: https://platform.tracecat.com
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.tracecat.com/?tab=subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.tracecat.com/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.tracecat.com/dpa
- group: other
  title: ''
  type: DataResidency
  url: https://www.tracecat.com/dpa
- group: other
  title: ''
  type: ExitAssistance
  url: https://www.tracecat.com/dpa
created: '2026-12-24'
description: Tracecat is an open-source (AGPL-3.0) AI automation platform for security teams and agents, offered as Tracecat Cloud at platform.tracecat.com and as a self-hosted deployment (Docker Compose, Kubernetes, AWS ECS Fargate, air-gapped). It combines workflow automation, case management, tables, AI agents with tool calling, a custom action registry, webhooks and workflows-as-APIs. Its REST API (Enterprise Edition, service-account bearer keys) is described by a published OpenAPI 3.1 document, and a remote MCP server at platform.tracecat.com/mcp lets coding agents build and run workflows and cases over OAuth or personal access tokens. Backed by Y Combinator.
json_schemas:
- name: CaseQuery
  property_count: 24
  slug: tracecat-case-query
- name: CaseSearchRequest
  property_count: 37
  slug: tracecat-case-search-request
- name: EffectiveEntitlements
  property_count: 21
  slug: tracecat-effective-entitlements
- name: ResponseActionCreate
  property_count: 13
  slug: tracecat-response-action-create
- name: ResponseActionRead
  property_count: 26
  slug: tracecat-response-action-read
- name: ResponseActionUpdate
  property_count: 11
  slug: tracecat-response-action-update
jsonld:
- class_count: 120
  name: Tracecat Context
  property_count: 270
  slug: tracecat-context
layout: provider
mcp_servers:
- description: Remote MCP server that lets agent harnesses (Claude Code, Codex, GitHub Copilot, Cursor, ChatGPT) build, edit and run Tracecat workflows, cases, tables, integrations, agent presets and skills. Self-ho
  name: Tracecat MCP
  slug: tracecat-mcp
modified: '2026-12-24'
name: Tracecat
nav: Providers
network: true
overview: 'Tracecat publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 80 APIs, including Actions API, Admin:agent API, Admin API, and 77 more. Tagged areas include Company, Security Automation, SOAR, Workflow Automation, and Case Management.


  The Tracecat catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tracecat''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 37 more developer resources.'
plans:
- name: Tracecat Plans Pricing
  plan_count: 3
  slug: tracecat-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Tracecat Rate Limits
  slug: tracecat-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Tracecat API Rules
  rule_count: 68
  severity_counts:
    error: 44
    hint: 0
    info: 5
    warn: 19
  slug: tracecat-rules
score:
  band: strong
  composite: 65.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.02
      facet: regulatory
      mean: 15.1
      score: 55.2
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 58.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.29
  coverage:
    artifact_dirs: 26
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 83.2
    developer_ergonomics: 43.6
    discoverability: 71.7
    operational_transparency: 35.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 79
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 55.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Tracecat Authentication
  slug: tracecat-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Tracecat Domain Security
  slug: tracecat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tracecat Vulnerability Disclosure
  slug: tracecat-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Tracecat Trust Center
  slug: tracecat-trust-center
  summary_line: SOC 2 Type 2
skill_count: 5
skills:
- name: tracecat-create-and-retrieve-action
  slug: tracecat-create-and-retrieve-action
  url: https://artifacts.apis.io/tracecat/skills/tracecat-create-and-retrieve-action.md
- name: tracecat-create-table-with-rows
  slug: tracecat-create-table-with-rows
  url: https://artifacts.apis.io/tracecat/skills/tracecat-create-table-with-rows.md
- name: tracecat-create-trigger-and-list-runs
  slug: tracecat-create-trigger-and-list-runs
  url: https://artifacts.apis.io/tracecat/skills/tracecat-create-trigger-and-list-runs.md
- name: tracecat-run-and-debug-workflow
  slug: tracecat-run-and-debug-workflow
  url: https://artifacts.apis.io/tracecat/skills/tracecat-run-and-debug-workflow.md
- name: tracecat-triage-security-case
  slug: tracecat-triage-security-case
  url: https://artifacts.apis.io/tracecat/skills/tracecat-triage-security-case.md
slug: tracecat
tags:
- Company
- Security Automation
- SOAR
- Workflow Automation
- Case Management
- AI Agents
- MCP
- Open Source
- Cybersecurity
website: https://www.tracecat.com
---
