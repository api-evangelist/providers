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
- group: other
  href: https://artifacts.apis.io/westfalenwind/hosts/westfalenwind-hosts.yml
  title: ''
  type: Hosts
  url: hosts/westfalenwind-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.westfalenwind.de/news/dennis-hartramph-ist-einer-der-besten-azubis-in-owl/
- group: other
  title: ''
  type: Leadership
  url: https://www.westfalenwind.de/ueber-uns/team/
- group: auth
  href: https://artifacts.apis.io/westfalenwind/security/westfalenwind-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/westfalenwind-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.westfalenwind.de/
- group: docs
  title: ''
  type: Documentation
  url: https://www.westfalenwind.de/impressum
- group: operate
  title: ''
  type: Support
  url: https://www.westfalenwind.de/kontakt
coverage:
  checked: '2026-10-28'
  detail: The company website provides no API documentation or developer portal.
  evidence:
  - status: 200
    url: https://www.westfalenwind.de/
  reason: no-developer-program
  state: none
created: '2026-10-28'
description: WestfalenWIND is a German renewable energy company specializing in wind power generation and related services. It offers electricity tariffs, green energy solutions, and comprehensive information on wind farm planning, operation, and repowering. The website provides detailed sections on photovoltaics, e-mobility, building technology, and green IT, reflecting a broad commitment to sustainable energy and customer-focused offerings across Germany.
layout: provider
modified: '2026-10-28'
name: WestfalenWIND
nav: Providers
network: true
overview: 'WestfalenWIND is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Renewable Energy, Wind Power, Germany, and Sustainable.


  WestfalenWIND''s developer surface includes documentation, support, and 5 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 7.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.93
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 14.0
    discoverability: 48.2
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
  previous_composite: 5.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/westfalenwind/westfalenwind-2026-11-03T150136.png
security:
- kind: domain-security
  name: WestfalenWIND Domain Security
  slug: westfalenwind-domain-security
  summary_line: TLSv1.3 · DMARC
slug: westfalenwind
tags:
- Company
- Renewable Energy
- Wind Power
- Germany
- Sustainable
website: https://www.westfalenwind.de/
---
