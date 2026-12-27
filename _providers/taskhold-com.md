---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 1
  name: taskhold-com Agentic Access
  operation_count: 42
  slug: taskhold-com-agentic-access
  summary_line: 42 operations · 23 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://taskhold.com
  baseurl_source: declared
  description: The Account API from taskhold-com — 2 operation(s) for account.
  name: taskhold-com Account API
  slug: taskhold-com-account-api
- baseURL: https://taskhold.com
  baseurl_source: declared
  description: The Events API from taskhold-com — 2 operation(s) for events.
  name: taskhold-com Events API
  slug: taskhold-com-events-api
- baseURL: https://taskhold.com
  baseurl_source: declared
  description: The Import API from taskhold-com — 3 operation(s) for import.
  name: taskhold-com Import API
  slug: taskhold-com-import-api
- baseURL: https://taskhold.com
  baseurl_source: declared
  description: The Labels API from taskhold-com — 3 operation(s) for labels.
  name: taskhold-com Labels API
  slug: taskhold-com-labels-api
- baseURL: https://taskhold.com
  baseurl_source: declared
  description: The Live API from taskhold-com — 1 operation(s) for live.
  name: taskhold-com Live API
  slug: taskhold-com-live-api
- baseURL: https://taskhold.com
  baseurl_source: declared
  description: The Projects API from taskhold-com — 3 operation(s) for projects.
  name: taskhold-com Projects API
  slug: taskhold-com-projects-api
- baseURL: https://taskhold.com
  baseurl_source: declared
  description: The Repeats API from taskhold-com — 1 operation(s) for repeats.
  name: taskhold-com Repeats API
  slug: taskhold-com-repeats-api
- baseURL: https://taskhold.com
  baseurl_source: declared
  description: The Summary API from taskhold-com — 1 operation(s) for summary.
  name: taskhold-com Summary API
  slug: taskhold-com-summary-api
- baseURL: https://taskhold.com
  baseurl_source: declared
  description: The Tasks API from taskhold-com — 9 operation(s) for tasks.
  name: taskhold-com Tasks API
  slug: taskhold-com-tasks-api
artifact_total: 24
asyncapis:
- description: ''
  name: Taskhold Com Webhooks
  slug: taskhold-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/taskhold-com/capabilities/taskhold-com-capability-edges.yml
  title: taskhold-com Business Capability Map
  type: CapabilityMap
  url: capabilities/taskhold-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/taskhold-com/agentic-access/taskhold-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/taskhold-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/taskhold-com/plans/taskhold-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/taskhold-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/taskhold-com/rules/taskhold-com-rules.yml
  title: ''
  type: Spectral
  url: rules/taskhold-com-rules.yml
- group: design
  href: https://artifacts.apis.io/taskhold-com/json-ld/taskhold-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/taskhold-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/taskhold-com/vocabulary/taskhold-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/taskhold-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/taskhold-com/asyncapi/taskhold-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/taskhold-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/taskhold-com/data-model/taskhold-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/taskhold-com-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://taskhold.com/terms
- group: auth
  href: https://artifacts.apis.io/taskhold-com/authentication/taskhold-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/taskhold-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/taskhold-com/errors/taskhold-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/taskhold-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/taskhold-com/conformance/taskhold-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/taskhold-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/taskhold-com/llms/taskhold-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taskhold-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/taskhold-com/mcp/taskhold-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/taskhold-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/taskhold-com/well-known/taskhold-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/taskhold-com-security.txt
- group: agent
  href: https://artifacts.apis.io/taskhold-com/well-known/taskhold-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/taskhold-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/taskhold-com/hosts/taskhold-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/taskhold-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://taskhold.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://taskhold.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://taskhold.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://taskhold.com/news
- group: start
  title: ''
  type: Login
  url: https://taskhold.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://taskhold.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://taskhold.com/pricing.md
- group: start
  title: ''
  type: GettingStarted
  url: https://taskhold.com/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://taskhold.com/changelog
- group: auth
  href: https://artifacts.apis.io/taskhold-com/security/taskhold-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/taskhold-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/taskhold-com/security/taskhold-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taskhold-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://taskhold.com/
created: '2026-11-25'
description: Taskhold provides a hosted task list that developers and their AI coding agents share, enabling agents to report progress and ask questions through the Model Context Protocol (MCP) while users answer via a live board. It integrates with Claude Code, Cursor, Codex, Windsurf, VS Code, Gemini CLI, claude.ai and ChatGPT, and is priced per person at $12 per month or $120 per year after a 7‑day trial.
image: https://taskhold.com/og.png
json_schemas:
- name: LiveSnapshot
  property_count: 9
  slug: taskhold-com-live-snapshot
- name: RepeatInput
  property_count: 0
  slug: taskhold-com-repeat-input
- name: Repeat
  property_count: 12
  slug: taskhold-com-repeat
- name: TaskCreate
  property_count: 12
  slug: taskhold-com-task-create
- name: Task
  property_count: 35
  slug: taskhold-com-task
- name: TaskUpdate
  property_count: 13
  slug: taskhold-com-task-update
jsonld:
- class_count: 14
  name: Taskhold Com Context
  property_count: 77
  slug: taskhold-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at taskhold.com.
  name: taskhold-com MCP Server
  slug: taskhold-com-mcp-yml
modified: '2026-11-25'
name: taskhold-com
nav: Providers
network: true
overview: 'taskhold-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Events API, Import API, and 6 more. Tagged areas include AI Coding Agents, MCP, and Developer Tools.


  The taskhold-com catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  taskhold-com''s developer surface includes authentication, documentation, pricing, getting-started guide, API reference, and 24 more developer resources.'
plans:
- name: taskhold-com Plans Pricing
  plan_count: 1
  slug: taskhold-com-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: taskhold-com API Rules
  rule_count: 50
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 7
  slug: taskhold-com-rules
score:
  band: strong
  composite: 58.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 52.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.04
  coverage:
    artifact_dirs: 23
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 77.8
    developer_ergonomics: 39.5
    discoverability: 78.3
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: taskhold-com Authentication
  slug: taskhold-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: taskhold-com Domain Security
  slug: taskhold-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: taskhold-com Vulnerability Disclosure
  slug: taskhold-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: taskhold-com
tags:
- AI Coding Agents
- MCP
- Developer Tools
website: https://taskhold.com/
---
