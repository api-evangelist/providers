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
- description: Provides election data access as described in the documentation. No public machine-readable contract found.
  name: GERDA API
  slug: gerda-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/german-elections-com/hosts/german-elections-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/german-elections-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/german-elections-com/vendors/german-elections-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/german-elections-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/german-elections-com/packages/german-elections-com-packages.yml
  title: ''
  type: SDKs
  url: packages/german-elections-com-packages.yml
- group: build
  href: https://artifacts.apis.io/german-elections-com/packages/german-elections-com-packages.yml
  title: ''
  type: Packages
  url: packages/german-elections-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/german-elections-com/security/german-elections-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/german-elections-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://german-elections.com/
created: '2026-11-09'
description: GERDA (German Election Database) provides comprehensive election results for Germany at local, state, federal, European, mayoral, Landrat, and county levels, including constituency-level data and subnational public opinion estimates using MRP. The platform offers downloadable datasets, interactive maps, and documentation for researchers and analysts. It is maintained by Hanno Hilbig, Vincent Heddesheimer, Florian Sichart, and Andreas Wiedemann.
image: https://german-elections.com/assets/images/map_elec_fed_combined.jpg
layout: provider
modified: '2026-11-09'
name: 'GERDA: German Election Database'
nav: Providers
network: true
overview: 'GERDA: German Election Database is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Elections, Germany, Data, and Open Data.'
random_paper: 9
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.83
      facet: regulatory
      mean: 13.3
      score: 1.1
      weight: 0.15
    base: 7.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.28
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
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
  previous_composite: 5.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/german-elections-com/german-elections-com-2026-12-08T211854.png
security:
- kind: domain-security
  name: 'GERDA: German Election Database Domain Security'
  slug: german-elections-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: german-elections-com
tags:
- Company
- Elections
- Germany
- Data
- Open Data
website: https://german-elections.com/
---
