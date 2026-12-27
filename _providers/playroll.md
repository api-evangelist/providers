---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.7
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Partner/enterprise integration surface for Playroll's Employer of Record product - hire, onboard, and manage full-time employees in 180+ countries through Playroll's owned entities without your busine
  name: Playroll EOR API
  slug: playroll-eor-api
- description: Onboard, contract, and pay international contractors compliantly in 180+ regions. Modeled as part of Playroll's partner integration surface for contractor lifecycle and payments; not a publicly docume
  name: Playroll Contractor Management API
  slug: playroll-contractor-management-api
- description: Run and consolidate global payroll across entities and countries, with statutory calculations and local pay runs. Surfaced to partners for payroll data sync and reporting via Playroll's Open API; endp
  name: Playroll Global Payroll API
  slug: playroll-global-payroll-api
- description: Bi-directional workforce/employee data sync surface behind Playroll's Open API and native HRIS connectors (HiBob, BambooHR), keeping employee records, org data, and documents aligned across an integra
  name: Playroll Workforce Data API
  slug: playroll-workforce-data-api
- description: The gated developer entry point for ATS, HRIS, accounting, and workforce platforms that want to embed Playroll (integrate, co-sell, reseller/ white-label). Partners receive sandbox access and document
  name: Playroll Partner Integration API
  slug: playroll-partner-integration-api
artifact_total: 10
collections:
- collection_type: open
  name: Playroll Partner API (Modeled Scaffold)
  slug: open-playroll
common:
- group: auth
  href: https://artifacts.apis.io/playroll/security/playroll-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/playroll-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/playroll
- group: company
  title: ''
  type: Website
  url: https://www.playroll.com
- group: docs
  title: ''
  type: Documentation
  url: https://playroll.com/integrations
- group: company
  title: ''
  type: Partners
  url: https://www.playroll.com/partners
- group: commercial
  href: https://artifacts.apis.io/playroll/plans/playroll-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/playroll-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/playroll/rate-limits/playroll-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/playroll-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/playroll/finops/playroll-finops.yml
  title: ''
  type: FinOps
  url: finops/playroll-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.playroll.com/blog
created: '2026-07-01'
description: Playroll is a global HR platform providing Employer of Record (EOR), contractor management, and global payroll across 180+ countries. It runs local payroll, statutory benefits, and compliance for distributed teams, and offers a partner/enterprise integration surface - native HRIS connectors (HiBob, BambooHR), an "Open API" for bi-directional HR data sync, and custom/embedded integration builds. The developer API is partner- and enterprise-gated; sandbox access and documentation are provided to integration partners rather than published on a public developer portal.
finops:
- has_sources: true
  method: generated
  name: Playroll Finops
  primary_unit: ''
  service_category: Business Application Services
  slug: playroll-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/playroll.png
layout: provider
modified: '2026-07-01'
name: Playroll
nav: Providers
network: true
overview: 'Playroll is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Human Resources, Employer of Record, Global Payroll, Contractor Management, and Global Employment.


  Playroll''s developer surface includes documentation, engineering blog, and 7 more developer resources.'
plans:
- name: Playroll Plans Pricing
  plan_count: 4
  slug: playroll-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 2
  name: Playroll Rate Limits
  slug: playroll-rate-limits
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.49
      facet: regulatory
      mean: 18.8
      score: 2.2
      weight: 0.15
    base: 10.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.98
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 62.5
    operational_transparency: 4.8
  previous_composite: 8.0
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
screenshot: https://apis.io/screenshots/playroll/playroll-2026-09-02T151505.png
security:
- kind: domain-security
  name: Playroll Domain Security
  slug: playroll-domain-security
  summary_line: TLSv1.3 · DMARC
slug: playroll
tags:
- Human Resources
- Employer of Record
- Global Payroll
- Contractor Management
- Global Employment
- HRIS
- Compliance
- Payroll
website: https://www.playroll.com
---
