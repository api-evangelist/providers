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
- group: auth
  href: https://artifacts.apis.io/tiff-s-treats/security/tiff-s-treats-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tiff-s-treats-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cookiedelivery.com/
- group: company
  title: ''
  type: About
  url: https://www.cookiedelivery.com/company/about/our-story.aspx
- group: operate
  title: ''
  type: FAQ
  url: https://www.cookiedelivery.com/company/about/faq.aspx
- group: operate
  title: ''
  type: Support
  url: https://www.cookiedelivery.com/company/contact-us.aspx
- group: company
  title: ''
  type: Blog
  url: https://www.cookiedelivery.com/blog
- group: company
  title: ''
  type: Careers
  url: https://www.cookiedelivery.com/company/careers.aspx
- group: start
  title: ''
  type: Login
  url: https://www.cookiedelivery.com/OnlineOrdering/ProfileHome
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cookiedelivery.com/footer-nav/terms-of-use.aspx
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cookiedelivery.com/footer-nav/privacy-policy.aspx
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/us/app/tiffs-treats/id1092458498
- group: other
  title: ''
  type: AndroidApp
  url: https://play.google.com/store/apps/details?id=com.tiffstreats.cookiedelivery
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tiff's-treats-cookie-delivery
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/tiffstreats
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/tiffstreats
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/tiffstreats/
- group: other
  href: https://artifacts.apis.io/tiff-s-treats/well-known/tiff-s-treats-content-signals.yml
  title: ''
  type: ContentSignal
  url: well-known/tiff-s-treats-content-signals.yml
- group: commercial
  href: https://artifacts.apis.io/tiff-s-treats/terms/tiff-s-treats-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tiff-s-treats-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tiff-s-treats/privacy/tiff-s-treats-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tiff-s-treats-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tiff-s-treats/eligibility/tiff-s-treats-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tiff-s-treats-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tiff-s-treats/ai-preferences/tiff-s-treats-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tiff-s-treats-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tiff-s-treats/data-license/tiff-s-treats-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tiff-s-treats-data-license.yml
coverage:
  checked: '2026-08-05'
  detail: Tiff's Treats is a bakery-storefront and same-day cookie-delivery operator, not a software vendor; cookiedelivery.com answers HTTP 200 with the same 1457-byte SPA shell for every unmatched path (openapi.json, llms.txt, every /.well-known/ document), and api.cookiedelivery.com resolves but returns a bare IIS 404 everywhere, so there is no developer program to gate or document.
  evidence:
  - status: 200
    url: https://www.cookiedelivery.com/openapi.json
  - status: 200
    url: https://www.cookiedelivery.com/zzz-no-such-path-9f8a7b
  - status: 404
    url: https://api.cookiedelivery.com/openapi.json
  - status: 404
    url: https://developer.cookiedelivery.com/
  - status: 200
    url: https://www.cookiedelivery.com/.well-known/agent-card.json
  - status: 200
    url: https://www.cookiedelivery.com/robots.txt
  reason: not-a-software-company
  state: none
created: '2026-08-05'
description: 'Tiff''s Treats is an Austin, Texas cookie company founded in 1999 by University of Texas students Tiffany Taylor and Leon Chen, built around warm, baked-to-order cookies delivered same-day. The company operates roughly 90 bakery-storefronts across Texas and the southern and western United States, combining walk-in retail with an owned delivery fleet, an online ordering platform at cookiedelivery.com, and iOS and Android ordering apps. Alongside consumer delivery it runs a substantial corporate gifting, catering, e-gift-card and special-events business, plus an "Elites" subscription membership and a rewards program. Tiff''s Treats has raised more than $50 million in outside investment, including a $25 million round led by Morgan Stanley Expansion Capital, and counts Andy Roddick, Brooklyn Decker, Kendra Scott and Dirk Nowitzki among its investors. It is a direct-to-consumer food and delivery operator, not a software vendor: it publishes no developer portal, no public API, and
  no machine-readable API contract.'
image: https://www.cookiedelivery.com/CookieDelivery/media/img/logo_header.svg
layout: provider
modified: '2026-08-05'
name: Tiff's Treats
nav: Providers
network: true
overview: 'Tiff''s Treats is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food and Beverage, Restaurant, Delivery, and E-Commerce.


  Tiff''s Treats'' developer surface includes FAQ, support, engineering blog, and 19 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.75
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.8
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
screenshot: https://apis.io/screenshots/tiff-s-treats/tiff-s-treats-2026-09-02T163729.png
security:
- kind: domain-security
  name: Tiff's Treats Domain Security
  slug: tiff-s-treats-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tiff-s-treats
tags:
- Company
- Food and Beverage
- Restaurant
- Delivery
- E-Commerce
- Retail
- Gifting
- Consumer
- Subscription
- Loyalty
- Austin
- Texas
website: https://www.cookiedelivery.com/
---
