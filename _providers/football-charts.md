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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.5
  scored_at: '2026-12-12'
api_count: 2
apis:
- description: Free read-only REST API for football statistics, standings, results, fixtures, match probabilities, season projections, goal timing, and prediction track record. Bearer API key auth (or X-API-Key) wit
  name: Football Charts REST API
  slug: football-charts-rest-api
- description: Hosted MCP server (protocol 2025-06-18) exposing ten read-only football statistics tools (list_leagues, get_league_table, get_rankings, get_results, get_fixtures, get_match, get_season_projection, get
  name: Football Charts MCP Server
  slug: football-charts-mcp-server
artifact_total: 10
common:
- group: company
  title: ''
  type: Blog
  url: https://www.football-charts.com/insights
- group: company
  title: ''
  type: Website
  url: https://www.football-charts.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.football-charts.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.football-charts.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.football-charts.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://www.football-charts.com/developers
- group: start
  title: ''
  type: SignUp
  url: https://www.football-charts.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://www.football-charts.com/developers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.football-charts.com/developers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.football-charts.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.football-charts.com/about
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/ddevetak/footballcharts-mcp
- group: agent
  href: https://artifacts.apis.io/football-charts/mcp/football-charts-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/football-charts-mcp.yml
- group: build
  href: https://artifacts.apis.io/football-charts/mcp/football-charts-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/football-charts-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/football-charts/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/football-charts/llms/football-charts-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/football-charts-llms.txt
- group: build
  href: https://artifacts.apis.io/football-charts/packages/football-charts-packages.yml
  title: ''
  type: Packages
  url: packages/football-charts-packages.yml
- group: auth
  href: https://artifacts.apis.io/football-charts/authentication/football-charts-authentication.yml
  title: ''
  type: Authentication
  url: authentication/football-charts-authentication.yml
- group: design
  href: https://artifacts.apis.io/football-charts/conventions/football-charts-conventions.yml
  title: ''
  type: Conventions
  url: conventions/football-charts-conventions.yml
- group: design
  href: https://artifacts.apis.io/football-charts/errors/football-charts-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/football-charts-problem-types.yml
- group: design
  href: https://artifacts.apis.io/football-charts/lifecycle/football-charts-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/football-charts-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/football-charts/conformance/football-charts-conformance.yml
  title: ''
  type: Conformance
  url: conformance/football-charts-conformance.yml
- group: design
  href: https://artifacts.apis.io/football-charts/data-model/football-charts-data-model.yml
  title: ''
  type: DataModel
  url: data-model/football-charts-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/football-charts/plans/football-charts-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/football-charts-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/football-charts/rate-limits/football-charts-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/football-charts-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/football-charts/security/football-charts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/football-charts-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/football-charts/terms/football-charts-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/football-charts-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/football-charts/privacy/football-charts-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/football-charts-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/football-charts/eligibility/football-charts-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/football-charts-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/football-charts/data-license/football-charts-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/football-charts-data-license.yml
created: '2026-09-04'
description: 'Transparent football (soccer) statistics and model predictions across 90+ leagues: league tables (classic, luck-adjusted, goals-based), results, fixtures with model probabilities, Dixon-Coles match probabilities, Monte Carlo season projections, goal-timing distributions, team match logs, and a public prediction track record. A single Dixon-Coles scoreline model produces one joint distribution per match, so 1X2, over/under and BTTS probabilities are mutually consistent by construction; season outcomes come from 10,000-run Monte Carlo simulations re-run daily. Every model signal is logged before kickoff and settled publicly. Offers a free read-only REST API with a self-describing JSON descriptor and a hosted MCP server whose tools/list is answerable anonymously.'
image: https://www.football-charts.com/fc_logo4.png
layout: provider
mcp_servers:
- description: ''
  name: Football Charts MCP Server
  slug: mcp
modified: '2026-10-06'
name: Football Charts
nav: Providers
network: true
overview: 'Football Charts is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Football, Soccer, Sports, Sports Data, and Statistics.


  Football Charts'' developer surface includes engineering blog, documentation, API reference, getting-started guide, signup flow, pricing, support, and 23 more developer resources.'
plans:
- name: Football Charts Plans Pricing
  plan_count: 2
  slug: football-charts-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 2
  name: Football Charts Rate Limits
  slug: football-charts-rate-limits
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    base: 35.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.38
  coverage:
    artifact_dirs: 23
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 66.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 36.6
  provenance:
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/football-charts/football-charts-2026-10-11T104606.png
security:
- kind: authentication
  name: Football Charts Authentication
  slug: football-charts-authentication
  summary_line: apiKey · 4 schemes
- kind: domain-security
  name: Football Charts Domain Security
  slug: football-charts-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Read a Football Charts league table
  slug: football-charts-league-standings
- name: Get Football Charts match probabilities
  slug: football-charts-match-probabilities
- name: Project a Football Charts season and check the model's record
  slug: football-charts-season-projection-and-record
slug: football-charts
tags:
- Football
- Soccer
- Sports
- Sports Data
- Statistics
- Results
- Standings
- Fixtures
- Predictions
- Probability Models
- MonteCarlo
- MCP
- Agent-Native
website: https://www.football-charts.com
---
