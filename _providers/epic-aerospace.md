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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/epic-aerospace/plans/epic-aerospace-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/epic-aerospace-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/epic-aerospace/hosts/epic-aerospace-hosts.yml
  title: ''
  type: Hosts
  url: hosts/epic-aerospace-hosts.yml
- group: other
  href: https://artifacts.apis.io/epic-aerospace/vendors/epic-aerospace-vendors.yml
  title: ''
  type: Vendors
  url: vendors/epic-aerospace-vendors.yml
- group: auth
  href: https://artifacts.apis.io/epic-aerospace/security/epic-aerospace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epic-aerospace-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://epic-aerospace.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/epic-aerospace/
- group: other
  title: ''
  type: X
  url: https://twitter.com/epicaerospace
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UC7A_4ROQ0QngOgEW7SK7jhg
coverage:
  checked: '2026-12-15'
  detail: Epic Aerospace's site (epic-aerospace.com) links only capabilities, CHIMERA LEO 1, mission and spacecraft pages plus social profiles; no developer portal, API reference or contract exists, /openapi.json and /docs return 404, and no GitHub org (epic-aerospace / epicaerospace) exists.
  evidence:
  - status: 200
    url: https://epic-aerospace.com/
  - status: 404
    url: https://epic-aerospace.com/openapi.json
  - status: 404
    url: https://epic-aerospace.com/docs
  reason: no-developer-program
  state: none
created: '2026-12-15'
description: Epic Aerospace is a Y Combinator-backed space transportation company building a line of orbit transfer vehicles (OTVs), or space tugs, that move satellites between orbits after common rideshare launches, from LEO to GEO and beyond. Its first space tug, CHIMERA LEO 1, launched on the SpaceX Transporter 6 mission. The company also offers end-to-end mission support from satellite design to in-space operation. No public developer API or documentation is published on its website.
image: https://cdn.sanity.io/images/f2tmcetv/production/ffd96ebd12a8cfca70ab1716bc490bd8676ddf6e-478x40.png
layout: provider
modified: '2026-12-15'
name: Epic Aerospace
nav: Providers
network: true
overview: 'Epic Aerospace is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aerospace, Space, Satellite, and Orbit Transfer Vehicles.


  Epic Aerospace''s developer surface includes YouTube channel and 7 more developer resources.'
plans:
- name: Epic Aerospace Plans Pricing
  plan_count: 4
  slug: epic-aerospace-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Epic Aerospace Rate Limits
  slug: epic-aerospace-rate-limits
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 9.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.08
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.9
  facets:
    access_clarity: 25.5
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
  previous_composite: 7.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Epic Aerospace Domain Security
  slug: epic-aerospace-domain-security
  summary_line: TLSv1.3 · HSTS
slug: epic-aerospace
tags:
- Company
- Aerospace
- Space
- Satellite
- Orbit Transfer Vehicles
- In-Space Transportation
website: https://epic-aerospace.com/
---
