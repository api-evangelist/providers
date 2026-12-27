---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
  band: agent-native
  dimensions:
    agent_card: near-conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: signalaf-com Agentic Access
  operation_count: 5
  slug: signalaf-com-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://signalaf.com/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The hall API from signalaf-com — 1 operation(s) for hall.
  name: signalaf-com Hall API
  phrasing_intents:
  - id: getHallOfSignal
    intent: Get all-time SigRank record holders
    question: Who holds the all-time SigRank records?
  phrasing_ops: 1
  slug: signalaf-com-hall-api
- baseURL: https://signalaf.com/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The leaderboard API from signalaf-com — 1 operation(s) for leaderboard.
  name: signalaf-com Leaderboard API
  phrasing_intents:
  - id: getLeaderboard
    intent: Get the AI operator leaderboard
    question: Which AI operators rank highest by yield over the last 30 days?
  phrasing_ops: 1
  slug: signalaf-com-leaderboard-api
- baseURL: https://signalaf.com/api/v1
  baseurl_source: declared
  description: The metrics API from signalaf-com — 1 operation(s) for metrics.
  name: signalaf-com Metrics API
  phrasing_intents:
  - id: getMetrics
    intent: List SigRank metric definitions
    question: What does each SigRank metric like Yield and Leverage mean?
  phrasing_ops: 1
  slug: signalaf-com-metrics-api
- baseURL: https://signalaf.com/api/v1
  baseurl_source: declared
  description: The operators API from signalaf-com — 2 operation(s) for operators.
  name: signalaf-com Operators API
  phrasing_intents:
  - id: getOperator
    intent: Get an operator's profile and stats
    question: What is a given operator's global rank, percentile and SNR?
  - id: getOperatorHistory
    intent: Get an operator's rank history
    question: How has one operator's rank changed over time?
  phrasing_ops: 2
  slug: signalaf-com-operators-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/signalaf-com/agentic-access/signalaf-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/signalaf-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/signalaf-com/rate-limits/signalaf-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/signalaf-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/signalaf-com/rules/signalaf-com-rules.yml
  title: ''
  type: Spectral
  url: rules/signalaf-com-rules.yml
- group: design
  href: https://artifacts.apis.io/signalaf-com/json-ld/signalaf-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/signalaf-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/signalaf-com/vocabulary/signalaf-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/signalaf-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/signalaf-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/signalaf-com/data-model/signalaf-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/signalaf-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/signalaf-com/authentication/signalaf-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/signalaf-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/signalaf-com/scopes/signalaf-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/signalaf-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/signalaf-com/errors/signalaf-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/signalaf-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/signalaf-com/conformance/signalaf-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/signalaf-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/signalaf-com/llms/signalaf-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signalaf-com-llms.txt
- group: other
  href: https://artifacts.apis.io/signalaf-com/a2a/signalaf-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/signalaf-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/signalaf-com/mcp/signalaf-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/signalaf-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/signalaf-com/mcp/signalaf-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/signalaf-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/signalaf-com/well-known/signalaf-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/signalaf-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/signalaf-com/hosts/signalaf-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/signalaf-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/signalaf-com/vendors/signalaf-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/signalaf-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/signalaf-com/packages/signalaf-com-packages.yml
  title: ''
  type: SDKs
  url: packages/signalaf-com-packages.yml
- group: build
  href: https://artifacts.apis.io/signalaf-com/packages/signalaf-com-packages.yml
  title: ''
  type: Packages
  url: packages/signalaf-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://signalaf.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://signalaf.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://signalaf.com/pricing
- group: start
  title: ''
  type: Login
  url: https://signalaf.com/login
- group: auth
  href: https://artifacts.apis.io/signalaf-com/security/signalaf-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signalaf-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://signalaf.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://signalaf.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://signalaf.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://signalaf.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://signalaf.com/auth.md
- group: operate
  title: ''
  type: Support
  url: https://signalaf.com/contact
- group: company
  title: ''
  type: Blog
  url: https://signalaf.com/blog
- group: commercial
  href: https://artifacts.apis.io/signalaf-com/terms/signalaf-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/signalaf-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/signalaf-com/privacy/signalaf-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/signalaf-com-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/signalaf-com/ai-preferences/signalaf-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/signalaf-com-ai-preferences.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://signalaf.com/.well-known/agent-skills/index.json
created: '2026-10-30'
description: SignalAF (legal name Ello Cello LLC) provides the SigRank AI leaderboard platform that ranks AI operators by Yield, a metric combining cache reads, output and input efficiency. The service offers a public REST API with OpenAPI 3.0 specification, authentication via Supabase OAuth and API keys, rate‑limit policies, error handling with RFC 9457 problem details, versioned endpoints under /api/v1, and extensive developer documentation hosted at https://signalaf.com/developers. The organization is based in Buffalo, NY, and maintains open‑source SDKs and tools.
image: https://signalaf.com/logo.png
json_schemas:
- name: HallOfSignal
  property_count: 2
  slug: signalaf-com-hall-of-signal
- name: Leaderboard
  property_count: 1
  slug: signalaf-com-leaderboard
- name: Operator
  property_count: 6
  slug: signalaf-com-operator
jsonld:
- class_count: 3
  name: Signalaf Com Context
  property_count: 9
  slug: signalaf-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at signalaf.com.
  name: signalaf-com MCP Server
  slug: signalaf-com-mcp-yml
modified: '2026-10-30'
name: signalaf-com
nav: Providers
network: true
overview: 'signalaf-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Hall API, Leaderboard API, Metrics API, and 1 more. Tagged areas include Artificial Intelligence, Analytics, Leaderboards, OpenAPI, and Public APIs.


  The signalaf-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  signalaf-com''s developer surface includes authentication, pricing, documentation, API reference, getting-started guide, support, engineering blog, and 29 more developer resources.'
plans:
- name: signalaf-com Plans Pricing
  plan_count: 0
  slug: signalaf-com-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 1
  name: signalaf-com Rate Limits
  slug: signalaf-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: signalaf-com API Rules
  rule_count: 16
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 1
  slug: signalaf-com-rules
scopes:
- name: signalaf-com Scopes
  scope_count: 4
  slug: signalaf-com-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 54.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    base: 52.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.32
  coverage:
    artifact_dirs: 40
    catalog_earned: 64.8
    catalog_earned_first_party: 8.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 35.6
    contract_quality: 60.4
    developer_ergonomics: 69.1
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/signalaf-com/signalaf-com-2026-11-03T143157.png
security:
- kind: authentication
  name: signalaf-com Authentication
  slug: signalaf-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: signalaf-com Domain Security
  slug: signalaf-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: get-hall-of-signal
  slug: signalaf-com-get-hall-of-signal
  url: https://artifacts.apis.io/signalaf-com/skills/signalaf-com-get-hall-of-signal.md
- name: get-leaderboard
  slug: signalaf-com-get-leaderboard
  url: https://artifacts.apis.io/signalaf-com/skills/signalaf-com-get-leaderboard.md
- name: get-metrics
  slug: signalaf-com-get-metrics
  url: https://artifacts.apis.io/signalaf-com/skills/signalaf-com-get-metrics.md
- name: get-operator
  slug: signalaf-com-get-operator
  url: https://artifacts.apis.io/signalaf-com/skills/signalaf-com-get-operator.md
slug: signalaf-com
tags:
- Artificial Intelligence
- Analytics
- Leaderboards
- OpenAPI
- Public APIs
website: https://signalaf.com/
---
