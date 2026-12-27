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
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: User help and documentation for Albert personal finance platform covering account setup, budgeting, cash, investing, and support topics.
  name: Albert Help Center
  slug: albert-help-center
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/albert-com/well-known/albert-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/albert-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/albert-com/hosts/albert-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/albert-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/albert-com/vendors/albert-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/albert-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.albert.com/hc/en-us
- group: docs
  title: ''
  type: Documentation
  url: https://help.albert.com/
- group: auth
  href: https://artifacts.apis.io/albert-com/security/albert-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/albert-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://albert.com
coverage:
  detail: Help center pages are rendered via JavaScript and provide no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://help.albert.com/hc/en-us/categories/115000260414-The-basics
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-08'
description: Albert is a personal financial assistant platform that helps users budget, save, invest, and shop smarter. It offers AI-driven insights, automated savings, and personalized recommendations, serving over 10 million users worldwide. The service integrates with banks, credit cards, and other financial accounts to provide real-time financial health monitoring and goal tracking. Albert aims to simplify money management and improve financial wellbeing for individuals.
image: https://albert.com/_next_public/assets/meta-card.png
layout: provider
modified: '2026-12-08'
name: Albert
nav: Providers
network: true
overview: 'Albert is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Personal Finance, Budgeting, Savings, and Investment.


  Albert''s developer surface includes support, documentation, and 5 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 8.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.58
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 7.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Albert Domain Security
  slug: albert-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: albert-com
tags:
- Finance
- Personal Finance
- Budgeting
- Savings
- Investment
website: https://albert.com
---
