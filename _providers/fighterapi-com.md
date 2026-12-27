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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: fighterapi-com Agentic Access
  operation_count: 11
  slug: fighterapi-com-agentic-access
  summary_line: 11 operations
api_count: 1
apis:
- baseURL: https://mcp.fighterapi.com
  baseurl_source: declared
  description: The Basic lookup API from fighterapi-com — 3 operation(s) for basic lookup.
  name: fighterapi-com Basic lookup API
  phrasing_intents:
  - id: get_event
    intent: Get the results of one event
    question: What were the results and judges' scores of a single fight event?
  - id: get_schedule
    intent: List scheduled fights for the next N days
    question: Which fights are scheduled in the next 30 days?
  - id: get_ratings
    intent: Get fighter ratings for a weight class
    question: Who are the top-ranked fighters in a weight class?
  phrasing_ops: 3
  slug: fighterapi-com-basic-lookup-api
- baseURL: https://mcp.fighterapi.com
  baseurl_source: declared
  description: The Static reference API from fighterapi-com — 2 operation(s) for static reference.
  name: fighterapi-com Static reference API
  phrasing_intents:
  - id: list_events
    intent: List upcoming and past events
    question: Which events are scheduled for a given season?
  - id: search_fighters
    intent: Find a fighter by name or nickname
    question: How do I get a fighter's id from their nickname?
  phrasing_ops: 2
  slug: fighterapi-com-static-reference-api
- baseURL: https://mcp.fighterapi.com
  baseurl_source: declared
  description: The Stats + aggregation API from fighterapi-com — 5 operation(s) for stats + aggregation.
  name: fighterapi-com Stats + aggregation API
  phrasing_intents:
  - id: get_fight
    intent: Get one fight's result and stats
    question: How do I get the result and full stat sheets for one fight?
  - id: get_fighter
    intent: Get one fighter's profile and stats
    question: What is a fighter's record, height and reach?
  - id: get_fighter_fights
    intent: Get a fighter's full fight history
    question: What are a fighter's last five fights?
  - id: get_leaders
    intent: Get career leaderboards for fighters
    question: Who has the highest significant strike accuracy per 15 minutes?
  - id: get_odds
    intent: Get betting lines for a fight or card
    question: What are the opening and closing moneylines for a fight?
  phrasing_ops: 5
  slug: fighterapi-com-stats-aggregation-api
- baseURL: https://mcp.fighterapi.com
  baseurl_source: declared
  description: The Time-series API from fighterapi-com — 1 operation(s) for time-series.
  name: fighterapi-com Time Series API
  phrasing_intents:
  - id: get_line_movement
    intent: See how a fight's line moved before the bell
    question: How did the moneyline for a fight move before the bell?
  phrasing_ops: 1
  slug: fighterapi-com-time-series-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/fighterapi-com/capabilities/fighterapi-com-capability-edges.yml
  title: fighterapi-com Business Capability Map
  type: CapabilityMap
  url: capabilities/fighterapi-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fighterapi-com/agentic-access/fighterapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fighterapi-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/fighterapi-com/rate-limits/fighterapi-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fighterapi-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fighterapi-com/plans/fighterapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fighterapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fighterapi-com/rules/fighterapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fighterapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fighterapi-com/vocabulary/fighterapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fighterapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fighterapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/fighterapi-com/changelog/fighterapi-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fighterapi-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/fighterapi-com/conventions/fighterapi-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fighterapi-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/fighterapi-com/authentication/fighterapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fighterapi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/fighterapi-com/lifecycle/fighterapi-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fighterapi-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fighterapi-com/errors/fighterapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fighterapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fighterapi-com/conformance/fighterapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fighterapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fighterapi-com/llms/fighterapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fighterapi-com-llms.txt
- group: build
  href: https://artifacts.apis.io/fighterapi-com/mcp/fighterapi-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/fighterapi-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fighterapi-com/mcp/fighterapi-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fighterapi-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fighterapi-com/well-known/fighterapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fighterapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fighterapi-com/hosts/fighterapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fighterapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fighterapi-com/vendors/fighterapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fighterapi-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://fighterapi.com/status
- group: start
  title: ''
  type: Sandbox
  url: https://fighterapi.com/dashboard/playground
- group: operate
  title: ''
  type: ChangeLog
  url: https://fighterapi.com/changelog
- group: auth
  href: https://artifacts.apis.io/fighterapi-com/security/fighterapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fighterapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fighterapi.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fighterapi.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://fighterapi.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://fighterapi.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://fighterapi.com/docs
- group: operate
  title: ''
  type: Support
  url: https://fighterapi.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://fighterapi.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fighterapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fighterapi.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://fighterapi.com/signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/noahowsh
- group: commercial
  href: https://artifacts.apis.io/fighterapi-com/terms/fighterapi-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fighterapi-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fighterapi-com/privacy/fighterapi-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fighterapi-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fighterapi-com/eligibility/fighterapi-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fighterapi-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fighterapi-com/ai-preferences/fighterapi-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fighterapi-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fighterapi-com/data-license/fighterapi-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fighterapi-com-data-license.yml
created: '2026-10-30'
description: FighterAPI provides a comprehensive fight data API covering UFC, PFL, and Bellator events. It offers detailed fight statistics, round‑by‑round data, fighter profiles, and sportsbook odds dating back to 2000. Users can access the data via REST endpoints or the Model Context Protocol (MCP), with a free tier of 500 credits per month and paid plans for higher usage. The service is operated by OWSH Unlimited LLC and includes documentation, pricing, support, and open source tools.
finops:
- has_sources: true
  method: derived
  name: fighterapi-com Finops
  primary_unit: ''
  service_category: ''
  slug: fighterapi-com-finops
  template: true
image: https://fighterapi.com/opengraph-image?8a6b7f7b7786f567
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.fighterapi.com requiring OAuth.
  name: fighterapi-com MCP Server
  slug: fighterapi-com-mcp-yml
modified: '2026-10-30'
name: fighterapi-com
nav: Providers
network: true
overview: 'fighterapi-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Basic lookup API, Static reference API, Stats + aggregation API, and 1 more. Tagged areas include Sports, MMA, Data, and Odds.


  The fighterapi-com catalog on APIs.io includes 1 Spectral governance ruleset.


  fighterapi-com''s developer surface includes changelog, authentication, sandbox, documentation, API reference, getting-started guide, support, and 32 more developer resources.'
plans:
- name: fighterapi-com Plans Pricing
  plan_count: 3
  slug: fighterapi-com-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 2
  name: fighterapi-com Rate Limits
  slug: fighterapi-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: fighterapi-com API Rules
  rule_count: 17
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 1
  slug: fighterapi-com-rules
score:
  band: strong
  composite: 59.1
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
    base: 59.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.12
  coverage:
    artifact_dirs: 42
    catalog_earned: 57.8
    catalog_earned_first_party: 20.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 58.0
    developer_ergonomics: 66.7
    discoverability: 66.7
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.1
  provenance:
    agentic_access: derived
    conformance: derived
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fighterapi-com/fighterapi-com-2026-11-03T131952.png
security:
- kind: authentication
  name: fighterapi-com Authentication
  slug: fighterapi-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: fighterapi-com Domain Security
  slug: fighterapi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 11
skills:
- name: fighterapi-com-get-event
  slug: fighterapi-com-get-event
  url: https://artifacts.apis.io/fighterapi-com/skills/fighterapi-com-get-event.md
- name: fighterapi-com-get-fight
  slug: fighterapi-com-get-fight
  url: https://artifacts.apis.io/fighterapi-com/skills/fighterapi-com-get-fight.md
- name: fighterapi-com-get-fighter-fights
  slug: fighterapi-com-get-fighter-fights
  url: https://artifacts.apis.io/fighterapi-com/skills/fighterapi-com-get-fighter-fights.md
- name: fighterapi-com-get-fighter
  slug: fighterapi-com-get-fighter
  url: https://artifacts.apis.io/fighterapi-com/skills/fighterapi-com-get-fighter.md
- name: fighterapi-com-get-leaders
  slug: fighterapi-com-get-leaders
  url: https://artifacts.apis.io/fighterapi-com/skills/fighterapi-com-get-leaders.md
- name: fighterapi-com-get-line-movement
  slug: fighterapi-com-get-line-movement
  url: https://artifacts.apis.io/fighterapi-com/skills/fighterapi-com-get-line-movement.md
- name: fighterapi-com-get-odds
  slug: fighterapi-com-get-odds
  url: https://artifacts.apis.io/fighterapi-com/skills/fighterapi-com-get-odds.md
- name: fighterapi-com-get-ratings
  slug: fighterapi-com-get-ratings
  url: https://artifacts.apis.io/fighterapi-com/skills/fighterapi-com-get-ratings.md
- name: fighterapi-com-get-schedule
  slug: fighterapi-com-get-schedule
  url: https://artifacts.apis.io/fighterapi-com/skills/fighterapi-com-get-schedule.md
- name: fighterapi-com-list-events
  slug: fighterapi-com-list-events
  url: https://artifacts.apis.io/fighterapi-com/skills/fighterapi-com-list-events.md
- name: fighterapi-com-search-fighters
  slug: fighterapi-com-search-fighters
  url: https://artifacts.apis.io/fighterapi-com/skills/fighterapi-com-search-fighters.md
slug: fighterapi-com
tags:
- Sports
- MMA
- Data
- Odds
website: https://fighterapi.com/
---
