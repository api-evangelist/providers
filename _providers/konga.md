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
  href: https://artifacts.apis.io/konga/security/konga-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/konga-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.konga.com
- group: company
  title: ''
  type: AboutUs
  url: https://www.konga.com/content/about-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.konga.com/help
- group: other
  title: ''
  type: SellOnKonga
  url: https://www.konga.com/help/sell-on-konga
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.konga.com/content/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.konga.com/content/privacy-policy
- group: other
  title: ''
  type: KongaPay
  url: https://www.kongapay.com
- group: operate
  title: ''
  type: KongaPayFAQ
  url: https://www.kongapay.com/faq/business
- group: docs
  title: ''
  type: KongaPayDocumentation
  url: https://kpayment-org.gitbook.io/kpay-ltd
- group: docs
  title: ''
  type: KongaPayLegacyDocumentation
  url: https://kongapay.github.io/
- group: build
  title: ''
  type: KongaPayGitHub
  url: https://github.com/kongapay
- group: other
  title: ''
  type: KongaTravel
  url: https://travel.konga.com
- group: company
  title: ''
  type: KongaTravelLinkedIn
  url: https://ng.linkedin.com/company/konga-travel
- group: other
  title: ''
  type: AndroidApp
  url: https://play.google.com/store/apps/details?id=com.konga
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/app/konga-online-shopping/id1097505811
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/kongaonline
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/kongadotcom
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/kongadotcom
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/konga-com
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@kongaonline
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Konga.com
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/konga-online-shopping-limited
- group: company
  title: ''
  type: Blog
  url: https://blog.konga.com/feed/
created: '2026-05-24'
description: 'Konga is a Lagos, Nigeria-based e-commerce company founded in July 2012 and now operating as Nigeria''s leading online shopping marketplace, combining a first-party retail business with a third-party seller marketplace across consumer electronics, mobile phones, home appliances, fashion, groceries, beauty, and lifestyle categories. Konga runs a vertically integrated stack alongside its storefront: KongaPay, a Central Bank of Nigeria-licensed and NDIC-insured payments platform offering checkout, transfers, virtual accounts, multi-currency wallets, POS, bill payments, savings, and merchant payouts; Konga Travel & Tours, an IATA-certified travel agency providing flight bookings, hotels, and vacation packages; Konga Health (Medical Direct); Konga Foods/Groceries; KongaNow same-day delivery; and KXpress Logistics for nationwide fulfillment. Konga''s revenue model spans marketplace commissions, first-party retail margin, KongaPay transaction fees, logistics fees, travel agency commissions,
  and seller advertising. Konga does not operate a unified public developer program: the marketplace exposes no documented public REST API for orders, products, or sellers; KongaPay published Android, iOS, and WooCommerce SDKs and SDK docs at kongapay.github.io, but that GitHub organization was archived on July 1, 2023, and the current KPay aggregator API documentation lives at kpayment-org.gitbook.io with limited public surface area focused on POS, Web Payment Gateway, Virtual Account, and Payment Link integrations for approved merchants. As a result, Konga is profiled here as a provider index rather than as an actively documented public-API company.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/konga.png
layout: provider
modified: '2026-05-24'
name: Konga
nav: Providers
network: true
overview: 'Konga is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Marketplace, Retail, Online Shopping, and Payments.


  Konga''s developer surface includes YouTube channel, engineering blog, and 22 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.95
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - nigeria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 7.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/konga/konga-2026-06-20T184137.png
security:
- kind: domain-security
  name: Konga Domain Security
  slug: konga-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: konga
tags:
- E-Commerce
- Marketplace
- Retail
- Online Shopping
- Payments
- Fintech
- Mobile Money
- Wallets
- Point-of-Sale
- Bill Payments
- Travel
- Flights
- Hotels
- Logistics
- Delivery
- Groceries
- Health
- Nigeria
- West Africa
- Africa
website: https://www.konga.com
---
