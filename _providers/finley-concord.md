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
  type: Blog
  url: https://www.finleycms.com/blog
- group: auth
  href: https://artifacts.apis.io/finley-concord/security/finley-concord-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finley-concord-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.finleycms.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.finleycms.com/
- group: operate
  title: ''
  type: Support
  url: https://www.finleycms.com/support
- group: start
  title: ''
  type: Login
  url: https://app.finleycms.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cdn.prod.website-files.com/6630252fd9eb86eb14063bf2/66847b840349a7ab687ea9c8_terms-of-service.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.finleycms.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/finley-concord/terms/finley-concord-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/finley-concord-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/finley-concord/eligibility/finley-concord-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/finley-concord-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/finley-concord/ai-preferences/finley-concord-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/finley-concord-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/finley-concord/data-license/finley-concord-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/finley-concord-data-license.yml
created: '2026-07-17'
description: Finley (Concord) is Finley Technologies, a cloud-based loan administration and debt-capital-management platform for credit funds, banks, and private credit operators. The software digitizes 200+ credit-agreement fields and covers loan servicing (KYC, money movement, notice delivery), portfolio and borrowing-base monitoring, syndicated-loan management, and backup / credit administration, plus Finley AI for automating calculations, compliance checks, and notices. Finley is backed by Bain Capital Ventures and is delivered as a hosted web application at app.finleycms.com with product documentation at docs.finleycms.com. No public developer API, OpenAPI specification, or SDK is published at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/finley-concord.png
layout: provider
modified: '2026-10-06'
name: Finley (Concord)
nav: Providers
network: true
overview: 'Finley (Concord) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ai Apps, Fintech, Loan Servicing, and Loan Administration.


  Finley (Concord)''s developer surface includes engineering blog, documentation, support, and 9 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.08
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/finley-concord/finley-concord-2026-07-25T214527.png
security:
- kind: domain-security
  name: Finley (Concord) Domain Security
  slug: finley-concord-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: finley-concord
tags:
- Company
- Ai Apps
- Fintech
- Loan Servicing
- Loan Administration
- Debt Capital Markets
- Private Credit
- Portfolio Monitoring
website: https://www.finleycms.com/
---
