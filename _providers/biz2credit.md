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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.biz2credit.com/articles
- group: other
  href: https://artifacts.apis.io/biz2credit/hosts/biz2credit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/biz2credit-hosts.yml
- group: other
  href: https://artifacts.apis.io/biz2credit/vendors/biz2credit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/biz2credit-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.biz2credit.com/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.biz2credit.com/privacy-policy.html
- group: start
  title: ''
  type: Login
  url: https://app.biz2credit.com/login
- group: auth
  href: https://artifacts.apis.io/biz2credit/security/biz2credit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/biz2credit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.biz2credit.com
- group: commercial
  href: https://artifacts.apis.io/biz2credit/terms/biz2credit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/biz2credit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/biz2credit/privacy/biz2credit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/biz2credit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/biz2credit/eligibility/biz2credit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/biz2credit-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/biz2credit/ai-preferences/biz2credit-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/biz2credit-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/biz2credit/data-license/biz2credit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/biz2credit-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://forgeglobal.com/biz2credit_stock/
  reason: no-developer-program
  state: none
created: '2026-09-28'
description: Biz2Credit provides online business financing solutions, offering term loans, revenue‑based financing, lines of credit, and commercial real‑estate loans to small and medium‑sized enterprises. Their platform enables fast approval, a knowledge center with guides and webinars, and tools for financial calculations, helping businesses secure the capital they need to grow.
layout: provider
modified: '2026-10-06'
name: Biz2Credit
nav: Providers
network: true
overview: 'Biz2Credit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Lending, Small Business, Online Loans, and Credit.


  Biz2Credit''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.34
  coverage:
    artifact_dirs: 13
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 13.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/biz2credit/biz2credit-2026-10-11T183811.png
security:
- kind: domain-security
  name: Biz2Credit Domain Security
  slug: biz2credit-domain-security
  summary_line: TLSv1.3 · DMARC
slug: biz2credit
tags:
- Finance
- Lending
- Small Business
- Online Loans
- Credit
website: https://www.biz2credit.com
---
