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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/the-black-tux/security/the-black-tux-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-black-tux-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theblacktux.com/
- group: start
  title: How Renting Works
  type: GettingStarted
  url: https://theblacktux.com/pages/how-renting-works
- group: operate
  title: Contact Us
  type: Support
  url: https://theblacktux.com/pages/contact-us
- group: company
  title: The Journal
  type: Blog
  url: https://theblacktux.com/blogs/news
- group: start
  title: Sign in / Create account
  type: SignUp
  url: https://theblacktux.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://theblacktux.com/pages/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://theblacktux.com/pages/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TheBlackTuxCorp
- group: agent
  href: https://artifacts.apis.io/the-black-tux/well-known/the-black-tux-well-known.yml
  title: Well-known discovery surface
  type: WellKnown
  url: well-known/the-black-tux-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/the-black-tux/terms/the-black-tux-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/the-black-tux-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/the-black-tux/privacy/the-black-tux-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/the-black-tux-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/the-black-tux/eligibility/the-black-tux-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/the-black-tux-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/the-black-tux/ai-preferences/the-black-tux-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/the-black-tux-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/the-black-tux/data-license/the-black-tux-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/the-black-tux-data-license.yml
created: '2026-07-17'
description: The Black Tux is an online formalwear company offering premium suit and tuxedo rentals and purchases for weddings and formal events. Founded in 2013 and headquartered in Santa Monica, California, it pairs a direct-to-consumer online store with roughly 50 physical showrooms nationwide, home try-on, group wedding coordination with party pricing, free shipping over $200, and a perfect-fit guarantee. The storefront runs on Shopify; The Black Tux does not publish a first-party developer API. The only machine-readable surface on the domain is Shopify's managed Customer Account identity service (OIDC / OAuth authorization server discovery). This profile was surfaced as a portfolio company of Menlo Ventures and enriched with the verifiable public identity and web properties the company genuinely publishes.
image: https://cdn.shopify.com/s/files/1/0705/6071/0947/files/Promo_Social_1200x628_a90379ac-6a42-4fdb-b739-30d203bff8e7.png?v=1760728845
layout: provider
modified: '2026-07-21'
name: The Black Tux
nav: Providers
network: true
overview: 'The Black Tux is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Formalwear, E-Commerce, Retail, and Rentals.


  The Black Tux''s developer surface includes getting-started guide, support, engineering blog, signup flow, and 11 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 18.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.58
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/the-black-tux/the-black-tux-2026-09-02T163332.png
security:
- kind: domain-security
  name: The Black Tux Domain Security
  slug: the-black-tux-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: the-black-tux
tags:
- Company
- Formalwear
- E-Commerce
- Retail
- Rentals
- Weddings
- Apparel
- Direct to Consumer
website: https://theblacktux.com/
---
