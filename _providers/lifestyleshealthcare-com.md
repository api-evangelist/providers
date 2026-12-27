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
  href: https://artifacts.apis.io/lifestyleshealthcare-com/hosts/lifestyleshealthcare-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lifestyleshealthcare-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lifestyleshealthcare-com/vendors/lifestyleshealthcare-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lifestyleshealthcare-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lifestylesglobal.com/terms
- group: company
  title: ''
  type: Newsroom
  url: https://www.lifestylesglobal.com/Home/news
- group: auth
  href: https://artifacts.apis.io/lifestyleshealthcare-com/security/lifestyleshealthcare-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lifestyleshealthcare-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lifestylesglobal.com
- group: commercial
  href: https://artifacts.apis.io/lifestyleshealthcare-com/terms/lifestyleshealthcare-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lifestyleshealthcare-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lifestyleshealthcare-com/eligibility/lifestyleshealthcare-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lifestyleshealthcare-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/lifestyleshealthcare-com/data-license/lifestyleshealthcare-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lifestyleshealthcare-com-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.lifestylesglobal.com
  reason: no-developer-program
  state: none
created: '2026-10-22'
description: LifeStyles Healthcare is a health technology company focused on providing integrated digital health solutions, including telemedicine platforms, patient engagement tools, and data analytics services. The company aims to improve healthcare accessibility and outcomes through innovative software and services for providers and patients alike. It is backed by Hillhouse and part of a broader portfolio of health-focused ventures.
layout: provider
modified: '2026-10-22'
name: LifeStyles Healthcare
nav: Providers
network: true
overview: LifeStyles Healthcare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health Tech, Telehealth, Patient Engagement, Data Analytics, and Digital Health.
random_paper: 17
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 8.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.81
  coverage:
    artifact_dirs: 10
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
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lifestyleshealthcare-com/lifestyleshealthcare-com-2026-11-03T134853.png
security:
- kind: domain-security
  name: LifeStyles Healthcare Domain Security
  slug: lifestyleshealthcare-com-domain-security
  summary_line: TLSv1.3
slug: lifestyleshealthcare-com
tags:
- Health Tech
- Telehealth
- Patient Engagement
- Data Analytics
- Digital Health
- Company
website: https://www.lifestylesglobal.com
---
