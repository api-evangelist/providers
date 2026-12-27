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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/laboriq-co/well-known/laboriq-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/laboriq-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/laboriq-co/hosts/laboriq-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/laboriq-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/laboriq-co/vendors/laboriq-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/laboriq-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://laboriq.co/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://laboriq.co/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/laboriq-co/security/laboriq-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/laboriq-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://laboriq.co/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://laboriq.co/
  reason: no-developer-program
  state: none
created: '2026-11-14'
description: LaborIQ provides real-time compensation analysis software, offering salary benchmarking, pay band management, and market performance insights to help organizations ensure pay equity and make data-driven workforce decisions. Their platform integrates with payroll and HR systems to deliver comprehensive compensation data and analytics.
layout: provider
modified: '2026-11-14'
name: LaborIQ
nav: Providers
network: true
overview: LaborIQ is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Compensation, Human Resources, Data Analytics, Software-as-a-Service, and Workforce.
random_paper: 1
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 18.8
      score: 15.2
      weight: 0.15
    base: 7.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.32
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 7.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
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
screenshot: https://apis.io/screenshots/laboriq-co/laboriq-co-2026-12-08T223800.png
security:
- kind: domain-security
  name: LaborIQ Domain Security
  slug: laboriq-co-domain-security
  summary_line: TLSv1.3 · DMARC
slug: laboriq-co
tags:
- Compensation
- Human Resources
- Data Analytics
- Software-as-a-Service
- Workforce
website: https://laboriq.co/
---
