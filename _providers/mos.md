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
  href: https://artifacts.apis.io/mos/security/mos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mos.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mos.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mos.com/privacy-notice/
- group: agent
  href: https://artifacts.apis.io/mos/llms/mos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mos-llms.txt
- group: commercial
  href: https://artifacts.apis.io/mos/terms/mos-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mos-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mos/privacy/mos-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mos-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mos/eligibility/mos-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mos-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mos/ai-preferences/mos-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mos-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mos/data-license/mos-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mos-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: Mos ships only a consumer scholarship-matching app — mos.com serves a marketing page plus four legal pages and nothing else; app.mos.com now 301s to the marketing site, and the one real API host, api.mos.com, is an AWS API Gateway that answers 403 Forbidden to every anonymous request including its root, so there is no developer portal, reference, spec or SDK to read.
  evidence:
  - status: 404
    url: https://mos.com/developers
  - status: 404
    url: https://mos.com/openapi.json
  - status: 403
    url: https://api.mos.com/openapi.json
  - status: 301
    url: https://app.mos.com/
  - status: 404
    url: https://mos.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: 'Mos is a consumer fintech that helps students find and win money for college. Founded in 2017 by Tunisian human-rights activist Amira Yahyaoui and backed by Sequoia Capital, Lux Capital and Expa, the company began as a financial-aid application service — FAFSA filing plus human advisor support — then added a fee-free student checking account and debit card in 2021. Mos shut the banking product down and cut staff in 2023 after press and investor scrutiny of its account metrics, refocusing on its original financial-aid business. The live product at mos.com is a scholarship-matching app: students swipe through awards drawn from a database the company describes as $160 billion in available funding, with college financial-planning tools and access to a personal advisor. Sequoia''s own company page records Mos as acquired in 2025; the acquirer is not disclosed. Mos ships only an end-user consumer app — it publishes no developer portal, API documentation, SDK or machine-readable contract
  of any kind.'
image: https://mos.com/static/img/shared/phone.png
layout: provider
modified: '2026-08-26'
name: Mos
nav: Providers
network: true
overview: Mos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Higher Education, Financial Aid, and Scholarships.
random_paper: 15
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.88
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mos/mos-2026-09-02T150633.png
security:
- kind: domain-security
  name: Mos Domain Security
  slug: mos-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mos
tags:
- Company
- Education
- Higher Education
- Financial Aid
- Scholarships
- Student Finance
- Fintech
- Consumer Finance
website: https://mos.com/
---
