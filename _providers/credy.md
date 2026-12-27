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
- description: Credy provides an advertising network platform for lenders and publishers, enabling lead generation and loan offers across multiple countries.
  name: Credy API
  slug: credy-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/credy/hosts/credy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/credy-hosts.yml
- group: other
  href: https://artifacts.apis.io/credy/vendors/credy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/credy-vendors.yml
- group: auth
  href: https://artifacts.apis.io/credy/security/credy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/credy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.credy.com
coverage:
  checked: '2026-10-11'
  detail: No OpenAPI or other machine‑readable contract was found at standard locations on api.credy.com.
  evidence:
  - status: 404
    url: https://api.credy.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-11'
description: Credy is a large advertising network operating in the consumer credit market, connecting publishers with lenders across 18 countries and 3 continents. It offers short‑term, payday, instalment and cash loans, serving over 1 million satisfied customers. The company provides a platform for advertisers to generate high‑quality leads and for publishers to monetize finance‑related traffic, with multilingual support and a presence in Spain, Mexico, Colombia, Vietnam, Philippines, Kazakhstan, Poland, Ukraine, Romania and more.
layout: provider
modified: '2026-10-11'
name: Credy
nav: Providers
network: true
overview: Credy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, Finance, Affiliate Network, International, and Loans.
random_paper: 15
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.26
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  previous_composite: 3.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/credy/credy-2026-11-03T125559.png
security:
- kind: domain-security
  name: Credy Domain Security
  slug: credy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: credy
tags:
- Advertising
- Finance
- Affiliate Network
- International
- Loans
website: https://www.credy.com
---
