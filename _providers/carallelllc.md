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
api_count: 1
apis:
- description: Digital health API providing caregiver support and health plan integration.
  name: Carallel API
  slug: carallel-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/carallelllc/hosts/carallelllc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/carallelllc-hosts.yml
- group: other
  href: https://artifacts.apis.io/carallelllc/vendors/carallelllc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/carallelllc-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://carallel.com/terms-of-use-agreement/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://carallel.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://carallel.com/news
- group: company
  title: ''
  type: Blog
  url: https://carallel.com/category/article/blog/
- group: auth
  href: https://artifacts.apis.io/carallelllc/security/carallelllc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carallelllc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://carallel.com
- group: commercial
  href: https://artifacts.apis.io/carallelllc/terms/carallelllc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/carallelllc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/carallelllc/privacy/carallelllc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carallelllc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/carallelllc/eligibility/carallelllc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/carallelllc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/carallelllc/ai-preferences/carallelllc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/carallelllc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/carallelllc/data-license/carallelllc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/carallelllc-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://carallel.com
  - status: 403
    url: https://equityzen.com/company/carallelllc
  reason: no-developer-program
  state: none
created: '2026-10-06'
description: Carallelllc, operating as Carallel, provides digital health tools and personalized caregiver support for health plans, providers, and employers. Their platform combines technology with human guidance to identify caregivers, offer resources, and improve outcomes while reducing costs. The company focuses on empowering caregivers through a secure app, expert advice, and data-driven insights, aiming to enhance patient care and workforce wellbeing across the United States.
image: https://carallel.com/wp-content/uploads/2021/08/identify-icon.svg
layout: provider
modified: '2026-10-06'
name: Carallelllc
nav: Providers
network: true
overview: 'Carallelllc is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Health, Caregiver Support, Health Plans, and Providers.


  Carallelllc''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.22
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 12.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carallelllc/carallelllc-2026-11-03T123237.png
security:
- kind: domain-security
  name: Carallelllc Domain Security
  slug: carallelllc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: carallelllc
tags:
- Company
- Digital Health
- Caregiver Support
- Health Plans
- Providers
- Employers
website: https://carallel.com
---
