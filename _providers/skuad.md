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
- group: auth
  href: https://artifacts.apis.io/skuad/security/skuad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skuad-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.skuad.io
- group: commercial
  title: ''
  type: Pricing
  url: https://www.skuad.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.skuad.io/blog
- group: operate
  title: ''
  type: Support
  url: https://www.skuad.io/help-center
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.skuad.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.skuad.io/terms-conditions
- group: start
  title: ''
  type: Login
  url: https://auth.skuad.io/pay
- group: start
  title: ''
  type: SignUp
  url: https://www.skuad.io/demo
- group: agent
  href: https://artifacts.apis.io/skuad/llms/skuad-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skuad-llms.txt
- group: commercial
  href: https://artifacts.apis.io/skuad/terms/skuad-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/skuad-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/skuad/privacy/skuad-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/skuad-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/skuad/eligibility/skuad-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/skuad-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/skuad/data-license/skuad-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/skuad-data-license.yml
created: '2026-07-17'
description: Skuad is a global HR and employment platform (now part of Payoneer as Payoneer Workforce Management) that lets companies hire, onboard, pay, and manage full-time employees and contractors across 160+ countries without setting up local legal entities. It provides employer-of-record (EOR) services, international payroll in 70+ currencies, contractor management and payments, benefits administration, background verification, and built-in compliance with local employment, tax, and labor laws. Skuad was surfaced as a portfolio company of Anthemis and added to the API Evangelist network; this profile has been enriched from Skuad's public web presence. No public developer API, OpenAPI specification, or developer portal was found during enrichment.
image: https://cdn.prod.website-files.com/663a4b85a1b7569ce537a239/67177e6650b937f6823cccda_Thumbnail%20Image%20for%20website.avif
layout: provider
modified: '2026-07-21'
name: Skuad
nav: Providers
network: true
overview: 'Skuad is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, Employer of Record, Global Payroll, and Contractor Management.


  Skuad''s developer surface includes pricing, engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.22
      facet: regulatory
      mean: 18.8
      score: 10.7
      weight: 0.15
    base: 16.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.51
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/skuad/skuad-2026-09-02T155745.png
security:
- kind: domain-security
  name: Skuad Domain Security
  slug: skuad-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: skuad
tags:
- Company
- Human Resources
- Employer of Record
- Global Payroll
- Contractor Management
- Compliance
- Workforce Management
website: https://www.skuad.io
---
