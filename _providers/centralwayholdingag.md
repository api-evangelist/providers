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
  href: https://artifacts.apis.io/centralwayholdingag/hosts/centralwayholdingag-hosts.yml
  title: ''
  type: Hosts
  url: hosts/centralwayholdingag-hosts.yml
- group: other
  href: https://artifacts.apis.io/centralwayholdingag/vendors/centralwayholdingag-vendors.yml
  title: ''
  type: Vendors
  url: vendors/centralwayholdingag-vendors.yml
- group: auth
  href: https://artifacts.apis.io/centralwayholdingag/security/centralwayholdingag-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/centralwayholdingag-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://centralwaygroup.com
coverage:
  checked: '2026-10-07'
  detail: The company website returns a JavaScript shell with no machine‑readable documentation.
  evidence:
  - status: 200
    url: https://centralwaygroup.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-07'
description: Centralwayholdingag is a Swiss holding company listed on the SIX Swiss Exchange. It operates as a diversified investment group with interests in various sectors including real estate, financial services, and industrial holdings. The company provides strategic oversight and capital allocation across its portfolio, aiming to generate sustainable growth and shareholder value.
layout: provider
modified: '2026-10-07'
name: Centralwayholdingag
nav: Providers
network: true
overview: Centralwayholdingag is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Holding, Investment, Swiss, and Finance.
random_paper: 23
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
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 2.7
  provenance: null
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
screenshot: https://apis.io/screenshots/centralwayholdingag/centralwayholdingag-2026-11-03T123651.png
security:
- kind: domain-security
  name: Centralwayholdingag Domain Security
  slug: centralwayholdingag-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: centralwayholdingag
tags:
- Company
- Holding
- Investment
- Swiss
- Finance
website: https://centralwaygroup.com
---
