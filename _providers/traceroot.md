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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 0
  name: TraceRoot Agentic Access
  operation_count: 71
  slug: traceroot-agentic-access
  summary_line: 71 operations · 33 acting
api_count: 1
apis:
- description: Remote MCP server that connects Claude, ChatGPT, Cursor or Gemini to traceroot so they can read traces, findings, alerts, datasets and eval runs, plus run read-only SQL; it needs an OAuth bearer crede
  name: traceroot MCP Server
  slug: traceroot-mcp-server
- baseURL: https://app.traceroot.ai
  baseurl_source: declared
  description: The Account API from TraceRoot, for account.
  name: TraceRoot Account API
  slug: traceroot-account-api
- baseURL: https://app.traceroot.ai
  baseurl_source: declared
  description: The Alerts API from TraceRoot, for alerts.
  name: TraceRoot Alerts API
  slug: traceroot-alerts-api
- baseURL: https://app.traceroot.ai
  baseurl_source: declared
  description: The Dashboards API from TraceRoot, for dashboards.
  name: TraceRoot Dashboards API
  slug: traceroot-dashboards-api
- baseURL: https://app.traceroot.ai
  baseurl_source: declared
  description: The Detectors API from TraceRoot, for detectors.
  name: TraceRoot Detectors API
  slug: traceroot-detectors-api
- baseURL: https://app.traceroot.ai
  baseurl_source: declared
  description: The Labels API from TraceRoot, for labels.
  name: TraceRoot Labels API
  slug: traceroot-labels-api
- baseURL: https://app.traceroot.ai
  baseurl_source: declared
  description: The Loops API from TraceRoot, for loops.
  name: TraceRoot Loops API
  slug: traceroot-loops-api
- baseURL: https://app.traceroot.ai
  baseurl_source: declared
  description: The Offline Eval API from TraceRoot, for offline eval.
  name: TraceRoot Offline Eval API
  slug: traceroot-offline-eval-api
- baseURL: https://app.traceroot.ai
  baseurl_source: declared
  description: The Sessions API from TraceRoot, for sessions.
  name: TraceRoot Sessions API
  slug: traceroot-sessions-api
- baseURL: https://app.traceroot.ai
  baseurl_source: declared
  description: The Signals API from TraceRoot, for signals.
  name: TraceRoot Signals API
  slug: traceroot-signals-api
- baseURL: https://app.traceroot.ai
  baseurl_source: declared
  description: The SQL API from TraceRoot, for sql.
  name: TraceRoot SQL API
  slug: traceroot-sql-api
- baseURL: https://app.traceroot.ai
  baseurl_source: declared
  description: The Traces API from TraceRoot, for traces.
  name: TraceRoot Traces API
  slug: traceroot-traces-api
- baseURL: https://app.traceroot.ai
  baseurl_source: declared
  description: The Whoami API from TraceRoot, for whoami.
  name: TraceRoot Whoami API
  slug: traceroot-whoami-api
- baseURL: https://app.traceroot.ai
  baseurl_source: declared
  description: The Widgets API from TraceRoot, for widgets.
  name: TraceRoot Widgets API
  slug: traceroot-widgets-api
artifact_total: 36
common:
- group: agent
  href: https://artifacts.apis.io/traceroot/agentic-access/traceroot-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/traceroot-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/traceroot/rate-limits/traceroot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/traceroot-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/traceroot/plans/traceroot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/traceroot-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/traceroot/rules/traceroot-rules.yml
  title: ''
  type: Spectral
  url: rules/traceroot-rules.yml
- group: design
  href: https://artifacts.apis.io/traceroot/json-ld/traceroot-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/traceroot-context.jsonld
- group: design
  href: https://artifacts.apis.io/traceroot/vocabulary/traceroot-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/traceroot-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/traceroot/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/traceroot/data-model/traceroot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/traceroot-data-model.yml
- group: build
  href: https://artifacts.apis.io/traceroot/cli/traceroot-cli.yml
  title: ''
  type: CLI
  url: cli/traceroot-cli.yml
- group: operate
  href: https://artifacts.apis.io/traceroot/changelog/traceroot-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/traceroot-changelog.yml
- group: design
  href: https://artifacts.apis.io/traceroot/conventions/traceroot-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/traceroot-conventions.yml
- group: design
  href: https://artifacts.apis.io/traceroot/conventions/traceroot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/traceroot-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://traceroot.ai/security
- group: auth
  href: https://artifacts.apis.io/traceroot/authentication/traceroot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/traceroot-authentication.yml
- group: auth
  href: https://artifacts.apis.io/traceroot/scopes/traceroot-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/traceroot-scopes.yml
- group: design
  href: https://artifacts.apis.io/traceroot/lifecycle/traceroot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/traceroot-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/traceroot/errors/traceroot-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/traceroot-error-codes.yml
- group: design
  href: https://artifacts.apis.io/traceroot/errors/traceroot-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/traceroot-problem-types.yml
- group: design
  href: https://artifacts.apis.io/traceroot/conformance/traceroot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/traceroot-conformance.yml
- group: other
  href: https://artifacts.apis.io/traceroot/overlays/traceroot-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/traceroot-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/traceroot/llms/traceroot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/traceroot-llms.txt
- group: build
  href: https://artifacts.apis.io/traceroot/mcp/traceroot-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/traceroot-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/traceroot/mcp/traceroot-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/traceroot-mcp.yml
- group: agent
  href: https://artifacts.apis.io/traceroot/well-known/traceroot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/traceroot-well-known.yml
- group: other
  href: https://artifacts.apis.io/traceroot/hosts/traceroot-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/traceroot-hosts.yml
- group: build
  href: https://artifacts.apis.io/traceroot/integrations/traceroot-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/traceroot-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/traceroot/vendors/traceroot-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/traceroot-vendors.yml
- group: build
  href: https://artifacts.apis.io/traceroot/packages/traceroot-packages.yml
  title: ''
  type: SDKs
  url: packages/traceroot-packages.yml
- group: build
  href: https://artifacts.apis.io/traceroot/packages/traceroot-packages.yml
  title: ''
  type: Packages
  url: packages/traceroot-packages.yml
- group: company
  title: ''
  type: Website
  url: https://traceroot.ai
- group: docs
  title: ''
  type: Documentation
  url: https://traceroot.ai/docs/getting-started/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://traceroot.ai/docs/api-reference/authentication
- group: start
  title: ''
  type: GettingStarted
  url: https://traceroot.ai/docs/cli/get-started
- group: company
  title: ''
  type: Blog
  url: https://traceroot.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://traceroot.ai/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://traceroot.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.traceroot.ai/auth/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.traceroot.ai/auth/sign-in
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/TM2m3CtKuC
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/traceroot-ai
- group: auth
  title: ''
  type: Security
  url: https://traceroot.ai/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://traceroot.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://traceroot.ai/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://traceroot.ai/llms.txt
- group: other
  title: ''
  type: X
  url: https://x.com/TracerootAI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/traceroot-ai
- group: auth
  href: https://artifacts.apis.io/traceroot/security/traceroot-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/traceroot-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/traceroot/security/traceroot-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/traceroot-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/traceroot/security/traceroot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/traceroot-domain-security.yml
created: '2026-12-24'
description: TraceRoot, Inc. (styled "traceroot") is a Y Combinator-backed company building an open-source AI agent improvement and observability platform. It traces model and tool calls in production agent runs, runs LLM-judge detectors to catch silent failures, clusters recurring flagged traces into signals with repository-aware root cause analysis, and verifies fixes with offline evaluations, delivered through a hosted web app, a self-hostable open-source server, Python and TypeScript SDKs, a CLI, agent skills, and a public API authenticated with API keys.
image: https://traceroot.ai/social/home.png
json_schemas:
- name: AlertDetail
  property_count: 25
  slug: traceroot-alert-detail
- name: CreateWidgetRequest
  property_count: 6
  slug: traceroot-create-widget-request
- name: ReadRunResponse
  property_count: 24
  slug: traceroot-read-run-response
- name: SignalDetail
  property_count: 15
  slug: traceroot-signal-detail
- name: UpdateWidgetRequest
  property_count: 4
  slug: traceroot-update-widget-request
- name: UpsertResultRequest
  property_count: 12
  slug: traceroot-upsert-result-request
jsonld:
- class_count: 120
  name: Traceroot Context
  property_count: 258
  slug: traceroot-context
layout: provider
mcp_servers:
- description: Read your AI agent traces, findings, alerts, datasets and eval runs in traceroot. Read-only.
  name: traceroot MCP servers
  slug: io-github-traceroot-ai-traceroot
modified: '2026-12-24'
name: TraceRoot
nav: Providers
network: true
overview: 'TraceRoot publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Account API, Alerts API, Dashboards API, and 11 more. Tagged areas include Company, AI Agents, Observability, Tracing, and LLM Evaluation.


  The TraceRoot catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TraceRoot''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 42 more developer resources.'
plans:
- name: TraceRoot Plans Pricing
  plan_count: 4
  slug: traceroot-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 18
  name: TraceRoot Rate Limits
  slug: traceroot-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: TraceRoot API Rules
  rule_count: 58
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 7
  slug: traceroot-rules
scopes:
- name: TraceRoot Scopes
  scope_count: 2
  slug: traceroot-scopes
  summary_line: 2 scopes
score:
  band: exemplar
  composite: 77.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 67.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.54
  coverage:
    artifact_dirs: 30
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 82.1
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 61.1
security:
- kind: authentication
  name: TraceRoot Authentication
  slug: traceroot-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: TraceRoot Domain Security
  slug: traceroot-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: TraceRoot Vulnerability Disclosure
  slug: traceroot-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: TraceRoot Trust Center
  slug: traceroot-trust-center
  summary_line: ISO 27001, HIPAA
skill_count: 5
skills:
- name: traceroot-investigate-a-trace
  slug: traceroot-investigate-a-trace
  url: https://artifacts.apis.io/traceroot/skills/traceroot-investigate-a-trace.md
- name: traceroot-query-traces-with-sql
  slug: traceroot-query-traces-with-sql
  url: https://artifacts.apis.io/traceroot/skills/traceroot-query-traces-with-sql.md
- name: traceroot-report-an-evaluation-run
  slug: traceroot-report-an-evaluation-run
  url: https://artifacts.apis.io/traceroot/skills/traceroot-report-an-evaluation-run.md
- name: traceroot-set-up-an-alert
  slug: traceroot-set-up-an-alert
  url: https://artifacts.apis.io/traceroot/skills/traceroot-set-up-an-alert.md
- name: traceroot-triage-signals
  slug: traceroot-triage-signals
  url: https://artifacts.apis.io/traceroot/skills/traceroot-triage-signals.md
slug: traceroot
tags:
- Company
- AI Agents
- Observability
- Tracing
- LLM Evaluation
- Root Cause Analysis
- Open Source
- Developer Tools
website: https://traceroot.ai
---
