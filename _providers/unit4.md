---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
    auth_clarity: bearer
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-12'
api_count: 2
apis:
- description: Comprehensive REST API for Unit4 ERPx cloud ERP platform covering time and expenses, personnel, payroll, procurement, project management, customers and sales, inventory management, planning, commitmen
  name: Unit4 ERPx REST API
  slug: unit4-erpx-rest-api
- description: REST API for the Unit4 Access Point PEPPOL service enabling organizations to send and receive electronic business documents (invoices, orders) over the PEPPOL network. Uses Basic Authentication over H
  name: Unit4 Access Point REST API
  slug: unit4-access-point-rest-api
artifact_total: 7
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.unit4.com/rss.xml
- group: auth
  href: https://artifacts.apis.io/unit4/security/unit4-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/unit4-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/unit4/security/unit4-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unit4-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.unit4.com/
- group: docs
  title: ''
  type: Documentation
  url: https://develop.unit4rd.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Unit4
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/unit4
- group: company
  title: ''
  type: Blog
  url: https://www.unit4.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.unit4.com/contact-us
- group: operate
  title: ''
  type: StatusPage
  url: https://statusgator.com/services/df/unit4-erp
- group: other
  title: ''
  type: X
  url: https://twitter.com/unit4global
- group: commercial
  href: https://artifacts.apis.io/unit4/plans/unit4-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unit4-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/unit4/rate-limits/unit4-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/unit4-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/unit4/finops/unit4-finops.yml
  title: ''
  type: FinOps
  url: finops/unit4-finops.yml
created: '2026-06-13'
description: Unit4 provides cloud ERP software for service-centric organizations including professional services, public sector, education, and non-profits. Their REST APIs cover financials, HR, payroll, project management, procurement, inventory, and business planning through the ERPx platform, plus PEPPOL-based electronic document exchange via Unit4 Access Point.
finops:
- has_sources: false
  method: generated
  name: Unit4 Finops
  primary_unit: ''
  service_category: ''
  slug: unit4-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/unit4.png
layout: provider
modified: '2026-10-06'
name: Unit4
nav: Providers
network: true
overview: 'Unit4 is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include ERP, Cloud ERP, Finance, Human Resources, and Payroll.


  Unit4''s developer surface includes documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Unit4 Plans Pricing
  plan_count: 2
  slug: unit4-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Unit4 Rate Limits
  slug: unit4-rate-limits
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 18.8
      score: 17.6
      weight: 0.15
    base: 20.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.31
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 66.1
    operational_transparency: 42.9
  previous_composite: 20.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 17.6
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/unit4/unit4-2026-06-20T200042.png
security:
- kind: domain-security
  name: Unit4 Domain Security
  slug: unit4-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Unit4 Vulnerability Disclosure
  slug: unit4-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: unit4
tags:
- ERP
- Cloud ERP
- Finance
- Human Resources
- Payroll
- Project Management
- Procurement
- Inventory
- Business Planning
- Peppol
- E-Invoicing
- Service Organizations
- Public Sector
website: https://www.unit4.com/
---
