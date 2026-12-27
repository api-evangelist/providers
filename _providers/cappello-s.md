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
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/cappello-s/well-known/cappello-s-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cappello-s-well-known.yml
- group: other
  href: https://artifacts.apis.io/cappello-s/hosts/cappello-s-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cappello-s-hosts.yml
- group: other
  href: https://artifacts.apis.io/cappello-s/vendors/cappello-s-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cappello-s-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cappello-s/security/cappello-s-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cappello-s-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nasdaqprivatemarket.com/
- group: company
  title: ''
  type: Website
  url: https://cappellos.com
coverage:
  checked: '2026-10-07'
  detail: Cappello's provides a consumer retail website with no public developer program or API.
  evidence:
  - status: 200
    url: https://cappellos.com
  reason: no-developer-program
  state: none
created: '2026-10-06'
description: Cappello's is a gluten‑free frozen foods company offering pizza, biscuits, pasta, breads, and cookie dough. Based in the United States, it sells its products through major retailers like Whole Foods and Sprouts, and provides an online store for direct consumer purchases. The brand emphasizes clean, allergen‑friendly ingredients and aims to bring magical, convenient meals to gluten‑free consumers worldwide.
layout: provider
modified: '2026-10-06'
name: Cappello's
nav: Providers
network: true
overview: Cappello's is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food, Gluten-Free, Frozen, and Retail.
random_paper: 8
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.69
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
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
      reason: venue_as_website
  previous_composite: 2.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cappello-s/cappello-s-2026-11-03T123215.png
security:
- kind: domain-security
  name: Cappello's Domain Security
  slug: cappello-s-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cappello-s
tags:
- Company
- Food
- Gluten-Free
- Frozen
- Retail
website: https://www.nasdaqprivatemarket.com/
---
