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
  href: https://artifacts.apis.io/zeew/security/zeew-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zeew-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/zeew/llms/zeew-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zeew-llms.txt
- group: company
  title: ''
  type: Website
  url: https://zeew.eu
- group: commercial
  title: ''
  type: Pricing
  url: https://zeew.eu/pricing-and-delivery-packages/
- group: company
  title: ''
  type: Blog
  url: https://zeew.eu/blog/
- group: start
  title: ''
  type: SignUp
  url: https://accounts.zeew.eu/signup
- group: start
  title: ''
  type: Login
  url: https://accounts.zeew.eu/
- group: docs
  title: ''
  type: Documentation
  url: https://zeew.eu/ZeewFeatureListDocumentation.pdf
- group: operate
  title: ''
  type: Support
  url: https://zeew.eu/book-demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zeew.eu/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zeew.eu/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/zeew/terms/zeew-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zeew-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zeew/privacy/zeew-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zeew-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zeew/eligibility/zeew-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zeew-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/zeew/data-license/zeew-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zeew-data-license.yml
created: '2026-07-17'
description: Zeew is a European (Estonia-based) white-label, no-code delivery-platform provider that lets businesses launch on-demand delivery marketplaces and apps in days. Its platform powers food, grocery, pharmacy, retail, and home-services delivery with connected customer, vendor, and driver apps plus an admin dashboard, sold as SaaS subscriptions or purchasable source code under a reseller / white-labeling program. Zeew runs a backend API host (api.zeew.eu) that serves its white-label apps, but as of mid-2026 publishes no public, self-serve API reference, OpenAPI specification, developer portal, or webhook catalog; integration is delivered through the managed platform. Surfaced as a 500 Global portfolio company.
image: https://zeew.eu/wp-content/uploads/2020/02/cropped-custom-–-5-2-1-192x192.png
layout: provider
modified: '2026-07-21'
name: Zeew
nav: Providers
network: true
overview: 'Zeew is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Delivery, On-Demand, Food Delivery, and Logistics.


  Zeew''s developer surface includes pricing, engineering blog, signup flow, documentation, support, and 10 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 18.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.64
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - estonia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 17.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zeew/zeew-2026-09-02T171528.png
security:
- kind: domain-security
  name: Zeew Domain Security
  slug: zeew-domain-security
  summary_line: TLSv1.3 · DMARC
slug: zeew
tags:
- Company
- Delivery
- On-Demand
- Food Delivery
- Logistics
- White Label
- Software-as-a-Service
- Marketplace
website: https://zeew.eu
---
