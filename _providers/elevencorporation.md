---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/elevencorporation/plans/elevencorporation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/elevencorporation-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/elevencorporation/hosts/elevencorporation-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elevencorporation-hosts.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://elevencorporation.co/pricing-packages/
- group: other
  title: ''
  type: Leadership
  url: https://elevencorporation.co/team/
- group: company
  title: ''
  type: Blog
  url: https://elevencorporation.co/blog/
- group: auth
  href: https://artifacts.apis.io/elevencorporation/security/elevencorporation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elevencorporation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://elevencorporation.co/
coverage:
  checked: '2026-12-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing known API hosts.
  evidence:
  - status: 0
    url: https://api.elevencorporation.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: C.I. Eleven Corporation S.A.S. (Elevencorporation) is a Colombian‑based company specializing in the export and trade of precious metals. It emphasizes transparency, traceability, reliability and sustainability across its operations, offering high‑quality metal products and related services while committing to ethical standards and environmental responsibility.
layout: provider
modified: '2026-11-30'
name: Elevencorporation
nav: Providers
network: true
overview: 'Elevencorporation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Metals, Export, Sustainability, and Colombia.


  Elevencorporation''s developer surface includes pricing, engineering blog, and 5 more developer resources.'
plans:
- name: Elevencorporation Plans Pricing
  plan_count: 6
  slug: elevencorporation-plans-pricing
random_paper: 39
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 11.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.85
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - colombia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Elevencorporation Domain Security
  slug: elevencorporation-domain-security
  summary_line: TLSv1.3
slug: elevencorporation
tags:
- Company
- Metals
- Export
- Sustainability
- Colombia
website: https://elevencorporation.co/
---
