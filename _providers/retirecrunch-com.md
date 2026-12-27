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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
  score: 4.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/retirecrunch-com/llms/retirecrunch-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/retirecrunch-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/retirecrunch-com/well-known/retirecrunch-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/retirecrunch-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/retirecrunch-com/hosts/retirecrunch-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/retirecrunch-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://retirecrunch.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://retirecrunch.com/en/privacy
- group: company
  title: ''
  type: Blog
  url: https://retirecrunch.com/en/blog
- group: auth
  href: https://artifacts.apis.io/retirecrunch-com/security/retirecrunch-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/retirecrunch-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://retirecrunch.com/
coverage:
  checked: '2026-11-23'
  detail: RetireCrunch provides a retirement calculator website with no public API surface.
  evidence:
  - status: 0
    url: https://api.retirecrunch.com
  reason: not-a-software-company
  state: none
created: '2026-11-23'
description: RetireCrunch offers free, web‑based retirement planning tools that run Monte Carlo simulations to stress‑test retirement scenarios. It provides calculators for FIRE numbers, wealth plans, Coast FIRE, and Swiss Pillar 3a, as well as a multi‑currency portfolio rebalancer. The service supports U.S. retirement accounts and Swiss pension systems and requires no email, account, or advisor interaction.
image: https://retirecrunch.com/og-image-v2.png
layout: provider
modified: '2026-11-23'
name: RetireCrunch
nav: Providers
network: true
overview: 'RetireCrunch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Retirement Calculator, Monte Carlo Simulation, Wealth Planning, Financial Independence, and Portfolio Rebalancer.


  RetireCrunch''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.65
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RetireCrunch Domain Security
  slug: retirecrunch-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: retirecrunch-com
tags:
- Retirement Calculator
- Monte Carlo Simulation
- Wealth Planning
- Financial Independence
- Portfolio Rebalancer
- Swiss Pensions
- US Retirement
website: https://retirecrunch.com/
---
