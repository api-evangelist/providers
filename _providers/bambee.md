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
  url: https://www.bambee.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bambee.com/plans/
- group: company
  title: ''
  type: Blog
  url: https://www.bambee.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.bambee.com/faq/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bambee.com/legal/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bambee.com/legal/privacy/
- group: start
  title: ''
  type: Login
  url: https://app.bambee.com/login/
- group: auth
  href: https://artifacts.apis.io/bambee/security/bambee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bambee-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/bambee/terms/bambee-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bambee-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bambee/privacy/bambee-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bambee-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bambee/eligibility/bambee-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bambee-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bambee/ai-preferences/bambee-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bambee-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bambee/data-license/bambee-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bambee-data-license.yml
created: '2026-07-17'
description: Bambee is an outsourced human-resources platform for American small and mid-sized businesses. Every membership pairs the company with a dedicated HR manager who audits existing HR practices, drafts compliant policies and employee handbooks, and guides owners through hiring, onboarding, corrective action, and terminations. Bambee also offers guided payroll and staff training, positioning itself as an all-in-one HR compliance solution that starts at a low monthly membership. The company is backed by QED Investors and is tracked in the API Evangelist network as a company profile. Bambee does not currently publish a public API, developer portal, or SDKs; this record captures its public web and security surface.
image: https://www.bambee.com/_nuxt/icons/icon_512x512.f48f7b.png
layout: provider
modified: '2026-07-18'
name: Bambee
nav: Providers
network: true
overview: 'Bambee is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, Payroll, HR Compliance, and Small Business.


  Bambee''s developer surface includes pricing, engineering blog, support, and 10 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.16
      facet: regulatory
      mean: 18.8
      score: 4.4
      weight: 0.15
    base: 9.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.76
  coverage:
    artifact_dirs: 9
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
  previous_composite: 7.8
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
screenshot: https://apis.io/screenshots/bambee/bambee-2026-07-25T202320.png
security:
- kind: domain-security
  name: Bambee Domain Security
  slug: bambee-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bambee
tags:
- Company
- Human Resources
- Payroll
- HR Compliance
- Small Business
- Fintech
website: https://www.bambee.com
---
