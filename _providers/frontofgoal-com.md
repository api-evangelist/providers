---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 11.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Front of Goal Agentic Access
  operation_count: 7
  slug: frontofgoal-com-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- description: Soccer prediction-market data including live odds, order-book depth, match intelligence, and alerts.
  name: Front of Goal API
  slug: front-of-goal-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/frontofgoal-com/agentic-access/frontofgoal-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/frontofgoal-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/frontofgoal-com/rules/frontofgoal-com-rules.yml
  title: ''
  type: Spectral
  url: rules/frontofgoal-com-rules.yml
- group: design
  href: https://artifacts.apis.io/frontofgoal-com/conformance/frontofgoal-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/frontofgoal-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/frontofgoal-com/llms/frontofgoal-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/frontofgoal-com-llms.txt
- group: other
  href: https://artifacts.apis.io/frontofgoal-com/a2a/frontofgoal-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/frontofgoal-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/frontofgoal-com/well-known/frontofgoal-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/frontofgoal-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/frontofgoal-com/hosts/frontofgoal-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/frontofgoal-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/frontofgoal-com/vendors/frontofgoal-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/frontofgoal-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://frontofgoal.com/status/
- group: other
  title: ''
  type: Leadership
  url: https://frontofgoal.com/world-cup/team/usa/
- group: auth
  href: https://artifacts.apis.io/frontofgoal-com/security/frontofgoal-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frontofgoal-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://frontofgoal.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://frontofgoal.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://frontofgoal.com/privacy/
created: '2026-11-08'
description: Front of Goal provides live Polymarket odds for soccer across major leagues worldwide. Users can view real-time prices, order-book depth, and on-chain settlement without needing to sign up. The platform aggregates data from multiple markets, offering a comprehensive view of betting odds and market dynamics for champions league, premier league, MLS, La Liga, and many others.
layout: provider
modified: '2026-11-08'
name: Front of Goal
nav: Providers
network: true
overview: 'Front of Goal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Soccer, Betting, Odds, Cryptocurrency, and Markets.


  The Front of Goal catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Front of Goal API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: frontofgoal-com-rules
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 15.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.53
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 82.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.5
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/frontofgoal-com/frontofgoal-com-2026-12-08T210918.png
security:
- kind: domain-security
  name: Front of Goal Domain Security
  slug: frontofgoal-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: frontofgoal-com
tags:
- Soccer
- Betting
- Odds
- Cryptocurrency
- Markets
website: https://frontofgoal.com/
---
