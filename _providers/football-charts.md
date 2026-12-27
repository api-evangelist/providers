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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Football Charts Agentic Access
  operation_count: 14
  slug: football-charts-agentic-access
  summary_line: 14 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.football-charts.com/api/v1
  baseurl_source: declared
  description: 'Read-only REST API for football (soccer) statistics: league tables, results with half-time scores and goal minutes, fixtures with Dixon-Coles model probabilities, Monte Carlo season projections, goal '
  name: Football Charts REST API
  slug: football-charts-rest-api
- description: Hosted MCP server (protocol 2025-06-18) exposing read-only football statistics tools (list_leagues, get_league_table, get_rankings, get_results, get_fixtures, get_match, get_season_projection, get_tea
  name: Football Charts MCP Server
  slug: football-charts-mcp-server
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/football-charts/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/football-charts/agentic-access/football-charts-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/football-charts-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/football-charts/rules/football-charts-rules.yml
  title: ''
  type: Spectral
  url: rules/football-charts-rules.yml
- group: design
  href: https://artifacts.apis.io/football-charts/json-ld/football-charts-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/football-charts-context.jsonld
- group: design
  href: https://artifacts.apis.io/football-charts/vocabulary/football-charts-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/football-charts-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/football-charts/hosts/football-charts-hosts.yml
  title: ''
  type: Hosts
  url: hosts/football-charts-hosts.yml
- group: build
  href: https://artifacts.apis.io/football-charts/integrations/football-charts-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/football-charts-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/football-charts/vendors/football-charts-vendors.yml
  title: ''
  type: Vendors
  url: vendors/football-charts-vendors.yml
- group: build
  href: https://artifacts.apis.io/football-charts/packages/football-charts-packages.yml
  title: ''
  type: SDKs
  url: packages/football-charts-packages.yml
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
  title: Free API key registration form
  type: SignUp
  url: https://www.football-charts.com/developers
- group: commercial
  title: Football API pricing
  type: Pricing
  url: https://www.football-charts.com/football-api-pricing
- group: commercial
  title: API terms (attribution required, no resale)
  type: TermsOfService
  url: https://www.football-charts.com/developers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.football-charts.com/privacy
- group: operate
  title: About & contact
  type: Support
  url: https://www.football-charts.com/about
- group: build
  title: footballcharts-mcp (MIT)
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
jsonld:
- class_count: 1
  name: Football Charts Context
  property_count: 1
  slug: football-charts-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.football-charts.com over HTTP requiring an API key; 10 tools listed.
  name: Football Charts MCP Server
  slug: football-charts
modified: '2026-12-16'
name: Football Charts
nav: Providers
network: true
overview: 'Football Charts publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including REST API, and 1 more. Tagged areas include Football, Soccer, Sports, Sports Data, and Statistics.


  The Football Charts catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Football Charts'' developer surface includes engineering blog, documentation, API reference, getting-started guide, signup flow, pricing, support, and 31 more developer resources.'
plans:
- name: Football Charts Plans Pricing
  plan_count: 5
  slug: football-charts-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 4
  name: Football Charts Rate Limits
  slug: football-charts-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Football Charts API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: football-charts-rules
score:
  band: strong
  composite: 59.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.95
  coverage:
    artifact_dirs: 31
    catalog_earned: 71.8
    catalog_earned_first_party: 24.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 67.4
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 33.3
  previous_composite: 59.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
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
- name: football-charts-league-standings
  slug: football-charts-league-standings
  url: https://artifacts.apis.io/football-charts/skills/football-charts-league-standings.md
- name: football-charts-match-probabilities
  slug: football-charts-match-probabilities
  url: https://artifacts.apis.io/football-charts/skills/football-charts-match-probabilities.md
- name: football-charts-season-projection-and-record
  slug: football-charts-season-projection-and-record
  url: https://artifacts.apis.io/football-charts/skills/football-charts-season-projection-and-record.md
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
