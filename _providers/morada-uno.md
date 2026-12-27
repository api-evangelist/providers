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
  href: https://artifacts.apis.io/morada-uno/hosts/morada-uno-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/morada-uno-hosts.yml
- group: other
  href: https://artifacts.apis.io/morada-uno/vendors/morada-uno-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/morada-uno-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.moradauno.com.mx/terminos-y-condiciones
- group: company
  title: ''
  type: Blog
  url: https://www.moradauno.com.mx/blog
- group: auth
  href: https://artifacts.apis.io/morada-uno/security/morada-uno-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/morada-uno-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.moradauno.com.mx
coverage:
  checked: '2026-12-22'
  detail: No public API documentation or machine-readable spec found; OpenAPI endpoints returned 404.
  evidence:
  - status: 404
    url: https://www.moradauno.com.mx/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-22'
description: Morada Uno provides a platform that protects property owners and renters through comprehensive investigations, flexible contracts, punctual rent payments, and unlimited legal advisory. The service aims to secure real estate assets, streamline rental processes, and offer robust legal support, ensuring peace of mind for both landlords and tenants across Mexico.
layout: provider
modified: '2026-12-22'
name: Morada Uno
nav: Providers
network: true
overview: 'Morada Uno is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Property Management, Rental Platform, and Legal Tech.


  Morada Uno''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 6.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.08
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Morada Uno Domain Security
  slug: morada-uno-domain-security
  summary_line: TLSv1.3 · HSTS
slug: morada-uno
tags:
- Company
- Real Estate
- Property Management
- Rental Platform
- Legal Tech
- Mexico
website: http://www.moradauno.com.mx
---
