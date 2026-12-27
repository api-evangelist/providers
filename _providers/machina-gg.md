---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Machina Sports Agentic Access
  operation_count: 23
  slug: machina-gg-agentic-access
  summary_line: 23 operations · 23 acting
api_count: 1
apis:
- baseURL: https://api.machina.gg/world-cup/v1
  baseurl_source: declared
  description: Dixon-Coles probabilities, model-vs-market differences, de-vigged probabilities, and historical backtests for informational research. No selection, ranking, or recommendation of wagers.
  name: Machina Sports Forecast Signals API
  slug: machina-gg-forecast-signals-api
- baseURL: https://api.machina.gg/world-cup/v1
  baseurl_source: declared
  description: Grounded briefs, price-move explanations, fan sentiment, and model-vs-market differences, with sources, confidence, and caveats. Informational research only; no selection, ranking, or recommendation o
  name: Machina Sports Intelligence API
  slug: machina-gg-intelligence-api
- baseURL: https://api.machina.gg/world-cup/v1
  baseurl_source: declared
  description: Search Kalshi and Polymarket in one normalized shape, with live order-book depth, price history, and movers.
  name: Machina Sports Markets API
  slug: machina-gg-markets-api
- baseURL: https://api.machina.gg/world-cup/v1
  baseurl_source: declared
  description: Resolve any provider id to a canonical entity, then pull fixtures, standings, squads, injuries, and enriched match context.
  name: Machina Sports Match Context API
  slug: machina-gg-match-context-api
- baseURL: https://api.machina.gg/world-cup/v1
  baseurl_source: declared
  description: Composite, grounded, source-cited cards, served fresh from cache or authored on demand. Work in Claude and any AI agent.
  name: Machina Sports Skills API
  slug: machina-gg-skills-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/machina-gg/capabilities/machina-gg-capability-edges.yml
  title: Machina Sports Business Capability Map
  type: CapabilityMap
  url: capabilities/machina-gg-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/machina-gg/agentic-access/machina-gg-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/machina-gg-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/machina-gg/plans/machina-gg-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/machina-gg-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/machina-gg/rules/machina-gg-rules.yml
  title: ''
  type: Spectral
  url: rules/machina-gg-rules.yml
- group: design
  href: https://artifacts.apis.io/machina-gg/json-ld/machina-gg-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/machina-gg-context.jsonld
- group: design
  href: https://artifacts.apis.io/machina-gg/vocabulary/machina-gg-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/machina-gg-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/machina-gg/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/machina-gg/data-model/machina-gg-data-model.yml
  title: ''
  type: DataModel
  url: data-model/machina-gg-data-model.yml
- group: build
  href: https://artifacts.apis.io/machina-gg/cli/machina-gg-cli.yml
  title: ''
  type: CLI
  url: cli/machina-gg-cli.yml
- group: auth
  href: https://artifacts.apis.io/machina-gg/authentication/machina-gg-authentication.yml
  title: ''
  type: Authentication
  url: authentication/machina-gg-authentication.yml
- group: design
  href: https://artifacts.apis.io/machina-gg/errors/machina-gg-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/machina-gg-problem-types.yml
- group: design
  href: https://artifacts.apis.io/machina-gg/conformance/machina-gg-conformance.yml
  title: ''
  type: Conformance
  url: conformance/machina-gg-conformance.yml
- group: agent
  href: https://artifacts.apis.io/machina-gg/llms/machina-gg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/machina-gg-llms.txt
- group: agent
  href: https://artifacts.apis.io/machina-gg/well-known/machina-gg-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/machina-gg-well-known.yml
- group: other
  href: https://artifacts.apis.io/machina-gg/hosts/machina-gg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/machina-gg-hosts.yml
- group: other
  href: https://artifacts.apis.io/machina-gg/vendors/machina-gg-vendors.yml
  title: ''
  type: Vendors
  url: vendors/machina-gg-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://api.machina.gg/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/machina-sports
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.machina.gg/quickstart/overview
- group: auth
  href: https://artifacts.apis.io/machina-gg/security/machina-gg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/machina-gg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://machina.gg/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.machina.gg/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://machina.gg/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://machina.gg/pricing
- group: company
  title: ''
  type: Blog
  url: https://machina.gg/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://machina.gg/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://machina.gg/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://machina.gg/contact
- group: operate
  title: ''
  type: StatusPage
  url: https://status.machina.gg
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/machina-sports/sports-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/machina-sports/machina-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/machina-sports/machina-templates
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://machina.gg/.well-known/agent-skills/index.json
created: '2026-11-17'
description: Machina Sports is a sports AI agent platform enabling verified live sports workflows. Founded in 2023 and operated by GeniusTech Corporation, it provides tools for building, testing, and routing sports AI agents across broadcasting, betting, and team contexts. The platform integrates approved data, content, and AI to create fan experiences, matchday content, and operational tools, with open-source SDKs and public APIs documented for developers.
image: https://machina.gg/opengraph-image.jpeg?67e31bf89b1c1833
json_schemas:
- name: BacktestResponse
  property_count: 14
  slug: machina-gg-backtest-response
- name: EventContextResponse
  property_count: 7
  slug: machina-gg-event-context-response
- name: FixtureSelector
  property_count: 6
  slug: machina-gg-fixture-selector
- name: ForecastResponse
  property_count: 9
  slug: machina-gg-forecast-response
- name: SpotlightResponse
  property_count: 13
  slug: machina-gg-spotlight-response
- name: SquadsResponse
  property_count: 5
  slug: machina-gg-squads-response
jsonld:
- class_count: 15
  name: Machina Gg Context
  property_count: 95
  slug: machina-gg-context
layout: provider
modified: '2026-11-17'
name: Machina Sports
nav: Providers
network: true
overview: 'Machina Sports publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Forecast Signals API, Intelligence API, Markets API, and 2 more. Tagged areas include Sports, Artificial Intelligence, Platform, Sports AI, and Developers.


  The Machina Sports catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Machina Sports'' developer surface includes CLI, authentication, getting-started guide, documentation, pricing, engineering blog, support, and 26 more developer resources.'
plans:
- name: Machina Sports Plans Pricing
  plan_count: 2
  slug: machina-gg-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Machina Sports API Rules
  rule_count: 53
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 3
  slug: machina-gg-rules
score:
  band: developing
  composite: 54.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 15.1
      score: 20.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.28
  coverage:
    artifact_dirs: 27
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 75.9
    developer_ergonomics: 59.9
    discoverability: 83.9
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/machina-gg/machina-gg-2026-12-08T225656.png
security:
- kind: authentication
  name: Machina Sports Authentication
  slug: machina-gg-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Machina Sports Domain Security
  slug: machina-gg-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: machina-gg-forecast-signals
  slug: machina-gg-forecast-signals
  url: https://artifacts.apis.io/machina-gg/skills/machina-gg-forecast-signals.md
- name: machina-gg-intelligence-market-analysis
  slug: machina-gg-intelligence-market-analysis
  url: https://artifacts.apis.io/machina-gg/skills/machina-gg-intelligence-market-analysis.md
- name: machina-gg-markets-search-and-state
  slug: machina-gg-markets-search-and-state
  url: https://artifacts.apis.io/machina-gg/skills/machina-gg-markets-search-and-state.md
- name: machina-gg-match-summary
  slug: machina-gg-match-summary
  url: https://artifacts.apis.io/machina-gg/skills/machina-gg-match-summary.md
slug: machina-gg
tags:
- Sports
- Artificial Intelligence
- Platform
- Sports AI
- Developers
website: https://machina.gg/
---
