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
    idempotency: documented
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Trainy Agentic Access
  operation_count: 30
  slug: trainy-agentic-access
  summary_line: 30 operations · 11 acting
api_count: 3
apis:
- description: Hosted remote Model Context Protocol server that lets AI coding assistants such as Claude Code list projects and runs, query metrics and logs, compare and rank runs, render charts, edit run tags and n
  name: Pluto MCP Server
  slug: pluto-mcp
- baseURL: https://pluto-api.trainy.ai
  baseurl_source: declared
  description: The Auth API from Trainy, for auth.
  name: Trainy Auth API
  slug: trainy-auth-api
- baseURL: https://pluto-api.trainy.ai
  baseurl_source: declared
  description: The Dashboards API from Trainy, for dashboards.
  name: Trainy Dashboards API
  slug: trainy-dashboards-api
- baseURL: https://pluto-api.trainy.ai
  baseurl_source: declared
  description: The Projects API from Trainy, for projects.
  name: Trainy Projects API
  slug: trainy-projects-api
- baseURL: https://pluto-api.trainy.ai
  baseurl_source: declared
  description: The Runs API from Trainy, for runs.
  name: Trainy Runs API
  slug: trainy-runs-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/trainy/agentic-access/trainy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trainy-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/trainy/plans/trainy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trainy-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/trainy/rules/trainy-rules.yml
  title: ''
  type: Spectral
  url: rules/trainy-rules.yml
- group: design
  href: https://artifacts.apis.io/trainy/json-ld/trainy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trainy-context.jsonld
- group: design
  href: https://artifacts.apis.io/trainy/vocabulary/trainy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trainy-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/trainy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trainy/data-model/trainy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trainy-data-model.yml
- group: build
  href: https://artifacts.apis.io/trainy/cli/trainy-cli.yml
  title: ''
  type: CLI
  url: cli/trainy-cli.yml
- group: operate
  href: https://artifacts.apis.io/trainy/changelog/trainy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trainy-changelog.yml
- group: design
  href: https://artifacts.apis.io/trainy/conventions/trainy-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/trainy-conventions.yml
- group: design
  href: https://artifacts.apis.io/trainy/conventions/trainy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trainy-conventions.yml
- group: auth
  href: https://artifacts.apis.io/trainy/scopes/trainy-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/trainy-scopes.yml
- group: design
  href: https://artifacts.apis.io/trainy/lifecycle/trainy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trainy-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/trainy/errors/trainy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trainy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trainy/conformance/trainy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trainy-conformance.yml
- group: other
  href: https://artifacts.apis.io/trainy/overlays/trainy-pluto-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/trainy-pluto-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/trainy/llms/trainy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trainy-llms.txt
- group: other
  href: https://artifacts.apis.io/trainy/a2a/trainy-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/trainy-a2a.yml
- group: build
  href: https://artifacts.apis.io/trainy/mcp/trainy-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/trainy-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/trainy/mcp/trainy-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trainy-mcp.yml
- group: agent
  href: https://artifacts.apis.io/trainy/well-known/trainy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trainy-well-known.yml
- group: other
  href: https://artifacts.apis.io/trainy/hosts/trainy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trainy-hosts.yml
- group: build
  href: https://artifacts.apis.io/trainy/integrations/trainy-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/trainy-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/trainy/vendors/trainy-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trainy-vendors.yml
- group: build
  href: https://artifacts.apis.io/trainy/packages/trainy-packages.yml
  title: ''
  type: SDKs
  url: packages/trainy-packages.yml
- group: build
  href: https://artifacts.apis.io/trainy/packages/trainy-packages.yml
  title: ''
  type: Packages
  url: packages/trainy-packages.yml
- group: auth
  href: https://artifacts.apis.io/trainy/authentication/trainy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trainy-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.trainy.ai/
- group: auth
  href: https://artifacts.apis.io/trainy/security/trainy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trainy-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trainy.ai/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.trainy.ai/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.trainy.ai/pluto/api-reference/introduction
- group: company
  title: ''
  type: Blog
  url: https://www.trainy.ai/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.trainy.ai/feed.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Trainy-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://www.trainy.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://pluto.trainy.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.iubenda.com/terms-and-conditions/67976400
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iubenda.com/privacy-policy/67976400
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/HQUBJSVgAP
- group: operate
  title: ''
  type: StatusPage
  url: https://status.trainy.ai/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/TrainyAI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trainy-ai/about/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.iubenda.com/privacy-policy/67976400/legal
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.iubenda.com/privacy-policy/67976400/legal
created: '2026-12-24'
description: Trainy is a Y Combinator-backed ML infrastructure company that builds Konduktor, a GPU cluster scheduling and management platform for high-performance batch training and inference jobs on Kubernetes (deployed into the customer's own cloud), and Pluto, an open-source experiment tracking platform compatible with Weights & Biases and Neptune. Pluto exposes a REST API for creating runs, logging and querying metrics, logs, files and dashboards, plus a hosted remote MCP server so AI coding assistants can query experiment data.
image: https://www.trainy.ai/icon.svg
json_schemas:
- name: CreateModelGraphRequest
  property_count: 2
  slug: trainy-create-model-graph-request
- name: CreateRunRequest
  property_count: 13
  slug: trainy-create-run-request
- name: CreateRunResponse
  property_count: 9
  slug: trainy-create-run-response
- name: LeaderboardResponse
  property_count: 6
  slug: trainy-leaderboard-response
- name: RunDetailsByDisplayIdResponse
  property_count: 17
  slug: trainy-run-details-by-display-id-response
- name: RunDetailsResponse
  property_count: 19
  slug: trainy-run-details-response
jsonld:
- class_count: 41
  name: Trainy Context
  property_count: 77
  slug: trainy-context
layout: provider
mcp_servers:
- description: Trainy's hosted Pluto MCP server lets AI coding assistants query and edit ML experiment data (projects, runs, metrics, logs, files, dashboards). Documented as "New & Experimental".
  name: Pluto MCP Server
  slug: pluto-mcp-server
modified: '2026-12-24'
name: Trainy
nav: Providers
network: true
overview: 'Trainy publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Auth API, Dashboards API, Projects API, and 2 more. Tagged areas include Company, Machine Learning, MLOps, Experiment Tracking, and GPU.


  The Trainy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Trainy''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, API reference, engineering blog, and 38 more developer resources.'
plans:
- name: Trainy Plans Pricing
  plan_count: 4
  slug: trainy-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Trainy Rate Limits
  slug: trainy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Trainy API Rules
  rule_count: 56
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 12
  slug: trainy-rules
scopes:
- name: Trainy Scopes
  scope_count: 1
  slug: trainy-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 62.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.14
      facet: regulatory
      mean: 15.1
      score: 36.0
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 56.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.13
  coverage:
    artifact_dirs: 30
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 62.6
    developer_ergonomics: 69.8
    discoverability: 80.0
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 27.8
security:
- kind: authentication
  name: Trainy Authentication
  slug: trainy-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Trainy Domain Security
  slug: trainy-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 4
skills:
- name: trainy-analyze-training-runs
  slug: trainy-analyze-training-runs
  url: https://artifacts.apis.io/trainy/skills/trainy-analyze-training-runs.md
- name: trainy-log-a-run
  slug: trainy-log-a-run
  url: https://artifacts.apis.io/trainy/skills/trainy-log-a-run.md
- name: trainy-manage-dashboards
  slug: trainy-manage-dashboards
  url: https://artifacts.apis.io/trainy/skills/trainy-manage-dashboards.md
- name: trainy-rank-and-compare-runs
  slug: trainy-rank-and-compare-runs
  url: https://artifacts.apis.io/trainy/skills/trainy-rank-and-compare-runs.md
slug: trainy
tags:
- Company
- Machine Learning
- MLOps
- Experiment Tracking
- GPU
- Kubernetes
- AI Infrastructure
- MCP
website: https://www.trainy.ai/
---
