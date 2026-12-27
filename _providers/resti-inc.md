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
  url: https://resti.cloud/blog/
- group: company
  title: ''
  type: Website
  url: https://resti.cloud
- group: start
  title: ''
  type: Login
  url: https://my.resti.cloud
- group: auth
  href: https://artifacts.apis.io/resti-inc/security/resti-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resti-inc-domain-security.yml
created: '2026-07-17'
description: Resti Inc. (resti.cloud) is a cloud-based restaurant management platform used by restaurant chains, primarily across Kazakhstan and Central Asia. It automates HR and payroll (salary calculation from actual hours worked), operational checklists and standards with photo verification, review and reputation management aggregating 2GIS and Yandex Maps, a mobile learning management system (LMS) for staff onboarding and training, and AI-assisted invoice processing and reconciliation. Resti integrates with restaurant POS and back-office systems including iiko, r_keeper, Paloma 365, Poster, and 1C Retail, and is a portfolio company of 500 Global. As of this pass it publishes no public developer API, SDKs, OpenAPI, or developer documentation; the customer login portal is at my.resti.cloud.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/resti-inc.png
layout: provider
modified: '2026-10-06'
name: Resti
nav: Providers
network: true
overview: 'Resti is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant Management, Hospitality, Human Resources, and Payroll.


  Resti''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.49
      facet: regulatory
      mean: 18.8
      score: 2.2
      weight: 0.15
    base: 8.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.63
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - kazakhstan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 5.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/resti-inc/resti-inc-2026-09-02T153632.png
security:
- kind: domain-security
  name: Resti Domain Security
  slug: resti-inc-domain-security
  summary_line: TLSv1.3 · HSTS
slug: resti-inc
tags:
- Company
- Restaurant Management
- Hospitality
- Human Resources
- Payroll
- Software-as-a-Service
- Point-of-Sale
- Reputation Management
- Kazakhstan
website: https://resti.cloud
---
