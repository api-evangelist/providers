---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/decisionnext/security/decisionnext-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/decisionnext-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://decisionnext.com/
- group: company
  title: ''
  type: Blog
  url: https://decisionnext.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://decisionnext.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://decisionnext.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://decisionnext.com/terms-conditions/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/decisionnext/
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/marketplace/pp/prodview-b2s6cxniqaysm
- group: auth
  title: ''
  type: Compliance
  url: https://decisionnext.com/company/
- group: commercial
  href: https://artifacts.apis.io/decisionnext/plans/decisionnext-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/decisionnext-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/decisionnext/rate-limits/decisionnext-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/decisionnext-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/decisionnext/llms/decisionnext-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/decisionnext-llms.txt
- group: commercial
  href: https://artifacts.apis.io/decisionnext/terms/decisionnext-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/decisionnext-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/decisionnext/privacy/decisionnext-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/decisionnext-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/decisionnext/eligibility/decisionnext-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/decisionnext-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/decisionnext/ai-preferences/decisionnext-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/decisionnext-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/decisionnext/data-license/decisionnext-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/decisionnext-data-license.yml
coverage:
  checked: '2026-08-12'
  detail: DecisionNext ships an enterprise SaaS analytics product only — api., docs. and developer.decisionnext.com do not resolve in DNS, the 294-URL sitemap contains no developer, API or documentation page, and every /.well-known/, /openapi.json, /swagger.json and /api-docs probe on decisionnext.com returned 404; its GitHub org exists but has zero public repositories.
  evidence:
  - status: 404
    url: https://decisionnext.com/openapi.json
  - status: 404
    url: https://decisionnext.com/.well-known/api-catalog
  - status: 404
    url: https://decisionnext.com/developers
  - status: 200
    url: https://decisionnext.com/sitemap.xml
  - status: 200
    url: https://api.github.com/orgs/DecisionNext/repos
  reason: no-developer-program
  state: none
created: '2026-08-12'
description: DecisionNext is a San Francisco-founded (2015) AI and machine-learning software company whose prescriptive analytics platform helps commodity-driven businesses decide what to buy and sell, when, at what price, and on what formula. The platform is organised in three layers — MarketView (transparent, commodity-specific price and supply forecasts built on USDA, CME and 100+ other market sources), Enterprise (scenario, formula, mix and timing optimisation through applications such as ScenarioLab, DecisionBuilder, MarketSim, DataMiner, YieldMax and MarketPosition) and Governance (executive accountability and market benchmarking). It serves food and agriculture (beef, pork, poultry, dairy, grains, edible oils) and natural resources (iron ore, thermal coal, LNG, copper, nickel, zinc, shipping). DecisionNext is delivered as a SaaS product — sold direct and through AWS Marketplace — and, as of this profiling pass, publishes no public API, SDK, developer portal or machine-readable specification.
image: https://decisionnext.com/images/dn-logo-color.svg
layout: provider
modified: '2026-08-12'
name: DecisionNext
nav: Providers
network: true
overview: 'DecisionNext is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Analytics, Artificial Intelligence, Machine Learning, and Forecasting.


  DecisionNext''s developer surface includes engineering blog, support, pricing, and 14 more developer resources.'
plans:
- name: DecisionNext Plans Pricing
  plan_count: 1
  slug: decisionnext-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: DecisionNext Rate Limits
  slug: decisionnext-rate-limits
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 19.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.58
  coverage:
    artifact_dirs: 14
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 19.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/decisionnext/decisionnext-2026-09-02T145238.png
security:
- kind: domain-security
  name: DecisionNext Domain Security
  slug: decisionnext-domain-security
  summary_line: TLSv1.3 · DMARC
slug: decisionnext
tags:
- Company
- Analytics
- Artificial Intelligence
- Machine Learning
- Forecasting
- Commodities
- Agriculture
- Food and Beverage
- Mining and Natural Resources
- Supply Chain
- Procurement
- Pricing
- Risk Management
- Decision Support
- Software-as-a-Service
website: https://decisionnext.com/
---
