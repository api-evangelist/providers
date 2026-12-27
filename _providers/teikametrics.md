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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/teikametrics/plans/teikametrics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/teikametrics-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/teikametrics/security/teikametrics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teikametrics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.teikametrics.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.teikametrics.com/en/
- group: operate
  title: ''
  type: Support
  url: https://help.teikametrics.com/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.teikametrics.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.teikametrics.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.teikametrics.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.teikametrics.com/
- group: start
  title: ''
  type: Login
  url: https://app.teikametrics.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.teikametrics.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.teikametrics.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/teikametrics
- group: company
  title: ''
  type: Careers
  url: https://www.teikametrics.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://www.teikametrics.com/contact-us/
- group: company
  title: ''
  type: About
  url: https://www.teikametrics.com/company/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/teikametrics_stock/
- group: agent
  href: https://artifacts.apis.io/teikametrics/llms/teikametrics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/teikametrics-llms.txt
- group: build
  href: https://artifacts.apis.io/teikametrics/packages/teikametrics-packages.yml
  title: ''
  type: Packages
  url: packages/teikametrics-packages.yml
- group: commercial
  href: https://artifacts.apis.io/teikametrics/terms/teikametrics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/teikametrics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/teikametrics/privacy/teikametrics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/teikametrics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/teikametrics/eligibility/teikametrics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/teikametrics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/teikametrics/ai-preferences/teikametrics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/teikametrics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/teikametrics/data-license/teikametrics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/teikametrics-data-license.yml
created: '2026-08-02'
description: 'Teikametrics is a Boston-based commerce optimization company founded by Alasdair McLean-Foreman that builds ARI (Artificial Retail Intelligence), an AI platform for brands and sellers operating on Amazon, Walmart and TikTok Shop. The platform ingests advertising, catalog, sales and inventory data pulled from marketplace APIs (Amazon Advertising, Amazon Selling Partner, Walmart Marketplace and Ads, TikTok Shop) and applies retail-trained models to bid management, keyword harvesting, listing and feed optimization, demand forecasting and profit-based reporting. Product surfaces include Compass dashboards, the Recommendation Hub, Product Catalog, Advertising Optimization, Inventory Optimization, Market IQ and Business Intelligence, plus an Agency Edition with nested client accounts. Teikametrics is an API consumer rather than an API producer: as of this profiling pass it publishes no public developer portal, no OpenAPI or other machine-readable contract, and no customer-facing
  API reference — integration happens through OAuth-style marketplace channel connections made inside the application.'
image: https://www.teikametrics.com/wp-content/uploads/2026/01/Teikametrics-logo.svg
layout: provider
modified: '2026-08-02'
name: Teikametrics
nav: Providers
network: true
overview: 'Teikametrics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Retail, E-Commerce, and Marketplace.


  Teikametrics'' developer surface includes documentation, support, engineering blog, pricing, signup flow, and 19 more developer resources.'
plans:
- name: Teikametrics Plans Pricing
  plan_count: 4
  slug: teikametrics-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 23.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.94
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 22.9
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
screenshot: https://apis.io/screenshots/teikametrics/teikametrics-2026-09-02T162724.png
security:
- kind: domain-security
  name: Teikametrics Domain Security
  slug: teikametrics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: teikametrics
tags:
- Company
- Advertising
- Retail
- E-Commerce
- Marketplace
- Artificial Intelligence
- Analytics
- Amazon
- Walmart
- Inventory
website: https://www.teikametrics.com/
---
