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
- description: Developer portal for Trygg-Hansa offering insurance related APIs (no public OpenAPI spec discovered).
  name: Trygg-Hansa API
  slug: trygg-hansa-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/trygg-hansa/hosts/trygg-hansa-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trygg-hansa-hosts.yml
- group: other
  href: https://artifacts.apis.io/trygg-hansa/vendors/trygg-hansa-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trygg-hansa-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.trygghansa.se/
- group: auth
  href: https://artifacts.apis.io/trygg-hansa/security/trygg-hansa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trygg-hansa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trygghansa.se/
coverage:
  checked: '2026-10-15'
  detail: Developer portal https://portal.trygghansa.se/ returns HTML with no OpenAPI or other machine-readable contract.
  evidence:
  - status: 302
    url: https://portal.trygghansa.se/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-14'
description: Trygg-Hansa is a Swedish insurance company offering a wide range of insurance products for individuals and businesses, including car, home, travel, health, and life insurance. The company focuses on providing reliable coverage and customer service, leveraging digital channels for policy management and claims handling. As part of the API Evangelist network, its digital presence includes a public website and customer portals, though detailed API specifications are not publicly documented at this time.
image: https://www.trygghansa.se/siteassets/bilder/sp/hero/other/fronthero_1920x400.jpg
layout: provider
modified: '2026-10-14'
name: Trygg-Hansa
nav: Providers
network: true
overview: Trygg-Hansa is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Sweden, Financial Services, and Insurance Tech.
random_paper: 5
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 16.6
      score: 3.0
      weight: 0.15
    base: 7.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.53
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 5.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trygg-hansa/trygg-hansa-2026-11-03T145134.png
security:
- kind: domain-security
  name: Trygg-Hansa Domain Security
  slug: trygg-hansa-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: trygg-hansa
tags:
- Company
- Insurance
- Sweden
- Financial Services
- Insurance Tech
website: https://trygghansa.se/
---
