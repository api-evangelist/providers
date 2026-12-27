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
  href: https://artifacts.apis.io/dhan/plans/dhan-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dhan-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/dhan/llms/dhan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dhan-llms.txt
- group: other
  href: https://artifacts.apis.io/dhan/hosts/dhan-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dhan-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dhan.co/terms/
- group: operate
  title: ''
  type: Support
  url: https://dhan.co/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dhan.co/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://dhan.co/pricing/
- group: company
  title: ''
  type: Blog
  url: https://dhan.co/blog/
- group: auth
  href: https://artifacts.apis.io/dhan/security/dhan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dhan-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dhan.co
- group: commercial
  href: https://artifacts.apis.io/dhan/terms/dhan-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dhan-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dhan/privacy/dhan-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dhan-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dhan/eligibility/dhan-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dhan-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dhan/ai-preferences/dhan-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dhan-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dhan/data-license/dhan-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dhan-data-license.yml
coverage:
  checked: '2026-10-14'
  detail: The API homepage https://api.dhan.co returns a JavaScript shell with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://api.dhan.co
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-14'
description: Dhan is an online stock trading and investing platform based in India, offering a wide range of products including equities, commodities, mutual funds, ETFs, and US stocks. It provides advanced trading tools such as the DEXT T3 terminal, options and futures platforms, margin trading, and a gold vault service. The platform also supports algorithmic trading via APIs, integrates with TradingView, and offers educational resources through its blog and community.
image: https://stock-logos.dhan.co/share-image/twitter-share.png
layout: provider
modified: '2026-10-14'
name: Dhan
nav: Providers
network: true
overview: 'Dhan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Trading, and Investment.


  Dhan''s developer surface includes support, pricing, engineering blog, and 12 more developer resources.'
plans:
- name: Dhan Plans Pricing
  plan_count: 1
  slug: dhan-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 20.6
      score: 15.4
      weight: 0.15
    base: 17.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.74
  coverage:
    artifact_dirs: 15
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 16.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dhan/dhan-2026-11-03T130636.png
security:
- kind: domain-security
  name: Dhan Domain Security
  slug: dhan-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dhan
tags:
- Company
- Finance
- Trading
- Investment
website: https://dhan.co
---
