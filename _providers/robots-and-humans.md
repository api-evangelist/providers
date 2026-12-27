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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/robots-and-humans/security/robots-and-humans-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/robots-and-humans-domain-security.yml
coverage:
  checked: '2026-11-30'
  detail: The website provides only consulting services and no developer documentation or API.
  evidence:
  - status: 200
    url: https://www.robotsandhumans.com
  reason: no-developer-program
  state: none
created: '2026-11-30'
description: Robots And Humans is a growth consultancy that helps mid-sized businesses unlock high-quality, sustainable growth. By combining strategic thinking with hands‑on delivery, they transform how organisations operate across strategy, marketing, product, systems and culture. Their services focus on scaling revenue, improving operational efficiency, and fostering innovation within companies seeking lasting impact.
image: http://static1.squarespace.com/static/692e111da626927b95584137/t/6a6b373f2fb1f840ec72c035/1785411391288/R%26H_LOGO_BLACK_RGB+%281%29.png?format=1500w
layout: provider
modified: '2026-11-30'
name: Robots And Humans
nav: Providers
network: true
overview: Robots And Humans is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Growth, Consulting, Strategy, and Marketing.
random_paper: 34
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 15.1
      score: 4.2
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.19
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Robots And Humans Domain Security
  slug: robots-and-humans-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: robots-and-humans
tags:
- Company
- Growth
- Consulting
- Strategy
- Marketing
- Product
---
