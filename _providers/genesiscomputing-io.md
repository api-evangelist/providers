---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.8
  scored_at: '2026-12-26'
api_count: 5
apis:
- baseURL: https://{genesis-host}
  baseurl_source: declared
  description: Core Genesis REST endpoints documented in the Getting Started section, served under /api/ on each Genesis deployment (the host is the address the customer opens Genesis at). Contract generated from th
  name: Genesis Core API
  slug: core-api
- baseURL: https://{genesis-host}
  baseurl_source: declared
  description: 'The Genesis REST API for driving data agents: chat threads and messages, tool_call, agents, Missions, Blueprints, connections, datasets and administration, served under /api/ on each Genesis deploymen'
  name: Genesis Platform API
  slug: genesis-api
- baseURL: https://{genesis-host}
  baseurl_source: declared
  description: REST endpoints for Genesis Prover runs, the long-running verification operations whose statuses can be watched. Contract generated from the documentation by API Evangelist (2026-12-25); not the provid
  name: Genesis Prover API
  slug: genesis-prover-api
- baseURL: https://{genesis-host}
  baseurl_source: declared
  description: 'Setup and administration endpoints: users and roles, SCIM 2.0 provisioning and SCIM admin, AI model and provider configuration, and integration automation. Contract generated from the documentation by'
  name: Genesis Setup API
  slug: setup-api
- description: 'The hosted Genesis MCP server (streamable HTTP) for Claude, Codex, Cursor, VS Code and other MCP clients: sign up and start a free cloud Genesis, sign in, search the data-context graph, describe asset'
  name: Genesis MCP Gateway
  slug: mcp
artifact_total: 34
common:
- group: operate
  href: https://artifacts.apis.io/genesiscomputing-io/rate-limits/genesiscomputing-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/genesiscomputing-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/genesiscomputing-io/rules/genesiscomputing-io-rules.yml
  title: ''
  type: Spectral
  url: rules/genesiscomputing-io-rules.yml
- group: design
  href: https://artifacts.apis.io/genesiscomputing-io/json-ld/genesiscomputing-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/genesiscomputing-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/genesiscomputing-io/vocabulary/genesiscomputing-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/genesiscomputing-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/genesiscomputing-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/genesiscomputing-io/data-model/genesiscomputing-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/genesiscomputing-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/genesiscomputing-io/changelog/genesiscomputing-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/genesiscomputing-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/genesiscomputing-io/conventions/genesiscomputing-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/genesiscomputing-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/genesiscomputing-io/conventions/genesiscomputing-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/genesiscomputing-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/genesiscomputing-io/authentication/genesiscomputing-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/genesiscomputing-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/genesiscomputing-io/scopes/genesiscomputing-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/genesiscomputing-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.genesiscomputing.com/docs/Genesis-API/API-Reference.md#newly-deprecated-routes
- group: design
  href: https://artifacts.apis.io/genesiscomputing-io/lifecycle/genesiscomputing-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/genesiscomputing-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/genesiscomputing-io/errors/genesiscomputing-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/genesiscomputing-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/genesiscomputing-io/conformance/genesiscomputing-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/genesiscomputing-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/genesiscomputing-io/llms/genesiscomputing-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/genesiscomputing-io-llms.txt
- group: other
  href: https://artifacts.apis.io/genesiscomputing-io/a2a/genesiscomputing-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/genesiscomputing-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/genesiscomputing-io/mcp/genesiscomputing-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/genesiscomputing-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/genesiscomputing-io/mcp/genesiscomputing-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/genesiscomputing-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/genesiscomputing-io/well-known/genesiscomputing-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/genesiscomputing-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/genesiscomputing-io/hosts/genesiscomputing-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/genesiscomputing-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/genesiscomputing-io/integrations/genesiscomputing-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/genesiscomputing-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/genesiscomputing-io/vendors/genesiscomputing-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/genesiscomputing-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://genesiscomputing.com/security
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.genesiscomputing.com/docs/Genesis-API/API-Reference
- group: auth
  href: https://artifacts.apis.io/genesiscomputing-io/security/genesiscomputing-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genesiscomputing-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://genesiscomputing.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.genesiscomputing.com/docs/home
- group: docs
  title: ''
  type: APIReference
  url: https://docs.genesiscomputing.com/docs/Genesis-API/API-Reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.genesiscomputing.com/docs/Getting-Started/Introduction
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.genesiscomputing.com/docs/Getting-Started/changelog
- group: operate
  title: ''
  type: Support
  url: https://docs.genesiscomputing.com/docs/Setup/Support-And-Enhancements
- group: company
  title: ''
  type: Blog
  url: https://genesiscomputing.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://genesiscomputing.com/media
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/genesis-computing-ai
- group: start
  title: ''
  type: SignUp
  url: https://try.genesiscomputing.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://genesiscomputing.com/termsofuse
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://genesiscomputing.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/genesisbot/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Genesis-Computing
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://genesiscomputing.com/privacy
created: '2026-12-25'
description: 'Genesis Computing (genesiscomputing.com, New York) builds enterprise-ready AI Data Agents that automate data workflows across engineering, operations and analysis on a customer''s existing cloud stack: SQL across Snowflake, Databricks, Postgres and other platforms, data pipelines, lineage, dashboards and apps, legacy platform migrations and scheduled Missions. Genesis runs as a hosted Try Me cloud, Genesis Desktop, a Snowflake Native App, a Databricks App, or on Kubernetes and Docker, and each deployment exposes a REST API under /api/ (bearer personal access tokens, SCIM 2.0 provisioning) plus a hosted MCP gateway at mcp.genesiscomputing.io for coding agents.'
image: https://cdn.prod.website-files.com/67ba1fc336b021e4a72670cd/69e77827ced523ed6cd11d73_Homepage%20Thumbnail.jpg
json_schemas:
- name: GetApiBotsBotidResponse
  property_count: 6
  slug: genesiscomputing-io-get-api-bots-botid-response
- name: GetApiBotsBotidThreadsThreadidGoalResponse
  property_count: 21
  slug: genesiscomputing-io-get-api-bots-botid-threads-threadid-goal-response
- name: GetApiConfigAzureDevopsAutomationResponse
  property_count: 6
  slug: genesiscomputing-io-get-api-config-azure-devops-automation-response
- name: GetApiConfigLinearAutomationResponse
  property_count: 6
  slug: genesiscomputing-io-get-api-config-linear-automation-response
- name: GetApiDesktopShellBackgroundRunidResponse
  property_count: 13
  slug: genesiscomputing-io-get-api-desktop-shell-background-runid-response
- name: GetApiDesktopStatusResponse
  property_count: 15
  slug: genesiscomputing-io-get-api-desktop-status-response
- name: GetApiEstateFindingsResponse
  property_count: 4
  slug: genesiscomputing-io-get-api-estate-findings-response
- name: GetApiEstateRunsRunidResponse
  property_count: 10
  slug: genesiscomputing-io-get-api-estate-runs-runid-response
- name: GetMcpConnectResponse
  property_count: 2
  slug: genesiscomputing-io-get-mcp-connect-response
- name: GetServiceproviderconfigResponse
  property_count: 8
  slug: genesiscomputing-io-get-serviceproviderconfig-response
- name: PostApiConfigCortexTestConnectionRequest
  property_count: 6
  slug: genesiscomputing-io-post-api-config-cortex-test-connection-request
- name: PostApiConfigLlmProvidersRequest
  property_count: 4
  slug: genesiscomputing-io-post-api-config-llm-providers-request
- name: PostApiDesktopShellRunResponse
  property_count: 12
  slug: genesiscomputing-io-post-api-desktop-shell-run-response
- name: PostApiEstateAdjudicationRunsRunidAdjudicateResponse
  property_count: 6
  slug: genesiscomputing-io-post-api-estate-adjudication-runs-runid-adjudicate-response
- name: PostApiSecretsRequest
  property_count: 2
  slug: genesiscomputing-io-post-api-secrets-request
- name: PostApiToolCallRequest
  property_count: 6
  slug: genesiscomputing-io-post-api-tool-call-request
- name: PostScimV2UsersRequest
  property_count: 6
  slug: genesiscomputing-io-post-scim-v2-users-request
- name: PutApiSecretsSecretnameRequest
  property_count: 1
  slug: genesiscomputing-io-put-api-secrets-secretname-request
jsonld:
- class_count: 120
  name: Genesiscomputing Io Context
  property_count: 203
  slug: genesiscomputing-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.genesiscomputing.io requiring OAuth; 20 tools listed.
  name: Genesis MCP gateway
  slug: genesis-mcp-gateway
modified: '2026-12-25'
name: Genesis Computing
nav: Providers
network: true
overview: 'Genesis Computing is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Genesis Core API, Genesis Platform API, Genesis Prover API, and 2 more. Tagged areas include Company, Artificial Intelligence, AI Agents, Data Engineering, and Data Management.


  The Genesis Computing catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Genesis Computing''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 34 more developer resources.'
plans:
- name: Genesis Computing Plans Pricing
  plan_count: 0
  slug: genesiscomputing-io-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 5
  name: Genesis Computing Rate Limits
  slug: genesiscomputing-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Genesis Computing API Rules
  rule_count: 40
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 4
  slug: genesiscomputing-io-rules
scopes:
- name: Genesis Computing Scopes
  scope_count: 4
  slug: genesiscomputing-io-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 47.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    base: 44.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.65
  coverage:
    artifact_dirs: 27
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 26.8
    developer_ergonomics: 57.6
    discoverability: 81.7
    operational_transparency: 64.3
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 5
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Genesis Computing Authentication
  slug: genesiscomputing-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Genesis Computing Domain Security
  slug: genesiscomputing-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: call-a-tool
  slug: genesiscomputing-io-call-a-tool
  url: https://artifacts.apis.io/genesiscomputing-io/skills/genesiscomputing-io-call-a-tool.md
- name: chat-with-agent
  slug: genesiscomputing-io-chat-with-agent
  url: https://artifacts.apis.io/genesiscomputing-io/skills/genesiscomputing-io-chat-with-agent.md
- name: create-personal-access-token
  slug: genesiscomputing-io-create-personal-access-token
  url: https://artifacts.apis.io/genesiscomputing-io/skills/genesiscomputing-io-create-personal-access-token.md
slug: genesiscomputing-io
tags:
- Company
- Artificial Intelligence
- AI Agents
- Data Engineering
- Data Management
- MCP
- Snowflake
- Databricks
- SCIM
website: https://genesiscomputing.io/
---
