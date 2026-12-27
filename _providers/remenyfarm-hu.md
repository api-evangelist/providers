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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/remenyfarm-hu/llms/remenyfarm-hu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/remenyfarm-hu-llms.txt
- group: agent
  href: https://artifacts.apis.io/remenyfarm-hu/well-known/remenyfarm-hu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/remenyfarm-hu-well-known.yml
- group: other
  href: https://artifacts.apis.io/remenyfarm-hu/hosts/remenyfarm-hu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/remenyfarm-hu-hosts.yml
- group: other
  href: https://artifacts.apis.io/remenyfarm-hu/vendors/remenyfarm-hu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/remenyfarm-hu-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.remenyfarm.hu/blog/
- group: auth
  href: https://artifacts.apis.io/remenyfarm-hu/security/remenyfarm-hu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remenyfarm-hu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://remenyfarm.hu/
coverage:
  checked: '2026-11-23'
  detail: No machine‑readable API specification was found on the provider’s website or documented hosts.
  evidence:
  - status: 200
    url: https://www.remenyfarm.hu/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Remény Farm is a regenerative farm in Hungary offering bio eggs and free-range chicken meat. Founded in 2019, it practices holistic grazing inspired by Allan Savory, aiming to heal soil, increase biodiversity, and provide sustainable food. The farm sells products directly to consumers and runs educational programs, research, and collaborations with mentors and ecological boards.
image: https://www.remenyfarm.hu/brand/hero-optimized-70-1.webp
layout: provider
modified: '2026-11-22'
name: Remény Farm
nav: Providers
network: true
overview: 'Remény Farm is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, Regenerative, Bio Food, Hungary, and Sustainable.


  Remény Farm''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.07
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - hungary
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Remény Farm Domain Security
  slug: remenyfarm-hu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: remenyfarm-hu
tags:
- Agriculture
- Regenerative
- Bio Food
- Hungary
- Sustainable
website: https://remenyfarm.hu/
---
