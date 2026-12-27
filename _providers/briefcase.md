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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/briefcase/plans/briefcase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/briefcase-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/briefcase/security/briefcase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/briefcase-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://briefcase.so/
- group: commercial
  title: ''
  type: Pricing
  url: https://briefcase.so/pricing
- group: company
  title: ''
  type: Blog
  url: https://briefcase.so/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://briefcase.so/changelog
- group: operate
  title: ''
  type: Support
  url: https://briefcase.so/help
- group: start
  title: ''
  type: SignUp
  url: https://app.briefcase.so/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://briefcase.so/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://briefcase.so/privacy-policy
- group: agent
  href: https://artifacts.apis.io/briefcase/llms/briefcase-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/briefcase-llms.txt
- group: commercial
  href: https://artifacts.apis.io/briefcase/terms/briefcase-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/briefcase-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/briefcase/privacy/briefcase-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/briefcase-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/briefcase/eligibility/briefcase-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/briefcase-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/briefcase/ai-preferences/briefcase-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/briefcase-ai-preferences.yml
created: '2026-07-17'
description: 'Briefcase is an AI-native accounting and bookkeeping automation platform for UK accounting firms and businesses. Founded in 2024 in London by Reuben Steenkamp and Ján Stehlík, and backed by Earlybird Venture Capital, Entrepreneur First and Tiny, Briefcase describes itself as building the world''s first AI autopilot for accounting firms. The product uses multimodal AI and agentic workflows to automate the most tedious parts of accounting: extracting data from invoices, receipts and bank statements, categorising transactions against a firm''s chart of accounts, handling VAT (with embedded HMRC legislation for standard, reverse-charge and zero-rated VAT), automating prepayments and expense claims, and driving month-end and financial close. It publishes results into Xero and QuickBooks. Briefcase is delivered as a cloud SaaS application (app.briefcase.so); it is a consumer of accounting APIs rather than a public API producer, and at the time of this profile it publishes no developer/API
  documentation, OpenAPI, or SDKs.'
image: https://briefcase.so/briefcase.png
layout: provider
modified: '2026-07-18'
name: Briefcase
nav: Providers
network: true
overview: 'Briefcase is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accounting, Bookkeeping, Fintech, and Artificial Intelligence.


  Briefcase''s developer surface includes pricing, engineering blog, changelog, support, signup flow, and 10 more developer resources.'
plans:
- name: Briefcase Plans Pricing
  plan_count: 7
  slug: briefcase-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 21.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.64
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 20.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/briefcase/briefcase-2026-07-25T203820.png
security:
- kind: domain-security
  name: Briefcase Domain Security
  slug: briefcase-domain-security
  summary_line: TLSv1.3 · DMARC
slug: briefcase
tags:
- Company
- Accounting
- Bookkeeping
- Fintech
- Artificial Intelligence
- Automation
- VAT Compliance
- AI Agents
- Software-as-a-Service
- United Kingdom
website: https://briefcase.so/
---
