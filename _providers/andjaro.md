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
- group: company
  title: ''
  type: Blog
  url: https://www.andjaro.com/ressources/blog
- group: auth
  href: https://artifacts.apis.io/andjaro/security/andjaro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/andjaro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.andjaro.com/
created: '2026-07-17'
description: Andjaro is a French SaaS platform for replacement management and workforce flexibility, helping organizations handle short-notice absences, staff shortages, and operational continuity across the private and public sectors. The product gives HR and operations teams real-time visibility of available personnel across an employment ecosystem, matches available workers (CDI/CDD employees, freelancers, and temps) to urgent replacement needs, and automates the administrative workflow by integrating with payroll, ERP, planning, and HRIS systems. It serves facility management, healthcare and social services, the public sector, retail, collective catering, and transport and logistics. Added to the API Evangelist network as a portfolio company of balderton-capital; no public API, developer portal, or SDK was found during enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/andjaro.png
layout: provider
modified: '2026-10-06'
name: andjaro
nav: Providers
network: true
overview: 'andjaro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, Workforce Management, Staffing, and Software-as-a-Service.


  andjaro''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.16
      facet: regulatory
      mean: 18.8
      score: 4.4
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.12
  coverage:
    artifact_dirs: 6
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/andjaro/andjaro-2026-07-25T200225.png
security:
- kind: domain-security
  name: andjaro Domain Security
  slug: andjaro-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: andjaro
tags:
- Company
- Human Resources
- Workforce Management
- Staffing
- Software-as-a-Service
- HRIS
- Employee Scheduling
- Scheduling
website: https://www.andjaro.com/
---
