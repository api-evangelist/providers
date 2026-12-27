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
  - rate-limits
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
    idempotency: false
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
    pagination_ratio: partial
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
  score: 51.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Probe Agentic Access
  operation_count: 261
  slug: probe-agentic-access
  summary_line: 261 operations · 8 acting
api_count: 2
apis:
- description: Hosted, read-only Model Context Protocol server that lets Claude Code, Codex, Cursor and other MCP clients browse, search and read a team's projects, experiments, runs, metrics, rollouts, samples, pap
  name: Probe MCP Server
  slug: probe-mcp-server
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The agents API from Probe, for agents.
  name: Probe Agents API
  slug: probe-agents-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The artifact-versions API from Probe, for artifact-versions.
  name: Probe Artifact Versions API
  slug: probe-artifact-versions-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The artifacts API from Probe, for artifacts.
  name: Probe Artifacts API
  slug: probe-artifacts-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The branches API from Probe, for branches.
  name: Probe Branches API
  slug: probe-branches-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The browse API from Probe, for browse.
  name: Probe Browse API
  slug: probe-browse-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The catalog API from Probe, for catalog.
  name: Probe Catalog API
  slug: probe-catalog-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The code-sources API from Probe, for code-sources.
  name: Probe Code Sources API
  slug: probe-code-sources-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The commands API from Probe, for commands.
  name: Probe Commands API
  slug: probe-commands-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The decisions API from Probe, for decisions.
  name: Probe Decisions API
  slug: probe-decisions-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The directions API from Probe, for directions.
  name: Probe Directions API
  slug: probe-directions-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The events API from Probe, for events.
  name: Probe Events API
  slug: probe-events-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The execution-records API from Probe, for execution-records.
  name: Probe Execution Records API
  slug: probe-execution-records-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The experiment-versions API from Probe, for experiment-versions.
  name: Probe Experiment Versions API
  slug: probe-experiment-versions-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The experiments API from Probe, for experiments.
  name: Probe Experiments API
  slug: probe-experiments-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The groups API from Probe, for groups.
  name: Probe Groups API
  slug: probe-groups-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The integrations API from Probe, for integrations.
  name: Probe Integrations API
  slug: probe-integrations-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The lineage API from Probe, for lineage.
  name: Probe Lineage API
  slug: probe-lineage-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The live API from Probe, for live.
  name: Probe Live API
  slug: probe-live-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The metric-views API from Probe, for metric-views.
  name: Probe Metric Views API
  slug: probe-metric-views-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The metrics API from Probe, for metrics.
  name: Probe Metrics API
  slug: probe-metrics-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The notes API from Probe, for notes.
  name: Probe Notes API
  slug: probe-notes-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The panes API from Probe, for panes.
  name: Probe Panes API
  slug: probe-panes-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The papers API from Probe, for papers.
  name: Probe Papers API
  slug: probe-papers-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The pins API from Probe, for pins.
  name: Probe Pins API
  slug: probe-pins-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The plans API from Probe, for plans.
  name: Probe Plans API
  slug: probe-plans-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The projects API from Probe, for projects.
  name: Probe Projects API
  slug: probe-projects-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The RL dashboard API from Probe, for rl dashboard.
  name: Probe RL dashboard API
  slug: probe-rl-dashboard-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The rules API from Probe, for rules.
  name: Probe Rules API
  slug: probe-rules-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The run-edits API from Probe, for run-edits.
  name: Probe Run Edits API
  slug: probe-run-edits-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The runs API from Probe, for runs.
  name: Probe Runs API
  slug: probe-runs-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The samples API from Probe, for samples.
  name: Probe Samples API
  slug: probe-samples-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The sandbox-state API from Probe, for sandbox-state.
  name: Probe Sandbox State API
  slug: probe-sandbox-state-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The search API from Probe, for search.
  name: Probe Search API
  slug: probe-search-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The series API from Probe, for series.
  name: Probe Series API
  slug: probe-series-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The sessions API from Probe, for sessions.
  name: Probe Sessions API
  slug: probe-sessions-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The shared-files API from Probe, for shared-files.
  name: Probe Shared Files API
  slug: probe-shared-files-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The spans API from Probe, for spans.
  name: Probe Spans API
  slug: probe-spans-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The sql API from Probe, for sql.
  name: Probe Sql API
  slug: probe-sql-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The summaries API from Probe, for summaries.
  name: Probe Summaries API
  slug: probe-summaries-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The team-note API from Probe, for team-note.
  name: Probe Team Note API
  slug: probe-team-note-api
- baseURL: https://api.prbe.ai
  baseurl_source: declared
  description: The workspaces API from Probe, for workspaces.
  name: Probe Workspaces API
  slug: probe-workspaces-api
artifact_total: 62
common:
- group: agent
  href: https://artifacts.apis.io/probe/agentic-access/probe-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/probe-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/probe/rate-limits/probe-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/probe-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/probe/plans/probe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/probe-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/probe/rules/probe-rules.yml
  title: ''
  type: Spectral
  url: rules/probe-rules.yml
- group: design
  href: https://artifacts.apis.io/probe/json-ld/probe-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/probe-context.jsonld
- group: design
  href: https://artifacts.apis.io/probe/vocabulary/probe-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/probe-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/probe/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/probe/data-model/probe-data-model.yml
  title: ''
  type: DataModel
  url: data-model/probe-data-model.yml
- group: build
  href: https://artifacts.apis.io/probe/cli/probe-cli.yml
  title: ''
  type: CLI
  url: cli/probe-cli.yml
- group: operate
  href: https://artifacts.apis.io/probe/changelog/probe-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/probe-changelog.yml
- group: design
  href: https://artifacts.apis.io/probe/conventions/probe-conventions.yml
  title: ''
  type: Conventions
  url: conventions/probe-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.useprobe.ai/security
- group: auth
  href: https://artifacts.apis.io/probe/scopes/probe-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/probe-scopes.yml
- group: design
  href: https://artifacts.apis.io/probe/lifecycle/probe-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/probe-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/probe/errors/probe-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/probe-problem-types.yml
- group: design
  href: https://artifacts.apis.io/probe/conformance/probe-conformance.yml
  title: ''
  type: Conformance
  url: conformance/probe-conformance.yml
- group: agent
  href: https://artifacts.apis.io/probe/llms/probe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/probe-llms.txt
- group: other
  href: https://artifacts.apis.io/probe/a2a/probe-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/probe-a2a.yml
- group: build
  href: https://artifacts.apis.io/probe/mcp/probe-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/probe-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/probe/mcp/probe-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/probe-mcp.yml
- group: agent
  href: https://artifacts.apis.io/probe/well-known/probe-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/probe-well-known.yml
- group: other
  href: https://artifacts.apis.io/probe/hosts/probe-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/probe-hosts.yml
- group: build
  href: https://artifacts.apis.io/probe/integrations/probe-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/probe-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/probe/vendors/probe-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/probe-vendors.yml
- group: build
  href: https://artifacts.apis.io/probe/packages/probe-packages.yml
  title: ''
  type: SDKs
  url: packages/probe-packages.yml
- group: build
  href: https://artifacts.apis.io/probe/packages/probe-packages.yml
  title: ''
  type: Packages
  url: packages/probe-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.useprobe.ai/security
- group: auth
  href: https://artifacts.apis.io/probe/authentication/probe-authentication.yml
  title: ''
  type: Authentication
  url: authentication/probe-authentication.yml
- group: auth
  href: https://artifacts.apis.io/probe/security/probe-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/probe-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/probe/security/probe-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/probe-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/probe/security/probe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/probe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://useprobe.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.prbe.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.prbe.ai/api/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.prbe.ai/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.useprobe.ai/journal/
- group: start
  title: ''
  type: Login
  url: https://platform.prbe.ai/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/prbe-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://www.useprobe.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.useprobe.ai/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/prbe-ai/probe/blob/main/CHANGELOG.md
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.useprobe.ai/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://www.useprobe.ai/privacy#subprocessors
created: '2026-12-23'
description: Probe (Probe, Corp.; useprobe.ai, also operating on prbe.ai) is a Y Combinator-backed research platform for AI/ML teams, positioned as an agent-native Weights & Biases alternative. It records a team's projects, experiments, runs, metrics, files, notes and coding-agent sessions, triages failing training and RL runs, and maps GPU capacity. Developers reach it through a read-only REST API authenticated with team API keys, a hosted OAuth-protected MCP server for Claude Code, Codex and Cursor, a Python SDK and the probe CLI.
image: https://www.useprobe.ai/favicon.ico?v=2
json_schemas:
- name: ProjectDetailOut
  property_count: 40
  slug: probe-project-detail-out
- name: ProjectExperimentDetailOut
  property_count: 38
  slug: probe-project-experiment-detail-out
- name: RunDetailOut
  property_count: 57
  slug: probe-run-detail-out
- name: RunListRowOut
  property_count: 61
  slug: probe-run-list-row-out
- name: RunPageDetailOut
  property_count: 64
  slug: probe-run-page-detail-out
- name: SampleOut
  property_count: 80
  slug: probe-sample-out
jsonld:
- class_count: 120
  name: Probe Context
  property_count: 409
  slug: probe-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.prbe.ai requiring OAuth; 10 tools listed.
  name: Probe MCP server
  slug: probe-mcp-server
modified: '2026-12-23'
name: Probe
nav: Providers
network: true
overview: 'Probe publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including Agents API, Artifact Versions API, Artifacts API, and 39 more. Tagged areas include Company, Experiment Tracking, Machine Learning, MLOps, and Reinforcement Learning.


  The Probe catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Probe''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 36 more developer resources.'
plans:
- name: Probe Plans Pricing
  plan_count: 3
  slug: probe-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 3
  name: Probe Rate Limits
  slug: probe-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Probe API Rules
  rule_count: 53
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 14
  slug: probe-rules
scopes:
- name: Probe Scopes
  scope_count: 1
  slug: probe-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 64.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.67
      facet: regulatory
      mean: 15.1
      score: 46.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.6
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 71.6
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 41
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 46.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Probe Authentication
  slug: probe-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Probe Domain Security
  slug: probe-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Probe Vulnerability Disclosure
  slug: probe-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Probe Trust Center
  slug: probe-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 3
skills:
- name: probe-compare-run-metrics
  slug: probe-compare-run-metrics
  url: https://artifacts.apis.io/probe/skills/probe-compare-run-metrics.md
- name: probe-sync-team-events
  slug: probe-sync-team-events
  url: https://artifacts.apis.io/probe/skills/probe-sync-team-events.md
- name: probe-triage-failing-runs
  slug: probe-triage-failing-runs
  url: https://artifacts.apis.io/probe/skills/probe-triage-failing-runs.md
slug: probe
tags:
- Company
- Experiment Tracking
- Machine Learning
- MLOps
- Reinforcement Learning
- AI Agents
- MCP
- Observability
- Research
website: https://useprobe.ai/
---
