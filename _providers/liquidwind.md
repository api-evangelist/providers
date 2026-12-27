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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/liquidwind/llms/liquidwind-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liquidwind-llms.txt
- group: agent
  href: https://artifacts.apis.io/liquidwind/well-known/liquidwind-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/liquidwind-well-known.yml
- group: other
  href: https://artifacts.apis.io/liquidwind/hosts/liquidwind-hosts.yml
  title: ''
  type: Hosts
  url: hosts/liquidwind-hosts.yml
- group: other
  href: https://artifacts.apis.io/liquidwind/vendors/liquidwind-vendors.yml
  title: ''
  type: Vendors
  url: vendors/liquidwind-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.liquidwind.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.liquidwind.com/news
- group: company
  title: ''
  type: Blog
  url: https://www.liquidwind.com/blog
- group: auth
  href: https://artifacts.apis.io/liquidwind/security/liquidwind-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liquidwind-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.liquidwind.com
coverage:
  checked: '2026-12-06'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found on api.liquidwind.com despite probing common spec endpoints.
  evidence:
  - status: 0
    url: https://api.liquidwind.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Liquidwind, operating as Liquid Wind, is a leading developer of eFuel facilities that convert green hydrogen and biogenic CO₂ into eMethanol, providing fossil‑free fuel for hard‑to‑abate sectors. Based in Sweden with projects in Finland, the company aims to have over ten projects operational by 2030, focusing on technologies such as electrolysis, carbon capture, and methanol synthesis. Their mission is to reduce global dependency on fossil fuels through sustainable energy solutions.
image: https://www.liquidwind.com/hubfs/eFuel%20Facilities/LiquidWind_eFuel+Facility-1.jpg
layout: provider
modified: '2026-12-05'
name: Liquidwind
nav: Providers
network: true
overview: 'Liquidwind is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, E Fuel, Sustainability, and Sweden.


  Liquidwind''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 13.2
      score: 5.0
      weight: 0.15
    base: 8.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.72
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 67.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/liquidwind/liquidwind-2026-12-08T224912.png
security:
- kind: domain-security
  name: Liquidwind Domain Security
  slug: liquidwind-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: liquidwind
tags:
- Company
- Energy
- E Fuel
- Sustainability
- Sweden
website: https://www.liquidwind.com
---
