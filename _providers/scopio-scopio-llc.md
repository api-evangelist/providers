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
  href: https://artifacts.apis.io/scopio-scopio-llc/security/scopio-scopio-llc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scopio-scopio-llc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scop.io
- group: company
  title: ''
  type: About
  url: https://scop.io/pages/about
- group: start
  title: ''
  type: SignUp
  url: https://scop.io/pages/signup
- group: start
  title: ''
  type: Login
  url: https://scop.io/pages/login
- group: commercial
  title: ''
  type: Pricing
  url: https://scop.io/pages/subscription
- group: operate
  title: ''
  type: Support
  url: https://scop.io/pages/contact-us
- group: start
  title: ''
  type: GettingStarted
  url: https://scop.io/pages/contributor-faqs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scop.io/pages/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scop.io/pages/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/scopio-scopio-llc/terms/scopio-scopio-llc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/scopio-scopio-llc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/scopio-scopio-llc/privacy/scopio-scopio-llc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/scopio-scopio-llc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/scopio-scopio-llc/eligibility/scopio-scopio-llc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/scopio-scopio-llc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/scopio-scopio-llc/ai-preferences/scopio-scopio-llc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/scopio-scopio-llc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/scopio-scopio-llc/data-license/scopio-scopio-llc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/scopio-scopio-llc-data-license.yml
created: '2026-07-17'
description: Scopio (Scopio LLC) is a New York-based global visual-content marketplace and creative-talent platform, founded in 2017 and backed by 500 Global. It connects businesses with a network of 25,000+ vetted photographers and visual artists across 172 countries and a library of more than three million authentic, diverse stock images that can be licensed under standard, extended, and editorial licenses. Brands including Disney, Microsoft, and Meta use Scopio to hire creative talent and source unique imagery, with AI used to sort, tag, title, and feature contributed work. Scopio operates as a consumer- and business-facing web and mobile marketplace (Shopify-hosted storefront plus iOS/Android artist apps); it does not currently publish a public developer API, SDK, or developer portal.
image: https://scop.io/cdn/shop/files/Scopio_logo_Color_dark_small.png?v=1613749882
layout: provider
modified: '2026-09-15'
name: Scopio
nav: Providers
network: true
overview: 'Scopio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Stock Photography, Image, Visual Content, and Creative Marketplace.


  Scopio''s developer surface includes signup flow, pricing, support, getting-started guide, and 11 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 18.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.31
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/scopio-scopio-llc/scopio-scopio-llc-2026-09-02T154552.png
security:
- kind: domain-security
  name: Scopio Domain Security
  slug: scopio-scopio-llc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: scopio-scopio-llc
tags:
- Company
- Stock Photography
- Image
- Visual Content
- Creative Marketplace
- Content Licensing
- Photography
- Creative Talent
website: https://scop.io
---
