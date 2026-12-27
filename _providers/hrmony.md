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
  type: Website
  url: https://hrmony.de/
- group: other
  title: ''
  type: Embedded
  url: https://www.hrmony.de/de/embedded
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hrmony.de/preise
- group: company
  title: ''
  type: Blog
  url: https://www.hrmony.de/blog
- group: operate
  title: ''
  type: Support
  url: https://hrmony.zendesk.com/hc/de
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hrmony.de/datenschutz
- group: start
  title: ''
  type: Login
  url: https://app.hrmony.de/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hrmony
- group: agent
  href: https://artifacts.apis.io/hrmony/llms/hrmony-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hrmony-llms.txt
- group: auth
  href: https://artifacts.apis.io/hrmony/security/hrmony-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hrmony-domain-security.yml
- group: other
  href: https://artifacts.apis.io/hrmony/privacy/hrmony-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hrmony-privacy-policy.yml
created: '2026-07-17'
description: Hrmony is a Berlin-based employee-benefits platform that lets German employers offer modern, tax-advantaged perks to their staff — meal allowances (Essenszuschuss), the 50 euro monthly non-cash benefit (Sachbezug) and benefit card, mobility and public-transit budgets, health and recreation benefits, internet-cost subsidies and digital gifts — all managed through an admin portal and employee app with built-in payroll and tax compliance. Its Hrmony Embedded product exposes this benefits infrastructure as a white-label RESTful API so software platforms and SaaS providers can integrate multiple benefit modules without building the tax-compliance, operations or regulatory layer in-house. Hrmony is backed by Techstars. This API Evangelist profile was enriched from the company's public web surface; no public developer documentation or OpenAPI is currently published (Embedded onboarding is partner-gated).
image: https://cdn.prod.website-files.com/6092b41cde24456da25874a9/654b801b795cf897285a6503_hrmony-benefits.png
layout: provider
modified: '2026-07-19'
name: Hrmony
nav: Providers
network: true
overview: 'Hrmony is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, Employee Benefits, Payroll, and Compensation.


  Hrmony''s developer surface includes pricing, engineering blog, support, and 8 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.94
      facet: regulatory
      mean: 18.8
      score: 5.9
      weight: 0.15
    base: 13.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.01
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 12.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hrmony/hrmony-2026-07-25T221545.png
security:
- kind: domain-security
  name: Hrmony Domain Security
  slug: hrmony-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hrmony
tags:
- Company
- Human Resources
- Employee Benefits
- Payroll
- Compensation
- Fintech
- Embedded Finance
- Germany
website: https://hrmony.de/
---
