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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://flashfood.com/en/press
- group: company
  title: ''
  type: Website
  url: https://flashfood.com/
- group: operate
  title: ''
  type: Support
  url: https://help.flashfood.com/hc/en-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.flashfood.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flashfood.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flashfood.com/en/privacy
- group: auth
  href: https://artifacts.apis.io/flashfood/security/flashfood-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flashfood-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/flashfood/terms/flashfood-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flashfood-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flashfood/privacy/flashfood-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flashfood-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flashfood/eligibility/flashfood-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flashfood-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/flashfood/ai-preferences/flashfood-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/flashfood-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/flashfood/data-license/flashfood-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flashfood-data-license.yml
created: '2026-07-17'
description: Flashfood is a Toronto-based mobile marketplace that connects shoppers with heavily discounted groceries nearing their best-by date at partner grocery stores across the United States and Canada. Through its iOS and Android apps, shoppers browse deals of up to 50% off on fresh produce, meat, dairy, and packaged goods, pay in-app, and pick the items up at a dedicated Flashfood Zone in-store. By routing surplus food away from landfills and onto dinner tables, the company reduces grocery-retail food waste while helping families save on their grocery bills. Flashfood is a consumer-facing app and does not currently publish a public developer API, SDK, or developer portal; this profile captures its public web, legal, and security surface.
image: https://flashfood.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: Flashfood
nav: Providers
network: true
overview: 'Flashfood is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Waste, Grocery, Retail, and Sustainability.


  Flashfood''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.94
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flashfood/flashfood-2026-07-25T214714.png
security:
- kind: domain-security
  name: Flashfood Domain Security
  slug: flashfood-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flashfood
tags:
- Company
- Food Waste
- Grocery
- Retail
- Sustainability
- Marketplace
- Consumer App
- Food Tech
website: https://flashfood.com/
---
