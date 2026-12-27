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
  url: https://auditocity.com/
- group: company
  title: ''
  type: Blog
  url: https://auditocity.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.auditocity.com/get-started
- group: start
  title: ''
  type: Login
  url: https://app.auditocity.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://auditocity.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://auditocity.com/privacy
- group: auth
  href: https://artifacts.apis.io/auditocity/security/auditocity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/auditocity-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/auditocity/terms/auditocity-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/auditocity-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/auditocity/privacy/auditocity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/auditocity-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/auditocity/eligibility/auditocity-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/auditocity-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/auditocity/ai-preferences/auditocity-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/auditocity-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/auditocity/data-license/auditocity-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/auditocity-data-license.yml
created: '2026-07-17'
description: Auditocity is an HR compliance software platform that helps organizations of any size master regulatory requirements and best practices. It maintains a library of more than 14,000 questions spanning federal, state, and industry-specific HR compliance, automatically generating custom-built audits tailored to an organization's industry, size, and location. The platform produces actionable findings reports that identify compliance gaps, tracks requirements across all 50 states, and delivers real-time regulatory updates through an HR technology partner network. Auditocity is a Techstars portfolio company. No public API, developer portal, or machine-readable specification has been published at this time; this profile captures its identity and public web surface in the API Evangelist network.
image: https://auditocity.com/favicon.png
layout: provider
modified: '2026-07-18'
name: Auditocity
nav: Providers
network: true
overview: 'Auditocity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, Compliance, Auditing, and Regulatory.


  Auditocity''s developer surface includes engineering blog, signup flow, and 10 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.49
      facet: regulatory
      mean: 18.8
      score: 2.2
      weight: 0.15
    base: 9.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.43
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.4
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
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
screenshot: https://apis.io/screenshots/auditocity/auditocity-2026-07-25T201700.png
security:
- kind: domain-security
  name: Auditocity Domain Security
  slug: auditocity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: auditocity
tags:
- Company
- Human Resources
- Compliance
- Auditing
- Regulatory
- Governance
- Software-as-a-Service
website: https://auditocity.com/
---
