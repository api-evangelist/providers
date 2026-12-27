---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
artifact_total: 0
common:
- group: other
  href: https://artifacts.apis.io/pure-energies/hosts/pure-energies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pure-energies-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pur-tanken.de/tankstelle/index.php?show=datenschutz
- group: operate
  title: ''
  type: Support
  url: https://www.pur-tanken.de/tankstelle/index.php?show=contact
coverage:
  checked: '2026-11-30'
  detail: No machine‑readable API specification was found on the provider's website or API host.
  evidence:
  - status: 200
    url: https://www.pur-tanken.de/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: Pure Energies GmbH & Co. KG operates a network of fuel stations across Germany, offering a digital platform for customers to locate, price‑compare, and pay for fuel via a mobile app. The company emphasizes sustainability, integrating renewable energy options and transparent pricing. Their services include real‑time station availability, loyalty programs, and API access for partners to retrieve station data, pricing, and transaction processing. Pure Energies aims to simplify refueling while supporting greener mobility solutions.
layout: provider
modified: '2026-11-30'
name: Pure Energies
nav: Providers
network: true
overview: 'Pure Energies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Fuel, Mobility, and Germany.


  Pure Energies'' developer surface includes support and 2 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 13.2
      score: 3.3
      weight: 0.15
    base: 6.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.73
  coverage:
    artifact_dirs: 6
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 35.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 4.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: pure-energies
tags:
- Energy
- Fuel
- Mobility
- Germany
---
