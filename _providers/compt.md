---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
- group: auth
  href: https://artifacts.apis.io/compt/security/compt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/compt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://compt.io
- group: company
  title: ''
  type: Blog
  url: https://compt.io/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://compt.io/compt-privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://app.compt.io/accounts/login/
- group: operate
  title: ''
  type: Support
  url: https://compt.io/how-it-works/faq/
- group: other
  href: https://artifacts.apis.io/compt/privacy/compt-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/compt-privacy-policy.yml
created: '2026-07-17'
description: Compt is an employee benefits platform that automates flexible stipends and Lifestyle Spending Accounts (LSAs). HR teams define eligible categories across 30+ benefit types — wellness, childcare, professional development, and more — while employees submit receipts for reimbursement. The platform automatically handles taxable versus nontaxable treatment and delivers payments through existing payroll, alongside rewards and recognition, professional development management, employee discounts, a company swag store, and business expense tracking. Compt reports a 93% average participation rate and roughly 30 minutes of monthly admin time. It is a Battery Ventures portfolio company. No public API or developer program was found during enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/compt.png
layout: provider
modified: '2026-07-18'
name: Compt
nav: Providers
network: true
overview: 'Compt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, Employee Benefits, Stipends, and Lifestyle Spending Account.


  Compt''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.21
      facet: regulatory
      mean: 18.8
      score: 4.1
      weight: 0.15
    base: 9.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.14
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 3.5
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/compt/compt-2026-07-25T210206.png
security:
- kind: domain-security
  name: Compt Domain Security
  slug: compt-domain-security
  summary_line: TLSv1.3 · DMARC
slug: compt
tags:
- Company
- Human Resources
- Employee Benefits
- Stipends
- Lifestyle Spending Account
- Reimbursement
- Payroll
website: https://compt.io
---
