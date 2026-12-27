---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/tifin/security/tifin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tifin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tifin.com/
- group: company
  title: ''
  type: About
  url: https://tifin.com/company/
- group: other
  title: ''
  type: Products
  url: https://tifin.com/products/
- group: company
  title: ''
  type: Blog
  url: https://tifin.com/resources/
- group: company
  title: ''
  type: News
  url: https://tifin.com/news/
- group: start
  title: ''
  type: SignUp
  url: https://tifin.com/product/tifinai/request-access/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tifin.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tifin.com/privacy-policy/
- group: company
  title: ''
  type: Careers
  url: https://tifin.com/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tifin/
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://www.hiive.com/securities/tifin-stock
- group: agent
  href: https://artifacts.apis.io/tifin/llms/tifin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tifin-llms.txt
- group: build
  href: https://artifacts.apis.io/tifin/packages/tifin-packages.yml
  title: ''
  type: Packages
  url: packages/tifin-packages.yml
- group: build
  href: https://artifacts.apis.io/tifin/packages/tifin-packages.yml
  title: ''
  type: SDKs
  url: packages/tifin-packages.yml
- group: commercial
  href: https://artifacts.apis.io/tifin/plans/tifin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tifin-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tifin/rate-limits/tifin-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tifin-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tifin/terms/tifin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tifin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tifin/privacy/tifin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tifin-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tifin/eligibility/tifin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tifin-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tifin/ai-preferences/tifin-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tifin-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tifin/data-license/tifin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tifin-data-license.yml
coverage:
  checked: '2026-08-30'
  detail: TIFIN markets its AI capabilities as "a suite of APIs that can plug into existing wealthtech stacks", but every product page ends at a "Get access" request form and no developer host exists at all — developer.tifin.com, docs.tifin.com, api.tifin.com, developers.tifin.com, docs.tifin.ai and api.tifin.ai do not resolve in DNS, and the full eight-page tifin.com sitemap contains no developer, pricing, or documentation page.
  evidence:
  - status: 200
    url: https://tifin.com/product/tifinai/request-access/
  - status: 200
    url: https://tifin.com/page-sitemap.xml
  - status: 0
    url: https://developer.tifin.com/
  - status: 0
    url: https://api.tifin.com/
  - status: 404
    url: https://api.magnifi.com/openapi.json
  reason: sales-gate
  state: gated
created: '2026-08-30'
description: TIFIN is a Boulder, Colorado based fintech company founded in 2018 by Dr. Vinay Nair that builds AI-driven wealth technology for financial advisors, RIAs, broker-dealers, asset managers and insurance firms. Its platforms span TIFIN.AI (an agentic operating system consolidating the group's AI businesses for wealth and asset management workflows), TIFIN Wealth (investment proposal, risk-capacity and client-personalization tooling that integrates with Fidelity, BNY Pershing, Black Diamond, Salesforce, Wealthbox, Redtail, Orion and iRebal), TIFIN AMP/AG for asset-manager distribution intelligence, TIFIN Give for charitable giving accounts, TIFIN @Work for workplace financial wellness, and Magnifi, an AI investing assistant. TIFIN incubated 55ip (sold to J.P. Morgan) and Paralel, and announced a joint venture, TIFIN.AI, with J.P. Morgan Asset Management. The company states its AI capabilities are available as APIs that plug into existing wealthtech stacks, but publishes no public
  developer portal, API reference, or machine-readable contract; access is gated behind a "Get access" request form.
image: https://tifin.com/wp-content/uploads/TIFIN_SmallSizes_K.svg
layout: provider
modified: '2026-08-30'
name: TIFIN
nav: Providers
network: true
overview: 'TIFIN is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Wealth Management, Asset Management, and Artificial Intelligence.


  TIFIN''s developer surface includes engineering blog, product news, signup flow, and 19 more developer resources.'
plans:
- name: TIFIN Plans Pricing
  plan_count: 0
  slug: tifin-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: TIFIN Rate Limits
  slug: tifin-rate-limits
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 16.6
      score: 9.1
      weight: 0.15
    base: 16.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.97
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 15.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tifin/tifin-2026-09-02T163729.png
security:
- kind: domain-security
  name: TIFIN Domain Security
  slug: tifin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tifin
tags:
- Company
- Financial Services
- Wealth Management
- Asset Management
- Artificial Intelligence
- Fintech
- WealthTech
- Financial Advisors
- Investment Management
- Insurance
website: https://tifin.com/
---
