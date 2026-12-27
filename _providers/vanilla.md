---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/vanilla/plans/vanilla-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vanilla-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.justvanilla.com/blog/feed
- group: auth
  href: https://artifacts.apis.io/vanilla/security/vanilla-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vanilla-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vanilla/security/vanilla-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vanilla-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.justvanilla.com/
- group: agent
  href: https://artifacts.apis.io/vanilla/llms/vanilla-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vanilla-llms.txt
- group: auth
  title: ''
  type: Compliance
  url: https://trust.justvanilla.com/
- group: company
  title: ''
  type: Blog
  url: https://www.justvanilla.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.justvanilla.com/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.justvanilla.com/en
- group: commercial
  title: ''
  type: Pricing
  url: https://www.justvanilla.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.justvanilla.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.justvanilla.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.justvanilla.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/justvanilla
- group: commercial
  href: https://artifacts.apis.io/vanilla/terms/vanilla-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vanilla-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vanilla/privacy/vanilla-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vanilla-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vanilla/eligibility/vanilla-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vanilla-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vanilla/ai-preferences/vanilla-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vanilla-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vanilla/data-license/vanilla-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vanilla-data-license.yml
created: '2026-07-17'
description: Vanilla (Vanilla Technologies Inc.) is an estate planning platform for financial advisors, RIAs, and wealth management firms. The platform provides AI-powered estate document analysis and estate health assessments, estate visualization, scenario modeling for tax strategies, and estate document creation, letting advisors deliver estate planning across clients at all wealth levels. Vanilla is SOC 2 Type II audited and integrates with wealth management platforms including Salesforce, Orion, Black Diamond, Addepar, eMoney, and Plaid. Backed by Insight Partners. No public developer portal or API documentation is published; the api.justvanilla.com host is private.
image: https://www.justvanilla.com/wp-content/uploads/2025/02/social-preview-iamge.png
layout: provider
modified: '2026-10-06'
name: Vanilla
nav: Providers
network: true
overview: 'Vanilla is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Estate Planning, Wealth Management, Financial Advisors, and Fintech.


  Vanilla''s developer surface includes engineering blog, support, pricing, and 17 more developer resources.'
plans:
- name: Vanilla Plans Pricing
  plan_count: 3
  slug: vanilla-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    base: 23.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.77
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 23.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vanilla/vanilla-2026-09-02T165405.png
security:
- kind: domain-security
  name: Vanilla Domain Security
  slug: vanilla-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Vanilla Trust Center
  slug: vanilla-trust-center
  summary_line: SOC 2
slug: vanilla
tags:
- Company
- Estate Planning
- Wealth Management
- Financial Advisors
- Fintech
- Artificial Intelligence
- Software-as-a-Service
website: https://www.justvanilla.com/
---
