---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 50.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: CORE Agentic Access
  operation_count: 35
  slug: getcore-me-agentic-access
  summary_line: 35 operations · 17 acting
api_count: 1
apis:
- baseURL: https://app.getcore.me
  baseurl_source: declared
  description: The Activity API from CORE, for activity.
  name: CORE Activity API
  slug: getcore-me-activity-api
- baseURL: https://app.getcore.me
  baseurl_source: declared
  description: The Add API from CORE, for add.
  name: CORE Add API
  slug: getcore-me-add-api
- baseURL: https://app.getcore.me
  baseurl_source: declared
  description: The Conversations API from CORE, for conversations.
  name: CORE Conversations API
  slug: getcore-me-conversations-api
- baseURL: https://app.getcore.me
  baseurl_source: declared
  description: The Episodes API from CORE, for episodes.
  name: CORE Episodes API
  slug: getcore-me-episodes-api
- baseURL: https://app.getcore.me
  baseurl_source: declared
  description: The Ingestion Queue API from CORE, for ingestion queue.
  name: CORE Ingestion Queue API
  slug: getcore-me-ingestion-queue-api
- baseURL: https://app.getcore.me
  baseurl_source: declared
  description: The Ingestion Rules API from CORE, for ingestion rules.
  name: CORE Ingestion Rules API
  slug: getcore-me-ingestion-rules-api
- baseURL: https://app.getcore.me
  baseurl_source: declared
  description: The Integration Account API from CORE, for integration account.
  name: CORE Integration Account API
  slug: getcore-me-integration-account-api
- baseURL: https://app.getcore.me
  baseurl_source: declared
  description: The Integrations API from CORE, for integrations.
  name: CORE Integrations API
  slug: getcore-me-integrations-api
- baseURL: https://app.getcore.me
  baseurl_source: declared
  description: The Labels API from CORE, for labels.
  name: CORE Labels API
  slug: getcore-me-labels-api
- baseURL: https://app.getcore.me
  baseurl_source: declared
  description: The Logs API from CORE, for logs.
  name: CORE Logs API
  slug: getcore-me-logs-api
- baseURL: https://app.getcore.me
  baseurl_source: declared
  description: The Oauth API from CORE, for oauth.
  name: CORE OAuth API
  slug: getcore-me-oauth-api
- baseURL: https://app.getcore.me
  baseurl_source: declared
  description: The Profile API from CORE, for profile.
  name: CORE Profile API
  slug: getcore-me-profile-api
- baseURL: https://app.getcore.me
  baseurl_source: declared
  description: The Search API from CORE, for search.
  name: CORE Search API
  slug: getcore-me-search-api
- baseURL: https://app.getcore.me
  baseurl_source: declared
  description: The Webhooks API from CORE, for webhooks.
  name: CORE Webhooks API
  slug: getcore-me-webhooks-api
artifact_total: 32
common:
- group: agent
  title: ''
  type: MCPServer
  url: https://app.getcore.me/api/v1/mcp
- group: agent
  href: https://artifacts.apis.io/getcore-me/agentic-access/getcore-me-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getcore-me-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/getcore-me/rules/getcore-me-rules.yml
  title: ''
  type: Spectral
  url: rules/getcore-me-rules.yml
- group: design
  href: https://artifacts.apis.io/getcore-me/json-ld/getcore-me-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getcore-me-context.jsonld
- group: design
  href: https://artifacts.apis.io/getcore-me/vocabulary/getcore-me-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getcore-me-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/getcore-me/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getcore-me/data-model/getcore-me-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getcore-me-data-model.yml
- group: build
  href: https://artifacts.apis.io/getcore-me/cli/getcore-me-cli.yml
  title: ''
  type: CLI
  url: cli/getcore-me-cli.yml
- group: operate
  href: https://artifacts.apis.io/getcore-me/changelog/getcore-me-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getcore-me-changelog.yml
- group: design
  href: https://artifacts.apis.io/getcore-me/conventions/getcore-me-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getcore-me-conventions.yml
- group: design
  href: https://artifacts.apis.io/getcore-me/lifecycle/getcore-me-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/getcore-me-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/getcore-me/errors/getcore-me-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getcore-me-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getcore-me/conformance/getcore-me-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getcore-me-conformance.yml
- group: other
  href: https://artifacts.apis.io/getcore-me/overlays/getcore-me-core-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getcore-me-core-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/getcore-me/llms/getcore-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getcore-me-llms.txt
- group: other
  href: https://artifacts.apis.io/getcore-me/a2a/getcore-me-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/getcore-me-a2a.yml
- group: build
  href: https://artifacts.apis.io/getcore-me/mcp/getcore-me-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/getcore-me-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/getcore-me/well-known/getcore-me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getcore-me-well-known.yml
- group: other
  href: https://artifacts.apis.io/getcore-me/hosts/getcore-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getcore-me-hosts.yml
- group: build
  href: https://artifacts.apis.io/getcore-me/integrations/getcore-me-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/getcore-me-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/getcore-me/vendors/getcore-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getcore-me-vendors.yml
- group: auth
  href: https://artifacts.apis.io/getcore-me/scopes/getcore-me-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/getcore-me-scopes.yml
- group: auth
  href: https://artifacts.apis.io/getcore-me/authentication/getcore-me-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getcore-me-authentication.yml
- group: auth
  href: https://artifacts.apis.io/getcore-me/security/getcore-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getcore-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getcore.me/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getcore.me/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getcore.me/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.getcore.me/api-reference/get-user-profile
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.getcore.me/opensource/changelog
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.getcore.me/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RedPlanetHQ
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/RedPlanetHQ/core
- group: start
  title: ''
  type: Login
  url: https://app.getcore.me/
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/dVTC3BmgEq
- group: other
  title: ''
  type: X
  url: https://x.com/getcorememory
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getcore-memory
created: '2026-12-16'
description: 'CORE (getcore.me) is a personal AI operating system built by RedPlanetHQ: an open-source, self-hostable AI that stays always on, watching activity across connected apps (email, GitHub, Sentry, meetings) and AI coding sessions in Claude Code, Codex and Cursor, keeping a temporal knowledge-graph memory of what was decided and why, and either handling events through user-defined skills or surfacing them for judgment. It offers a hosted app, a Docker-based self-hosted deployment, a toolkit of app integrations, and a documented REST API with OAuth2 and knowledge-graph search. Backed by Y Combinator.'
image: https://mintcdn.com/tegon/r1JRIfxqDlykNlDa/logo/logo.png
json_schemas:
- name: ActivityRequest
  property_count: 5
  slug: getcore-me-activity-request
- name: IngestRequest
  property_count: 6
  slug: getcore-me-ingest-request
- name: Label
  property_count: 7
  slug: getcore-me-label
- name: Log
  property_count: 11
  slug: getcore-me-log
- name: OAuth2TokenResponse
  property_count: 5
  slug: getcore-me-oauth2-token-response
- name: SearchRequest
  property_count: 10
  slug: getcore-me-search-request
jsonld:
- class_count: 19
  name: Getcore Me Context
  property_count: 60
  slug: getcore-me-context
layout: provider
mcp_servers:
- description: ''
  name: CORE MCP Server
  slug: mcp
modified: '2026-12-16'
name: CORE
nav: Providers
network: true
overview: 'CORE publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Activity API, Add API, Conversations API, and 11 more. Tagged areas include Company, Artificial Intelligence, AI Agents, Memory, and Knowledge Graph.


  The CORE catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CORE''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, API reference, and 30 more developer resources.'
plans:
- name: CORE Plans Pricing
  plan_count: 0
  slug: getcore-me-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: CORE Rate Limits
  slug: getcore-me-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: CORE API Rules
  rule_count: 52
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 6
  slug: getcore-me-rules
scopes:
- name: CORE Scopes
  scope_count: 5
  slug: getcore-me-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: developing
  composite: 45.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.64
      facet: regulatory
      mean: 15.1
      score: 19.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.72
  coverage:
    artifact_dirs: 31
    catalog_earned: 59.2
    catalog_earned_first_party: 0.0
    catalog_gap: 55.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.8
  facets:
    access_clarity: 10.6
    contract_governance: 35.6
    contract_quality: 73.5
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CORE Authentication
  slug: getcore-me-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: CORE Domain Security
  slug: getcore-me-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: ingest-memory
  slug: getcore-me-ingest-memory
  url: https://artifacts.apis.io/getcore-me/skills/getcore-me-ingest-memory.md
- name: manage-webhooks
  slug: getcore-me-manage-webhooks
  url: https://artifacts.apis.io/getcore-me/skills/getcore-me-manage-webhooks.md
- name: search-memory
  slug: getcore-me-search-memory
  url: https://artifacts.apis.io/getcore-me/skills/getcore-me-search-memory.md
slug: getcore-me
tags:
- Company
- Artificial Intelligence
- AI Agents
- Memory
- Knowledge Graph
- Open Source
- Self-Hosted
- Personal Productivity
website: https://www.getcore.me/
---
