---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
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
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 76
  human_in_the_loop: 3
  name: Executor Agentic Access
  operation_count: 154
  slug: executor-agentic-access
  summary_line: 154 operations · 76 acting · 3 human-in-the-loop
api_count: 2
apis:
- description: Single remote MCP endpoint through which an agent uses authorized app tools (search, describe, execute in code mode). Cloud endpoint https://mcp.executor.sh/mcp, authenticated by browser OAuth or pers
  name: Executor MCP Server
  slug: executor-mcp-server
- baseURL: https://api.executor.sh
  baseurl_source: declared
  description: The accounts API from Executor, for accounts.
  name: Executor Accounts API
  slug: executor-accounts-api
- baseURL: https://api.executor.sh
  baseurl_source: declared
  description: The appAccounts API from Executor, for appaccounts.
  name: Executor App Accounts API
  slug: executor-appaccounts-api
- baseURL: https://api.executor.sh
  baseurl_source: declared
  description: The appData API from Executor, for appdata.
  name: Executor App Data API
  slug: executor-appdata-api
- baseURL: https://api.executor.sh
  baseurl_source: declared
  description: The appRecords API from Executor, for apprecords.
  name: Executor App Records API
  slug: executor-apprecords-api
- baseURL: https://api.executor.sh
  baseurl_source: declared
  description: The appRuns API from Executor, for appruns.
  name: Executor App Runs API
  slug: executor-appruns-api
- baseURL: https://api.executor.sh
  baseurl_source: declared
  description: The apps API from Executor, for apps.
  name: Executor Apps API
  slug: executor-apps-api
- baseURL: https://api.executor.sh
  baseurl_source: declared
  description: The appUi API from Executor, for appui.
  name: Executor App UI API
  slug: executor-appui-api
- baseURL: https://api.executor.sh
  baseurl_source: declared
  description: The billing API from Executor, for billing.
  name: Executor Billing API
  slug: executor-billing-api
- baseURL: https://api.executor.sh
  baseurl_source: declared
  description: The catalog API from Executor, for catalog.
  name: Executor Catalog API
  slug: executor-catalog-api
- baseURL: https://api.executor.sh
  baseurl_source: declared
  description: The context API from Executor, for context.
  name: Executor Context API
  slug: executor-context-api
- baseURL: https://api.executor.sh
  baseurl_source: declared
  description: The feedback API from Executor, for feedback.
  name: Executor Feedback API
  slug: executor-feedback-api
- baseURL: https://api.executor.sh
  baseurl_source: declared
  description: The framework API from Executor, for framework.
  name: Executor Framework API
  slug: executor-framework-api
- baseURL: https://api.executor.sh
  baseurl_source: declared
  description: The groups API from Executor, for groups.
  name: Executor Groups API
  slug: executor-groups-api
- baseURL: https://api.executor.sh
  baseurl_source: declared
  description: The health API from Executor, for health.
  name: Executor Health API
  slug: executor-health-api
- baseURL: https://api.executor.sh
  baseurl_source: declared
  description: The mcpConnections API from Executor, for mcpconnections.
  name: Executor MCP Connections API
  slug: executor-mcpconnections-api
- baseURL: https://api.executor.sh
  baseurl_source: declared
  description: The oauthCallback API from Executor, for oauthcallback.
  name: Executor OAUTH Callback API
  slug: executor-oauthcallback-api
- baseURL: https://api.executor.sh
  baseurl_source: declared
  description: The oauthClients API from Executor, for oauthclients.
  name: Executor OAUTH Clients API
  slug: executor-oauthclients-api
- baseURL: https://api.executor.sh
  baseurl_source: declared
  description: The onboarding API from Executor, for onboarding.
  name: Executor Onboarding API
  slug: executor-onboarding-api
- baseURL: https://api.executor.sh
  baseurl_source: declared
  description: The organization API from Executor, for organization.
  name: Executor Organization API
  slug: executor-organization-api
- baseURL: https://api.executor.sh
  baseurl_source: declared
  description: The organizationRemoval API from Executor, for organizationremoval.
  name: Executor Organization Removal API
  slug: executor-organizationremoval-api
- baseURL: https://api.executor.sh
  baseurl_source: declared
  description: The resourceAccess API from Executor, for resourceaccess.
  name: Executor Resource Access API
  slug: executor-resourceaccess-api
- baseURL: https://api.executor.sh
  baseurl_source: declared
  description: The schedules API from Executor, for schedules.
  name: Executor Schedules API
  slug: executor-schedules-api
- baseURL: https://api.executor.sh
  baseurl_source: declared
  description: The skills API from Executor, for skills.
  name: Executor Skills API
  slug: executor-skills-api
- baseURL: https://api.executor.sh
  baseurl_source: declared
  description: The toolCalls API from Executor, for toolcalls.
  name: Executor Tool Calls API
  slug: executor-toolcalls-api
- baseURL: https://api.executor.sh
  baseurl_source: declared
  description: The tools API from Executor, for tools.
  name: Executor Tools API
  slug: executor-tools-api
- baseURL: https://api.executor.sh
  baseurl_source: declared
  description: The userRemoval API from Executor, for userremoval.
  name: Executor User Removal API
  slug: executor-userremoval-api
- baseURL: https://api.executor.sh
  baseurl_source: declared
  description: The viewer API from Executor, for viewer.
  name: Executor Viewer API
  slug: executor-viewer-api
- baseURL: https://api.executor.sh
  baseurl_source: declared
  description: The webhooks API from Executor, for webhooks.
  name: Executor Webhooks API
  slug: executor-webhooks-api
- baseURL: https://api.executor.sh
  baseurl_source: declared
  description: The webhookSetup API from Executor, for webhooksetup.
  name: Executor Webhook Setup API
  slug: executor-webhooksetup-api
- baseURL: https://api.executor.sh
  baseurl_source: declared
  description: The workflows API from Executor, for workflows.
  name: Executor Workflows API
  slug: executor-workflows-api
- baseURL: https://api.executor.sh
  baseurl_source: declared
  description: The App Management API from Executor, for app management.
  name: Executor App Management API
  slug: executor-app-management-api
artifact_total: 52
common:
- group: agent
  href: https://artifacts.apis.io/executor/agentic-access/executor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/executor-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/executor/rate-limits/executor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/executor-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/executor/plans/executor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/executor-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/executor/rules/executor-rules.yml
  title: ''
  type: Spectral
  url: rules/executor-rules.yml
- group: design
  href: https://artifacts.apis.io/executor/json-ld/executor-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/executor-context.jsonld
- group: design
  href: https://artifacts.apis.io/executor/vocabulary/executor-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/executor-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/executor/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/executor/data-model/executor-data-model.yml
  title: ''
  type: DataModel
  url: data-model/executor-data-model.yml
- group: build
  href: https://artifacts.apis.io/executor/cli/executor-cli.yml
  title: ''
  type: CLI
  url: cli/executor-cli.yml
- group: operate
  href: https://artifacts.apis.io/executor/changelog/executor-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/executor-changelog.yml
- group: design
  href: https://artifacts.apis.io/executor/conventions/executor-conventions.yml
  title: ''
  type: Conventions
  url: conventions/executor-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/UsefulSoftwareCo/executor/blob/v2/SECURITY.md
- group: operate
  href: https://artifacts.apis.io/executor/lifecycle/executor-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/executor-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/executor/lifecycle/executor-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/executor-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/executor/errors/executor-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/executor-problem-types.yml
- group: design
  href: https://artifacts.apis.io/executor/conformance/executor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/executor-conformance.yml
- group: other
  href: https://artifacts.apis.io/executor/overlays/executor-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/executor-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/executor/llms/executor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/executor-llms.txt
- group: build
  href: https://artifacts.apis.io/executor/mcp/executor-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/executor-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/executor/mcp/executor-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/executor-mcp.yml
- group: auth
  href: https://artifacts.apis.io/executor/well-known/executor-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/executor-security.txt
- group: auth
  href: https://artifacts.apis.io/executor/well-known/executor-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/executor-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/executor/well-known/executor-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/executor-app-security.txt
- group: agent
  href: https://artifacts.apis.io/executor/well-known/executor-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/executor-well-known.yml
- group: other
  href: https://artifacts.apis.io/executor/hosts/executor-hosts.yml
  title: ''
  type: Hosts
  url: hosts/executor-hosts.yml
- group: build
  href: https://artifacts.apis.io/executor/integrations/executor-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/executor-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/executor/vendors/executor-vendors.yml
  title: ''
  type: Vendors
  url: vendors/executor-vendors.yml
- group: build
  href: https://artifacts.apis.io/executor/packages/executor-packages.yml
  title: ''
  type: SDKs
  url: packages/executor-packages.yml
- group: build
  href: https://artifacts.apis.io/executor/packages/executor-packages.yml
  title: ''
  type: Packages
  url: packages/executor-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.executor.sh</code
- group: auth
  href: https://artifacts.apis.io/executor/scopes/executor-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/executor-scopes.yml
- group: auth
  href: https://artifacts.apis.io/executor/authentication/executor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/executor-authentication.yml
- group: auth
  href: https://artifacts.apis.io/executor/security/executor-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/executor-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/executor/security/executor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/executor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://executor.sh
- group: docs
  title: ''
  type: Documentation
  url: https://executor.sh/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://executor.sh/docs/quickstart
- group: docs
  title: ''
  type: CLIReference
  url: https://executor.sh/docs/reference/cli
- group: operate
  title: ''
  type: ChangeLog
  url: https://executor.sh/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://executor.sh/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://executor.sh/pricing
- group: start
  title: ''
  type: Login
  url: https://app.executor.sh/login
- group: start
  title: ''
  type: SignUp
  url: https://app.executor.sh/login?mode=signup&redirect=%2F
- group: commercial
  title: ''
  type: TermsOfService
  url: https://executor.sh/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://executor.sh/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/UsefulSoftwareCo
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/UsefulSoftwareCo/executor
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/eF29HBHwM6
- group: company
  title: ''
  type: Twitter
  url: https://x.com/executorsh
created: '2026-12-16'
description: Executor (executor.sh) is a Y Combinator-backed, open-source platform that connects the tools a person uses to the AI agent they already use through a single MCP server. On top of those connections the agent can build custom tools, automations, storage and interfaces, with Executor acting as the agents' cloud for connectors, skills, automations and personal software. It ships as open-source code on GitHub (UsefulSoftwareCo/executor), a CLI and a hosted app at app.executor.sh.
image: https://executor.sh/og-image.png
json_schemas:
- name: AccountChoiceUnsupportedEncoded
  property_count: 4
  slug: executor-account-choice-unsupported-encoded
- name: DeclaredAccounts_1
  property_count: 2
  slug: executor-declared-accounts-1
- name: DeclaredAccounts
  property_count: 2
  slug: executor-declared-accounts
- name: OAuthReconnectRequiredEncoded
  property_count: 7
  slug: executor-oauth-reconnect-required-encoded
- name: OAuthRenewalFailedEncoded
  property_count: 7
  slug: executor-oauth-renewal-failed-encoded
- name: PublicationIssueEncoded
  property_count: 4
  slug: executor-publication-issue-encoded
jsonld:
- class_count: 120
  name: Executor Context
  property_count: 65
  slug: executor-context
layout: provider
mcp_servers:
- description: Executor exposes one streamable HTTP MCP endpoint at /mcp through which an agent discovers and calls the app tools its connection authorizes. The tools/list surface is fixed regardless of how many app
  name: Executor MCP Server
  slug: executor-mcp-server
modified: '2026-12-16'
name: Executor
nav: Providers
network: true
overview: 'Executor publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Accounts API, App Accounts API, App Data API, and 29 more. Tagged areas include Company, AI Agents, MCP, Integration, and Automation.


  The Executor catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Executor''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, engineering blog, pricing, and 42 more developer resources.'
plans:
- name: Executor Plans Pricing
  plan_count: 3
  slug: executor-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 1
  name: Executor Rate Limits
  slug: executor-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Executor API Rules
  rule_count: 49
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 6
  slug: executor-rules
scopes:
- name: Executor Scopes
  scope_count: 1
  slug: executor-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 67.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.64
      facet: regulatory
      mean: 15.1
      score: 39.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.36
  coverage:
    artifact_dirs: 30
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 11.1
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 75.2
    developer_ergonomics: 66.9
    discoverability: 85.0
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 31
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Executor Authentication
  slug: executor-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Executor Domain Security
  slug: executor-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Executor Vulnerability Disclosure
  slug: executor-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: call-app-tool
  slug: executor-call-app-tool
  url: https://artifacts.apis.io/executor/skills/executor-call-app-tool.md
- name: manage-mcp-connections
  slug: executor-manage-mcp-connections
  url: https://artifacts.apis.io/executor/skills/executor-manage-mcp-connections.md
- name: run-workflow
  slug: executor-run-workflow
  url: https://artifacts.apis.io/executor/skills/executor-run-workflow.md
- name: scheduled-run-approvals
  slug: executor-scheduled-run-approvals
  url: https://artifacts.apis.io/executor/skills/executor-scheduled-run-approvals.md
slug: executor
tags:
- Company
- AI Agents
- MCP
- Integration
- Automation
- Open Source
- Developer Tools
website: https://executor.sh
---
