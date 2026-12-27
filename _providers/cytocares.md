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
  href: https://artifacts.apis.io/cytocares/hosts/cytocares-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cytocares-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://www.cytocares.com/en
- group: docs
  title: ''
  type: Documentation
  url: https://www.cytocares.com/en/about/about.html
- group: start
  title: ''
  type: GettingStarted
  url: https://www.cytocares.com/en/goods/pipeline.html
coverage:
  checked: '2026-10-22'
  detail: The provider's documentation pages are HTML only and no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract was found.
  evidence:
  - status: 200
    url: https://www.cytocares.com/en/about/about.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-21'
description: CytoCares (Shanghai) Inc. is a global immune‑oncology focused biotech company dedicated to the research and development of first‑in‑class therapeutics for cancer treatment. The company has developed proprietary multi‑specific antibody platforms including TriTE™, CCNK™ and CCMφ™ and aims to innovate therapies that modulate immune cells to fight cancer across hematologic and solid tumors.
layout: provider
modified: '2026-10-21'
name: Cytocares
nav: Providers
network: true
overview: 'Cytocares is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Immuno-Oncology, Antibody Engineering, Therapeutics, and China.


  Cytocares'' developer surface includes documentation, getting-started guide, and 2 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 7.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.46
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 16.3
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 5.5
  provenance: null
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
screenshot: https://apis.io/screenshots/cytocares/cytocares-2026-11-03T130000.png
slug: cytocares
tags:
- Biotechnology
- Immuno-Oncology
- Antibody Engineering
- Therapeutics
- China
website: https://www.cytocares.com/en
---
