---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 71.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Skylit Agentic Access
  operation_count: 24
  slug: skylit-ai-agentic-access
  summary_line: 24 operations
api_count: 1
apis:
- baseURL: https://api.skylit.ai
  baseurl_source: declared
  description: The Account API from Skylit — 1 operation(s) for account.
  name: Skylit Account API
  slug: skylit-ai-account-api
- baseURL: https://api.skylit.ai
  baseurl_source: declared
  description: The Heatmap API from Skylit — 6 operation(s) for heatmap.
  name: Skylit Heatmap API
  slug: skylit-ai-heatmap-api
- baseURL: https://api.skylit.ai
  baseurl_source: declared
  description: The Meta API from Skylit — 2 operation(s) for meta.
  name: Skylit Meta API
  slug: skylit-ai-meta-api
- baseURL: https://api.skylit.ai
  baseurl_source: declared
  description: 'Tempest, Skylit''s volatility suite: implied vol per symbol (SVX), term structure, expected-move cones, sigma move tracking, surface and skew, call/put premium tilt, event vol and VRP, the S&P volatili'
  name: Skylit Tempest API
  slug: skylit-ai-tempest-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/skylit-ai/capabilities/skylit-ai-capability-edges.yml
  title: Skylit Business Capability Map
  type: CapabilityMap
  url: capabilities/skylit-ai-capability-edges.yml
- group: docs
  title: ''
  type: APIReference
  url: https://www.skylit.ai/docs/api-reference/tempest/implied-volatility-svx-per-symbol
- group: docs
  title: ''
  type: Documentation
  url: https://docs.skylit.ai/
- group: agent
  href: https://artifacts.apis.io/skylit-ai/agentic-access/skylit-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/skylit-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/skylit-ai/rate-limits/skylit-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/skylit-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/skylit-ai/plans/skylit-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skylit-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/skylit-ai/rules/skylit-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/skylit-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/skylit-ai/json-ld/skylit-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/skylit-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/skylit-ai/vocabulary/skylit-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/skylit-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/skylit-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/skylit-ai/data-model/skylit-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/skylit-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/skylit-ai/changelog/skylit-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/skylit-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/skylit-ai/authentication/skylit-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skylit-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/skylit-ai/errors/skylit-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/skylit-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/skylit-ai/conformance/skylit-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skylit-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/skylit-ai/llms/skylit-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skylit-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/skylit-ai/a2a/skylit-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/skylit-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/skylit-ai/mcp/skylit-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/skylit-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/skylit-ai/well-known/skylit-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skylit-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/skylit-ai/hosts/skylit-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skylit-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/skylit-ai/vendors/skylit-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skylit-ai-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.skylit.ai/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.skylit.ai</code
- group: auth
  href: https://artifacts.apis.io/skylit-ai/security/skylit-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skylit-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.skylit.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.skylit.ai/docs/guides/heatseeker
- group: operate
  title: ''
  type: Support
  url: https://app.skylit.ai/support
- group: company
  title: ''
  type: Blog
  url: https://www.skylit.ai/learn
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.skylit.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.skylit.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.skylit.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.skylit.ai/sign-up?after=stages
created: '2026-11-24'
description: Skylit provides AI‑driven market intelligence and trading tools for professional and retail traders. Their platform offers real‑time streaming data, AI‑powered analysis modules such as Nexus, Flowseeker, Heatseeker, Atlas, and Talon, and a suite of services including session replay, dedicated support, and data licensed from NASDAQ, CBOE, and OPRA. Users can start for free without a credit card, access historical market sessions, and leverage hyperintelligence to make informed trading decisions across futures, options, and equities.
image: https://www.skylit.ai/og-image.png?v=2
json_schemas:
- name: DailyStat
  property_count: 13
  slug: skylit-ai-daily-stat
- name: LevelsSummary
  property_count: 6
  slug: skylit-ai-levels-summary
- name: Meta
  property_count: 7
  slug: skylit-ai-meta
- name: SymbolHeatmap
  property_count: 10
  slug: skylit-ai-symbol-heatmap
- name: SymbolRange
  property_count: 3
  slug: skylit-ai-symbol-range
- name: VolHistoryResponse
  property_count: 2
  slug: skylit-ai-vol-history-response
jsonld:
- class_count: 25
  name: Skylit Ai Context
  property_count: 101
  slug: skylit-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.skylit.ai.
  name: Skylit MCP Server
  slug: skylit-ai-mcp-yml
modified: '2026-11-24'
name: Skylit
nav: Providers
network: true
overview: 'Skylit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Heatmap API, Meta API, and 1 more. Tagged areas include Fintech, Artificial Intelligence, Trading, Market Data, and Platform.


  The Skylit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Skylit''s developer surface includes API reference, documentation, changelog, authentication, getting-started guide, support, engineering blog, and 25 more developer resources.'
plans:
- name: Skylit Plans Pricing
  plan_count: 1
  slug: skylit-ai-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 3
  name: Skylit Rate Limits
  slug: skylit-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Skylit API Rules
  rule_count: 56
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 12
  slug: skylit-ai-rules
score:
  band: strong
  composite: 56.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.13
      facet: regulatory
      mean: 20.6
      score: 21.5
      weight: 0.15
    base: 56.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.45
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 73.5
    developer_ergonomics: 52.9
    discoverability: 85.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Skylit Authentication
  slug: skylit-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Skylit Domain Security
  slug: skylit-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: get-data
  slug: skylit-ai-get-data
  url: https://artifacts.apis.io/skylit-ai/skills/skylit-ai-get-data.md
slug: skylit-ai
tags:
- Fintech
- Artificial Intelligence
- Trading
- Market Data
- Platform
website: https://www.skylit.ai/
---
