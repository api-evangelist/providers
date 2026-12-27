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
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 80
  human_in_the_loop: 2
  name: Asteroid Agentic Access
  operation_count: 143
  slug: asteroid-agentic-access
  summary_line: 143 operations · 80 acting · 2 human-in-the-loop
api_count: 2
apis:
- description: Hosted remote MCP server that lets Claude Code, Cursor, Codex and other MCP clients list, create, edit, version, publish and execute Asteroid workflows and manage profiles, secrets, environments, sche
  name: Asteroid MCP Server
  slug: asteroid-mcp-server
- baseURL: https://odyssey.asteroid.ai
  baseurl_source: declared
  description: The Agent Profile Pools API from Asteroid, for agent profile pools.
  name: Asteroid Agent Profile Pools API
  slug: asteroid-agent-profile-pools-api
- baseURL: https://odyssey.asteroid.ai
  baseurl_source: declared
  description: The Agent Profiles API from Asteroid, for agent profiles.
  name: Asteroid Agent Profiles API
  slug: asteroid-agent-profiles-api
- baseURL: https://odyssey.asteroid.ai
  baseurl_source: declared
  description: The Agents API from Asteroid, for agents.
  name: Asteroid Agents API
  slug: asteroid-agents-api
- baseURL: https://odyssey.asteroid.ai
  baseurl_source: declared
  description: The Context API from Asteroid, for context.
  name: Asteroid Context API
  slug: asteroid-context-api
- baseURL: https://odyssey.asteroid.ai
  baseurl_source: declared
  description: The Documentation API from Asteroid, for documentation.
  name: Asteroid Documentation API
  slug: asteroid-documentation-api
- baseURL: https://odyssey.asteroid.ai
  baseurl_source: declared
  description: The Execution API from Asteroid, for execution.
  name: Asteroid Execution API
  slug: asteroid-execution-api
- baseURL: https://odyssey.asteroid.ai
  baseurl_source: declared
  description: The Files API from Asteroid, for files.
  name: Asteroid Files API
  slug: asteroid-files-api
- baseURL: https://odyssey.asteroid.ai
  baseurl_source: declared
  description: The Profile Groups API from Asteroid, for profile groups.
  name: Asteroid Profile Groups API
  slug: asteroid-profile-groups-api
- baseURL: https://odyssey.asteroid.ai
  baseurl_source: declared
  description: The Profiles API from Asteroid, for profiles.
  name: Asteroid Profiles API
  slug: asteroid-profiles-api
- baseURL: https://odyssey.asteroid.ai
  baseurl_source: declared
  description: The Schema API from Asteroid, for schema.
  name: Asteroid Schema API
  slug: asteroid-schema-api
- baseURL: https://odyssey.asteroid.ai
  baseurl_source: declared
  description: The Secrets API from Asteroid, for secrets.
  name: Asteroid Secrets API
  slug: asteroid-secrets-api
- baseURL: https://odyssey.asteroid.ai
  baseurl_source: declared
  description: The Vault API from Asteroid, for vault.
  name: Asteroid Vault API
  slug: asteroid-vault-api
- baseURL: https://odyssey.asteroid.ai/agents/v2
  baseurl_source: declared
  description: The Webhooks API from Asteroid, for webhooks.
  name: Asteroid Webhooks API
  slug: asteroid-webhooks-api
- baseURL: https://odyssey.asteroid.ai
  baseurl_source: declared
  description: The Workflow Versions API from Asteroid, for workflow versions.
  name: Asteroid Workflow Versions API
  slug: asteroid-workflow-versions-api
- baseURL: https://odyssey.asteroid.ai
  baseurl_source: declared
  description: The Workflows API from Asteroid, for workflows.
  name: Asteroid Workflows API
  slug: asteroid-workflows-api
artifact_total: 39
asyncapis:
- description: ''
  name: Asteroid Webhooks
  slug: asteroid-webhooks
common:
- group: other
  href: https://artifacts.apis.io/asteroid/capabilities/asteroid-capability-edges.yml
  title: Asteroid Business Capability Map
  type: CapabilityMap
  url: capabilities/asteroid-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/asteroid/agentic-access/asteroid-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/asteroid-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/asteroid/rate-limits/asteroid-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/asteroid-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/asteroid/plans/asteroid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/asteroid-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/asteroid/rules/asteroid-rules.yml
  title: ''
  type: Spectral
  url: rules/asteroid-rules.yml
- group: design
  href: https://artifacts.apis.io/asteroid/json-ld/asteroid-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/asteroid-context.jsonld
- group: design
  href: https://artifacts.apis.io/asteroid/vocabulary/asteroid-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/asteroid-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/asteroid/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/asteroid/asyncapi/asteroid-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/asteroid-webhooks.yml
- group: design
  href: https://artifacts.apis.io/asteroid/data-model/asteroid-data-model.yml
  title: ''
  type: DataModel
  url: data-model/asteroid-data-model.yml
- group: build
  href: https://artifacts.apis.io/asteroid/cli/asteroid-cli.yml
  title: ''
  type: CLI
  url: cli/asteroid-cli.yml
- group: operate
  href: https://artifacts.apis.io/asteroid/changelog/asteroid-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/asteroid-changelog.yml
- group: design
  href: https://artifacts.apis.io/asteroid/conventions/asteroid-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/asteroid-conventions.yml
- group: design
  href: https://artifacts.apis.io/asteroid/conventions/asteroid-conventions.yml
  title: ''
  type: Conventions
  url: conventions/asteroid-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://asteroid.ai/security/
- group: auth
  href: https://artifacts.apis.io/asteroid/scopes/asteroid-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/asteroid-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.asteroid.ai/whats-new/changelog
- group: design
  href: https://artifacts.apis.io/asteroid/lifecycle/asteroid-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/asteroid-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/asteroid/errors/asteroid-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/asteroid-problem-types.yml
- group: design
  href: https://artifacts.apis.io/asteroid/conformance/asteroid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/asteroid-conformance.yml
- group: other
  href: https://artifacts.apis.io/asteroid/overlays/asteroid-agents-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/asteroid-agents-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/asteroid/llms/asteroid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/asteroid-llms.txt
- group: other
  href: https://artifacts.apis.io/asteroid/a2a/asteroid-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/asteroid-a2a.yml
- group: build
  href: https://artifacts.apis.io/asteroid/mcp/asteroid-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/asteroid-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/asteroid/mcp/asteroid-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/asteroid-mcp.yml
- group: agent
  href: https://artifacts.apis.io/asteroid/well-known/asteroid-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/asteroid-well-known.yml
- group: other
  href: https://artifacts.apis.io/asteroid/hosts/asteroid-hosts.yml
  title: ''
  type: Hosts
  url: hosts/asteroid-hosts.yml
- group: build
  href: https://artifacts.apis.io/asteroid/integrations/asteroid-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/asteroid-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/asteroid/vendors/asteroid-vendors.yml
  title: ''
  type: Vendors
  url: vendors/asteroid-vendors.yml
- group: build
  href: https://artifacts.apis.io/asteroid/packages/asteroid-packages.yml
  title: ''
  type: SDKs
  url: packages/asteroid-packages.yml
- group: build
  href: https://artifacts.apis.io/asteroid/packages/asteroid-packages.yml
  title: ''
  type: Packages
  url: packages/asteroid-packages.yml
- group: auth
  href: https://artifacts.apis.io/asteroid/authentication/asteroid-authentication.yml
  title: ''
  type: Authentication
  url: authentication/asteroid-authentication.yml
- group: auth
  href: https://artifacts.apis.io/asteroid/security/asteroid-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/asteroid-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/asteroid/security/asteroid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asteroid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://asteroid.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://asteroid.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.asteroid.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.asteroid.ai/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.asteroid.ai/start/first-workflow
- group: operate
  title: ''
  type: Support
  url: https://docs.asteroid.ai/support-security/support
- group: company
  title: ''
  type: Blog
  url: https://asteroid.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.asteroid.ai/whats-new/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/asteroidai
- group: commercial
  title: ''
  type: Pricing
  url: https://asteroid.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://platform.asteroid.ai/?intent=signup
- group: start
  title: ''
  type: Login
  url: https://platform.asteroid.ai/?intent=signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://asteroid.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://asteroid.ai/privacy/
- group: auth
  title: ''
  type: Security
  url: https://asteroid.ai/security
created: '2026-12-09'
description: 'Asteroid (Y Combinator-backed) is a browser and computer-use agent platform for healthcare operations: it automates work inside EHRs, payer portals, registries and desktop apps that never provided a usable API, such as prior authorization, eligibility and benefits checks, claims and denials, referral intake, credentialing and provider enrollment. Developers build workflows in the platform or from a coding agent and call them through a REST API (odyssey.asteroid.ai/agents/v2) with TypeScript and Python SDKs, a CLI, a hosted OAuth-protected MCP server, and webhook notifications for execution status. The platform is HIPAA compliant and SOC 2 Type II.'
image: https://asteroid.ai/og-image.png
json_schemas:
- name: Agents.Agent.ExecuteAgentRequest
  property_count: 13
  slug: asteroid-agents-agent-execute-agent-request
- name: Agents.Agent.ExecuteAgentSyncRequest
  property_count: 14
  slug: asteroid-agents-agent-execute-agent-sync-request
- name: Agents.Execution.ListItem
  property_count: 35
  slug: asteroid-agents-execution-list-item
- name: Agents.Profile.UpdateAgentProfileRequest
  property_count: 17
  slug: asteroid-agents-profile-update-agent-profile-request
- name: Notifications.V2.ExecutionBatchNotificationV2
  property_count: 5
  slug: asteroid-notifications-v2-execution-batch-notification-v2
- name: Notifications.V2.NotificationV2
  property_count: 5
  slug: asteroid-notifications-v2-notification-v2
- name: Workflows.Workflow.ExecuteRequest
  property_count: 13
  slug: asteroid-workflows-workflow-execute-request
- name: Workflows.Workflow.ExecuteSyncRequest
  property_count: 14
  slug: asteroid-workflows-workflow-execute-sync-request
jsonld:
- class_count: 120
  name: Asteroid Context
  property_count: 209
  slug: asteroid-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.asteroid.ai requiring OAuth; 120 tools listed.
  name: Asteroid MCP Server
  slug: asteroid-mcp-server
modified: '2026-12-09'
name: Asteroid
nav: Providers
network: true
overview: 'Asteroid publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Agent Profile Pools API, Agent Profiles API, Agents API, and 13 more. Tagged areas include Company, Browser Automation, Computer Use, AI Agents, and Healthcare.


  The Asteroid catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Asteroid''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, support, and 42 more developer resources.'
plans:
- name: Asteroid Plans Pricing
  plan_count: 4
  slug: asteroid-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 3
  name: Asteroid Rate Limits
  slug: asteroid-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Asteroid API Rules
  rule_count: 51
  severity_counts:
    error: 31
    hint: 0
    info: 5
    warn: 15
  slug: asteroid-rules
scopes:
- name: Asteroid Scopes
  scope_count: 4
  slug: asteroid-scopes
  summary_line: 4 scopes
score:
  band: exemplar
  composite: 74.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.06
      facet: regulatory
      mean: 12.1
      score: 32.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 72.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.47
  coverage:
    artifact_dirs: 34
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 85.6
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 71.4
  previous_composite: 74.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 32.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Asteroid Authentication
  slug: asteroid-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Asteroid Domain Security
  slug: asteroid-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Asteroid Trust Center
  slug: asteroid-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 4
skills:
- name: asteroid-answer-an-execution-question
  slug: asteroid-answer-an-execution-question
  url: https://artifacts.apis.io/asteroid/skills/asteroid-answer-an-execution-question.md
- name: asteroid-collect-customer-credentials
  slug: asteroid-collect-customer-credentials
  url: https://artifacts.apis.io/asteroid/skills/asteroid-collect-customer-credentials.md
- name: asteroid-publish-a-workflow-version
  slug: asteroid-publish-a-workflow-version
  url: https://artifacts.apis.io/asteroid/skills/asteroid-publish-a-workflow-version.md
- name: asteroid-run-a-workflow
  slug: asteroid-run-a-workflow
  url: https://artifacts.apis.io/asteroid/skills/asteroid-run-a-workflow.md
slug: asteroid
tags:
- Company
- Browser Automation
- Computer Use
- AI Agents
- Healthcare
- Workflow Automation
- Prior Authorization
- MCP
website: https://asteroid.ai
---
