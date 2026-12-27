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
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
  score: 49.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://app.hue.run
  baseurl_source: declared
  description: Hue's REST API at https://app.hue.run/api/v1, documented in prose across docs.hue.run (World instances, event subscriptions, trace blobs, OTLP trace/log ingest at /api/v1/otlp/v1/traces and /logs), au
  name: Hue API
  slug: hue-api
- description: Hosted MCP server for Hue project data (Worlds, instances, traces, cases, runs, evaluators). Connect with OAuth or a Read / Read and write project key; anonymous tools/list returns 401 with WWW-Authen
  name: Hue MCP Server
  slug: hue-mcp-server
artifact_total: 15
common:
- group: operate
  href: https://artifacts.apis.io/hue/rate-limits/hue-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hue-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/hue/rules/hue-rules.yml
  title: ''
  type: Spectral
  url: rules/hue-rules.yml
- group: design
  href: https://artifacts.apis.io/hue/json-ld/hue-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hue-context.jsonld
- group: design
  href: https://artifacts.apis.io/hue/vocabulary/hue-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hue-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hue/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hue/data-model/hue-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hue-data-model.yml
- group: build
  href: https://artifacts.apis.io/hue/cli/hue-cli.yml
  title: ''
  type: CLI
  url: cli/hue-cli.yml
- group: operate
  href: https://artifacts.apis.io/hue/changelog/hue-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hue-changelog.yml
- group: design
  href: https://artifacts.apis.io/hue/conventions/hue-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hue-conventions.yml
- group: design
  href: https://artifacts.apis.io/hue/conventions/hue-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hue-conventions.yml
- group: auth
  href: https://artifacts.apis.io/hue/authentication/hue-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hue-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hue/scopes/hue-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hue-scopes.yml
- group: design
  href: https://artifacts.apis.io/hue/lifecycle/hue-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hue-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hue/errors/hue-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/hue-error-codes.yml
- group: design
  href: https://artifacts.apis.io/hue/conformance/hue-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hue-conformance.yml
- group: other
  href: https://artifacts.apis.io/hue/overlays/hue-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hue-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/hue/llms/hue-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hue-llms.txt
- group: other
  href: https://artifacts.apis.io/hue/a2a/hue-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hue-a2a.yml
- group: build
  href: https://artifacts.apis.io/hue/mcp/hue-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/hue-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hue/mcp/hue-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hue-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hue/well-known/hue-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hue-well-known.yml
- group: other
  href: https://artifacts.apis.io/hue/hosts/hue-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hue-hosts.yml
- group: build
  href: https://artifacts.apis.io/hue/integrations/hue-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hue-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hue/vendors/hue-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hue-vendors.yml
- group: build
  href: https://artifacts.apis.io/hue/packages/hue-packages.yml
  title: ''
  type: SDKs
  url: packages/hue-packages.yml
- group: build
  href: https://artifacts.apis.io/hue/packages/hue-packages.yml
  title: ''
  type: Packages
  url: packages/hue-packages.yml
- group: auth
  href: https://artifacts.apis.io/hue/security/hue-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hue-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hue.run/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hue.run
- group: docs
  title: ''
  type: APIReference
  url: https://docs.hue.run/reference/python
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hue.run/quickstart
- group: start
  title: ''
  type: Login
  url: https://app.hue.run
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.hue.run/
- group: company
  title: ''
  type: Newsroom
  url: https://hue.run/company
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hue.run/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hue.run/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hue-intelligence
- group: other
  title: ''
  type: X
  url: https://x.com/hue_simulations
- group: other
  title: ''
  type: Email
  url: mailto:founders@hue.run
created: '2026-12-16'
description: 'Hue (Hue Intelligence Inc., hue.run) builds simulations for AI agents: it lets teams test an agent in realistic "Worlds" made of simulated apps such as Slack, Gmail, Jira, Linear, Notion and Salesforce, populated with representative data and stateful environments. Developers trace and evaluate agents with Python and TypeScript SDKs, a CLI, OpenTelemetry and LangChain integrations, run evals in CI, and connect agents through a hosted Hue MCP server. Backed by Y Combinator.'
image: https://hue.run/brand/hue-share.png
json_schemas:
- name: PostApiV1EventSubscriptionsRequest
  property_count: 4
  slug: hue-post-api-v1-event-subscriptions-request
- name: PostApiV1InstancesRequest
  property_count: 2
  slug: hue-post-api-v1-instances-request
jsonld:
- class_count: 3
  name: Hue Context
  property_count: 10
  slug: hue-context
layout: provider
mcp_servers:
- description: 'Hue''s hosted, stateless Streamable-HTTP MCP server for project data (Worlds, instances, traces, spans, eval sets, evaluators, runs, cases, judges, intents). Tool names, access levels and descriptions '
  name: Hue MCP Server
  slug: hue-mcp-server
modified: '2026-12-16'
name: Hue
nav: Providers
network: true
overview: 'Hue is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Simulation, Evaluation, and Testing.


  The Hue catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hue''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, and 33 more developer resources.'
plans:
- name: Hue Plans Pricing
  plan_count: 0
  slug: hue-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 4
  name: Hue Rate Limits
  slug: hue-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Hue API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: hue-rules
scopes:
- name: Hue Scopes
  scope_count: 2
  slug: hue-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 45.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    base: 42.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.44
  coverage:
    artifact_dirs: 29
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -10.4
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 26.1
    developer_ergonomics: 57.6
    discoverability: 76.7
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: falling
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Hue Authentication
  slug: hue-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Hue Domain Security
  slug: hue-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: hue-download-trace-file
  slug: hue-download-trace-file
  url: https://artifacts.apis.io/hue/skills/hue-download-trace-file.md
- name: hue
  slug: hue-published-skill
  url: https://artifacts.apis.io/hue/skills/hue-published-skill.md
- name: hue-slack-world-events
  slug: hue-slack-world-events
  url: https://artifacts.apis.io/hue/skills/hue-slack-world-events.md
slug: hue
tags:
- Company
- AI Agents
- Simulation
- Evaluation
- Testing
- Observability
- MCP
website: https://hue.run/
---
