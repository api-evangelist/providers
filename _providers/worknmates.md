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
  url: https://www.getoffi.com/blog/
- group: company
  title: ''
  type: Website
  url: https://www.getoffi.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getoffi.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.getoffi.com/faq-landing
- group: start
  title: ''
  type: Login
  url: https://www.getoffi.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getoffi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getoffi.com/privacy
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/worknmates
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/worknmates/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/Worknmates
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/get.offi/
- group: auth
  href: https://artifacts.apis.io/worknmates/security/worknmates-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/worknmates-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/worknmates/llms/worknmates-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/worknmates-llms.txt
- group: commercial
  href: https://artifacts.apis.io/worknmates/terms/worknmates-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/worknmates-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/worknmates/privacy/worknmates-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/worknmates-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/worknmates/eligibility/worknmates-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/worknmates-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/worknmates/ai-preferences/worknmates-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/worknmates-ai-preferences.yml
created: '2026-07-17'
description: Worknmates, now operating as OFFI (getoffi.com), is a Latin American flexible-workspace marketplace. Companies give employees budgets to book coworking spaces, offices, and work-ready apartments near where they live, with real-time transaction tracking, per-city budgets, and approved-space networks; hosts list and monetize their spaces, with payouts through dLocal and PayPal. A 500 Global portfolio company. No public developer program or documented API is published.
image: https://www.getoffi.com/apple-touch-icon.png
layout: provider
modified: '2026-10-06'
name: Worknmates
nav: Providers
network: true
overview: 'Worknmates is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Co-Working, Flexible Workspace, Hybrid Work, and Marketplace.


  Worknmates'' developer surface includes engineering blog, pricing, support, and 14 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 9.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.86
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 7.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/worknmates/worknmates-2026-09-02T170941.png
security:
- kind: domain-security
  name: Worknmates Domain Security
  slug: worknmates-domain-security
  summary_line: TLSv1.3 · DMARC
slug: worknmates
tags:
- Company
- Co-Working
- Flexible Workspace
- Hybrid Work
- Marketplace
- Workplace
- Latin America
website: https://www.getoffi.com
---
