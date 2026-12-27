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
api_count: 1
apis:
- description: PointCard provides a digital financial platform that enables businesses to issue, manage, and redeem point‑based rewards and loyalty cards.
  name: PointCard API
  slug: pointcard-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/point-digital-finance/hosts/point-digital-finance-hosts.yml
  title: ''
  type: Hosts
  url: hosts/point-digital-finance-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://pointcard.in/registerView
- group: auth
  href: https://artifacts.apis.io/point-digital-finance/security/point-digital-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/point-digital-finance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pointcard.in
coverage:
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found despite public website.
  evidence:
  - status: 404
    url: https://pointcard.in/openapi.json
  - status: 404
    url: https://pointcard.in/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: PointCard provides a digital financial platform that enables businesses to issue, manage, and redeem point‑based rewards and loyalty cards. Their API suite supports creating card programs, handling transactions, querying balances, and integrating with merchant systems. The service focuses on secure, real‑time processing and offers extensive documentation for developers to embed loyalty features into web, mobile, and POS applications. PointCard aims to simplify loyalty management while delivering analytics and customizable reward structures for enterprises across various industries.
layout: provider
modified: '2026-12-17'
name: PointCard
nav: Providers
network: true
overview: 'PointCard is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Loyalty, and Rewards.


  PointCard''s developer surface includes signup flow and 3 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 6.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.32
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PointCard Domain Security
  slug: point-digital-finance-domain-security
  summary_line: TLSv1.3
slug: point-digital-finance
tags:
- Company
- Fintech
- Loyalty
- Rewards
website: https://pointcard.in
---
