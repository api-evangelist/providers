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
- description: HireHint provides an API for ATS and HRIS integrations, documented in the Getting Started guide.
  name: HireHint API
  slug: hirehint-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/hirehint-com/plans/hirehint-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hirehint-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/hirehint-com/hosts/hirehint-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hirehint-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hirehint-com/vendors/hirehint-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hirehint-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hirehint.com/terms
- group: operate
  title: ''
  type: Support
  url: https://hirehint.com/help
- group: auth
  title: ''
  type: Security
  url: https://hirehint.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hirehint.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://hirehint.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://hirehint.com/resources/guides/ats-migration
- group: start
  title: ''
  type: GettingStarted
  url: https://hirehint.com/ar/help/articles/onboarding
- group: auth
  href: https://artifacts.apis.io/hirehint-com/security/hirehint-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hirehint-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hirehint.com/
coverage:
  checked: '2026-11-11'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on hirehint.com, api.hirehint.com, or app.hirehint.com.
  evidence:
  - status: 404
    url: https://api.hirehint.com/openapi.json
  - status: 404
    url: https://app.hirehint.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: HireHint ATS & HRIS is an applicant tracking system and human resources information system for employers, operated by hirehint LLC. Its web platform connects recruiting and HR workflows, offering applicant tracking, employee records, onboarding, and time‑off management. Founded in 2024, HireHint serves businesses seeking integrated HR solutions.
image: https://hirehint.com/entity261019/marketing/brand/hirehint-en.png
layout: provider
modified: '2026-11-11'
name: HireHint
nav: Providers
network: true
overview: 'HireHint is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Human Resources, Applicant Tracking, HRIS, Recruiting, and Software-as-a-Service.


  HireHint''s developer surface includes support, pricing, documentation, getting-started guide, and 8 more developer resources.'
plans:
- name: HireHint Plans Pricing
  plan_count: 3
  slug: hirehint-com-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 18.8
      score: 15.2
      weight: 0.15
    base: 22.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.75
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 21.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hirehint-com/hirehint-com-2026-12-08T214736.png
security:
- kind: domain-security
  name: HireHint Domain Security
  slug: hirehint-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hirehint-com
tags:
- Human Resources
- Applicant Tracking
- HRIS
- Recruiting
- Software-as-a-Service
website: https://hirehint.com/
---
