---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/askria/plans/askria-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/askria-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/askria/security/askria-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/askria-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://askria.ai
- group: company
  title: ''
  type: Blog
  url: https://askria.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://askria.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://askria.ai/signup
- group: operate
  title: ''
  type: Support
  url: https://askria.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://askria.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://askria.ai/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/askria/terms/askria-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/askria-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/askria/privacy/askria-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/askria-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/askria/eligibility/askria-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/askria-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/askria/ai-preferences/askria-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/askria-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/askria/data-license/askria-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/askria-data-license.yml
created: '2026-07-17'
description: 'Askria (askRIA) is an AI-powered due diligence and deal-management platform that provides decision infrastructure for private capital. It builds digital twins of investment funds and runs three AI agents: Discovery for thesis-matched company sourcing and outreach, Due Diligence for auto-scoring deals against custom frameworks while surfacing gaps and inconsistencies, and Portfolio for post-investment metric tracking and performance monitoring. The platform generates Investor Readiness Scores and streamlines the funding lifecycle for both investors and founders under a usage-based pricing model. Backed by 500 Global.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/askria.png
layout: provider
modified: '2026-07-18'
name: Askria
nav: Providers
network: true
overview: 'Askria is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Venture Capital, Private Capital, Due Diligence, and Deal Management.


  Askria''s developer surface includes engineering blog, pricing, signup flow, support, and 10 more developer resources.'
plans:
- name: Askria Plans Pricing
  plan_count: 5
  slug: askria-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 20.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.48
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 19.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/askria/askria-2026-07-25T201422.png
security:
- kind: domain-security
  name: Askria Domain Security
  slug: askria-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: askria
tags:
- Company
- Venture Capital
- Private Capital
- Due Diligence
- Deal Management
- Artificial Intelligence
- Investment
- Fintech
website: https://askria.ai
---
