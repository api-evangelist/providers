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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    event_surface_described: verified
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
  score: 39.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted Model Context Protocol server exposing the SkipOdds Index to AI assistants — stateless streamable-http at https://skipodds.com/mcp, protocol version 2025-06-18, five read-only tools (list_fixtu
  name: SkipOdds MCP Server
  slug: skipodds-mcp-server
- baseURL: https://skipodds.com
  baseurl_source: spec
  description: The Alerts API from SkipOdds — 1 operation(s) for alerts.
  name: SkipOdds Alerts API
  phrasing_intents:
  - id: listAlertWebhooks
    intent: List movement-alert webhooks
    question: Which webhooks have I registered for movement alerts?
  - id: createAlertWebhook
    intent: Register a movement-alert webhook
    question: How do I get a webhook fired when the Index crosses a threshold?
  phrasing_ops: 2
  slug: skipodds-alerts-api
- baseURL: https://skipodds.com
  baseurl_source: spec
  description: The Fixtures API from SkipOdds — 6 operation(s) for fixtures.
  name: SkipOdds Fixtures API
  phrasing_intents:
  - id: listFixtures
    intent: List soccer fixtures with the SkipOdds Index
    question: What are the latest soccer fixtures with the SkipOdds Index?
  - id: getFixture
    intent: Get one soccer fixture
    question: What does the SkipOdds Index say about a specific soccer match?
  - id: getFixtureMovement
    intent: Track how a soccer fixture's Index moved
    question: How has the SkipOdds Index for a soccer match changed over time?
  - id: listSportFixtures
    intent: List fixtures for a non-soccer sport
    question: What are the fixtures for a sport like tennis or cricket?
  - id: getSportFixture
    intent: Get one non-soccer fixture by sport and id
    question: Which endpoint returns the fair win probabilities for one basketball or tennis game?
  - id: getSportFixtureMovement
    intent: See index movement for a non-soccer fixture
    question: Has the index for a non-soccer fixture moved over the last few hours?
  phrasing_ops: 6
  slug: skipodds-fixtures-api
- baseURL: https://skipodds.com
  baseurl_source: spec
  description: The Golf API from SkipOdds — 2 operation(s) for golf.
  name: SkipOdds Golf API
  phrasing_intents:
  - id: listGolfTournaments
    intent: List golf tournaments with de-vigged winner probabilities
    question: Which golf tournaments have de-vigged outright-winner probabilities?
  - id: getGolfTournament
    intent: Get a golf tournament with its full priced field
    question: What does a single golf tournament's full priced field include?
  phrasing_ops: 2
  slug: skipodds-golf-api
- baseURL: https://skipodds.com
  baseurl_source: spec
  description: The Outrights API from SkipOdds — 1 operation(s) for outrights.
  name: SkipOdds Outrights API
  phrasing_intents:
  - id: listOutrights
    intent: Get tournament-winner probabilities
    question: What are the fair win probabilities for a tournament before any team has been eliminated?
  phrasing_ops: 1
  slug: skipodds-outrights-api
artifact_total: 17
asyncapis:
- description: ''
  name: Skipodds Webhooks
  slug: skipodds-webhooks
collections:
- collection_type: open
  name: SkipOdds
  slug: open-skipodds
common:
- group: company
  title: ''
  type: Website
  url: https://www.skipodds.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://skipodds.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://skipodds.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://skipodds.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://skipodds.com/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://skipodds.com/#free
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skipodds.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skipodds.com/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:hello@skipodds.com
- group: agent
  href: https://artifacts.apis.io/skipodds/mcp/skipodds-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/skipodds-mcp.yml
- group: build
  href: https://artifacts.apis.io/skipodds/mcp/skipodds-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/skipodds-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/skipodds/llms/skipodds-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skipodds-llms.txt
- group: agent
  href: https://artifacts.apis.io/skipodds/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/skipodds/authentication/skipodds-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skipodds-authentication.yml
- group: design
  href: https://artifacts.apis.io/skipodds/conventions/skipodds-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skipodds-conventions.yml
- group: design
  href: https://artifacts.apis.io/skipodds/errors/skipodds-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/skipodds-problem-types.yml
- group: design
  href: https://artifacts.apis.io/skipodds/data-model/skipodds-data-model.yml
  title: ''
  type: DataModel
  url: data-model/skipodds-data-model.yml
- group: design
  href: https://artifacts.apis.io/skipodds/lifecycle/skipodds-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/skipodds-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/skipodds/conformance/skipodds-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skipodds-conformance.yml
- group: build
  href: https://artifacts.apis.io/skipodds/packages/skipodds-packages.yml
  title: ''
  type: Packages
  url: packages/skipodds-packages.yml
- group: design
  href: https://artifacts.apis.io/skipodds/components/skipodds-components.yml
  title: ''
  type: Components
  url: components/skipodds-components.yml
- group: start
  href: https://artifacts.apis.io/skipodds/sandbox/skipodds-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/skipodds-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/skipodds/plans/skipodds-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skipodds-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/skipodds/rate-limits/skipodds-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/skipodds-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/skipodds/asyncapi/skipodds-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/skipodds-webhooks.yml
- group: other
  href: https://artifacts.apis.io/skipodds/overlays/skipodds-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/skipodds-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/skipodds/security/skipodds-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skipodds-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/skipodds/terms/skipodds-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/skipodds-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/skipodds/privacy/skipodds-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/skipodds-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/skipodds/eligibility/skipodds-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/skipodds-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/skipodds/data-license/skipodds-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/skipodds-data-license.yml
created: '2026-07-17'
description: 'SkipOdds is a sports-odds data API from SkipSeek Inc. that publishes de-vigged consensus win probabilities — the SkipOdds Index — across 13 sports: soccer, American football, basketball, baseball, hockey, college football, college basketball, tennis, golf, cricket, rugby, MMA and boxing. Every surveyed bookmaker price for a market is averaged and stripped of its margin so the returned probabilities sum to exactly 100%, with fair decimal odds, the number of books surveyed, and the margin removed carried alongside. The surface covers fixtures, tournament outrights, line movement over a configurable window, and threshold-triggered webhook alerts, and is offered three ways: a public OpenAPI 3.0.3 REST contract, an anonymous streamable-http MCP server, and a keyless embeddable widget. Data is informational only — no bets are taken, no funds held, and no bookmaker names exposed.'
finops:
- has_sources: true
  method: derived
  name: SkipOdds Finops
  primary_unit: ''
  service_category: ''
  slug: skipodds-finops
  template: true
image: https://skipodds.com/favicon.png
layout: provider
mcp_servers:
- description: ''
  name: SkipOdds MCP Server
  slug: mcp
modified: '2026-08-11'
name: SkipOdds
nav: Providers
network: true
overview: 'SkipOdds publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Alerts API, Fixtures API, Golf API, and 2 more. Tagged areas include Sports, Odds, Probabilities, Betting Data, and DE Vig.


  The SkipOdds catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  SkipOdds'' developer surface includes documentation, API reference, pricing, signup flow, support, authentication, sandbox, and 24 more developer resources.'
plans:
- name: SkipOdds Plans Pricing
  plan_count: 6
  slug: skipodds-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: SkipOdds Rate Limits
  slug: skipodds-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: SkipOdds API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: skipodds-rules
score:
  band: developing
  composite: 49.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 20.6
      score: 23.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.68
  coverage:
    artifact_dirs: 34
    catalog_earned: 60.5
    catalog_earned_first_party: 24.0
    catalog_gap: 54.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 64.9
    contract_governance: 18.2
    contract_quality: 56.4
    developer_ergonomics: 50.6
    discoverability: 60.0
    operational_transparency: 35.7
  previous_composite: 49.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/skipodds/skipodds-2026-08-17T081914.png
security:
- kind: authentication
  name: SkipOdds Authentication
  slug: skipodds-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: SkipOdds Domain Security
  slug: skipodds-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: skipodds-read-fair-probabilities
  slug: skipodds-read-fair-probabilities
  url: https://artifacts.apis.io/skipodds/skills/skipodds-read-fair-probabilities.md
- name: skipodds-tournament-outrights
  slug: skipodds-tournament-outrights
  url: https://artifacts.apis.io/skipodds/skills/skipodds-tournament-outrights.md
- name: skipodds-track-line-movement
  slug: skipodds-track-line-movement
  url: https://artifacts.apis.io/skipodds/skills/skipodds-track-line-movement.md
slug: skipodds
tags:
- Sports
- Odds
- Probabilities
- Betting Data
- DE Vig
- Sports Data
- Real-Time
- Webhook
- Sports Betting
- MCP
- Market Data
website: https://www.skipodds.com/
---
