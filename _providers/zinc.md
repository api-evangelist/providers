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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://zincwork.com
- group: company
  title: ''
  type: Blog
  url: https://zincwork.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.zincwork.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.zincwork.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://zincwork.com/get-started
- group: start
  title: ''
  type: SignUp
  url: https://zincwork.com/demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zincwork.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zincwork.com/privacy
- group: auth
  href: https://artifacts.apis.io/zinc/security/zinc-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zinc-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.zincwork.com/
- group: auth
  href: https://artifacts.apis.io/zinc/security/zinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zinc-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/zinc/terms/zinc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zinc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zinc/privacy/zinc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zinc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zinc/eligibility/zinc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zinc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zinc/ai-preferences/zinc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zinc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zinc/data-license/zinc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zinc-data-license.yml
created: '2026-07-17'
description: Zinc is a UK-founded, Y Combinator and Seedcamp-backed background checking platform that automates pre-employment screening for HR and talent teams. It runs criminal record checks across 195 countries, employment and reference verification, financial and adverse-media screening, right-to-work and qualification checks, delivering results in hours rather than weeks with an average three-day turnaround. Zinc integrates with major ATS and HRIS platforms (Workday, Greenhouse, Lever, SmartRecruiters, HiBob, SAP SuccessFactors and others) and is ISO 27001, SOC 2, Cyber Essentials, GDPR and FCRA aligned. This profile was surfaced as a VC portfolio company and enriched from Zinc's public web surface; no public developer API or OpenAPI specification is published at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zinc.png
layout: provider
modified: '2026-07-21'
name: Zinc
nav: Providers
network: true
overview: 'Zinc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Background Checks, Employment Screening, Identity Verification, and Human Resources.


  Zinc''s developer surface includes engineering blog, support, getting-started guide, signup flow, and 12 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 18.8
      score: 15.4
      weight: 0.15
    base: 19.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.09
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 19.1
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zinc/zinc-2026-09-02T171903.png
security:
- kind: domain-security
  name: Zinc Domain Security
  slug: zinc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Zinc Trust Center
  slug: zinc-trust-center
  summary_line: SOC 2, ISO 27001
slug: zinc
tags:
- Company
- Background Checks
- Employment Screening
- Identity Verification
- Human Resources
- Recruiting
- Compliance
website: https://zincwork.com
---
