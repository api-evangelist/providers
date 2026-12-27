---
access_model:
  confidence: high
  label: Enterprise sales only
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://www.luckycart.com/en/contact
  - https://github.com/lucky-cart/luckycart-js-sdk#initialization
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 4.9
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: 'The core Lucky Cart API. POST /cart/ticket submits a validated shopping cart — cart identifier, shopper identifier, gross and net amounts, and product lines — and Lucky Cart determines whether a game '
  name: Lucky Cart Core API
  slug: core-api
- description: Event ingest for shopper behaviour on a retailer storefront. A single POST /event endpoint accepts {shopperId, siteKey, eventName, payload}, where eventName is a Lucky Cart event such as pageViewed or
  name: Lucky Cart Shopper Events API
  slug: shopper-events-api
- description: Returns the set of Lucky Cart experiences currently available to a given shopper. GET /experiences takes shopperId, siteKey and an experienceType filter as query parameters and answers with the experi
  name: Lucky Cart Shopper Experience API
  slug: shopper-experience-api
- description: Grants access to the gamified post-purchase experiences a shopper has earned. GET /game-experiences-access takes shopperId, siteKey and a count parameter capping how many experiences to return, and an
  name: Lucky Cart Game Experience API
  slug: game-experience-api
- description: Selects and returns the promotional banner to render for a given page context. The route encodes the whole selection key in the path — /{siteKey}/{shopper}/banner/{platform}/ {pageType}/{format} for a
  name: Lucky Cart Displayer API
  slug: displayer-api
- description: The promo-matching and creative-delivery host used by the JavaScript SDK. It serves the same banner selection routes as the displayer — /{siteKey}/{shopper}/banner|banners/{subset}/ {pageType}/{format
  name: Lucky Cart Promo Matching API
  slug: promo-matching-api
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/lucky-cart/security/lucky-cart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lucky-cart-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.luckycart.com/
- group: operate
  title: ''
  type: Support
  url: https://www.luckycart.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.luckycart.com/actualites
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.luckycart.com/politique-de-confidentialite
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.luckycart.com/mentions-legales
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lucky-cart
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/lucky-cart/luckycart-js-sdk#readme
- group: start
  title: ''
  type: Login
  url: https://app.luckycart.com/
- group: build
  href: https://artifacts.apis.io/lucky-cart/packages/lucky-cart-packages.yml
  title: ''
  type: Packages
  url: packages/lucky-cart-packages.yml
- group: build
  href: https://artifacts.apis.io/lucky-cart/packages/lucky-cart-packages.yml
  title: ''
  type: SDKs
  url: packages/lucky-cart-packages.yml
- group: auth
  href: https://artifacts.apis.io/lucky-cart/authentication/lucky-cart-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lucky-cart-authentication.yml
- group: design
  href: https://artifacts.apis.io/lucky-cart/conventions/lucky-cart-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lucky-cart-conventions.yml
- group: design
  href: https://artifacts.apis.io/lucky-cart/components/lucky-cart-components.yml
  title: ''
  type: Components
  url: components/lucky-cart-components.yml
- group: design
  href: https://artifacts.apis.io/lucky-cart/conformance/lucky-cart-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lucky-cart-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.luckycart.com/en/certifications
- group: design
  href: https://artifacts.apis.io/lucky-cart/lifecycle/lucky-cart-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lucky-cart-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/lucky-cart/plans/lucky-cart-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lucky-cart-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lucky-cart/rate-limits/lucky-cart-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lucky-cart-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/lucky-cart/llms/lucky-cart-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lucky-cart-llms.txt
- group: commercial
  href: https://artifacts.apis.io/lucky-cart/terms/lucky-cart-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lucky-cart-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lucky-cart/privacy/lucky-cart-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lucky-cart-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lucky-cart/compliance/lucky-cart-compliance.yml
  title: ''
  type: Attestations
  url: compliance/lucky-cart-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/lucky-cart/data-license/lucky-cart-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lucky-cart-data-license.yml
created: '2026-07-17'
description: 'Lucky Cart is a French MarTech company specializing in retail media and smart commerce for grocery and consumer-goods retailers. It combines first-party transactional data with e-retail media, machine learning, and AI to power personalized shopper engagement, gamified promotions, and the monetization of retailer audiences at scale. Lucky Cart works with major French grocery retailers and CPG brands to activate transactional data into targeted advertising, loyalty, and measurable campaigns. Its integration surface is a set of HTTP APIs consumed through three first-party SDKs published on GitHub — a shopper-event ingest, a promotional banner displayer, a cart-to-ticket endpoint that mints the post-purchase game, and a hosted game experience. Lucky Cart publishes no OpenAPI, no developer portal and no self-service signup: API keys are issued manually by its integration team to contracted retailers, and its Help Centre is access-restricted.'
image: https://cdn.prod.website-files.com/68c2baa88e31954e039031a7/68d2e246b13b0428fe573013_lucky-cart-share.avif
layout: provider
modified: '2026-08-12'
name: Lucky Cart
nav: Providers
network: true
overview: 'Lucky Cart is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail Media, MarTech, E-Commerce, and Advertising.


  Lucky Cart''s developer surface includes support, engineering blog, documentation, authentication, and 20 more developer resources.'
plans:
- name: Lucky Cart Plans Pricing
  plan_count: 0
  slug: lucky-cart-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Lucky Cart Rate Limits
  slug: lucky-cart-rate-limits
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    base: 26.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.94
  coverage:
    artifact_dirs: 20
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 71.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 27.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lucky-cart/lucky-cart-2026-07-25T225646.png
security:
- kind: authentication
  name: Lucky Cart Authentication
  slug: lucky-cart-authentication
  summary_line: apiKey/custom-hmac-signature · 3 schemes
- kind: domain-security
  name: Lucky Cart Domain Security
  slug: lucky-cart-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lucky-cart
tags:
- Company
- Retail Media
- MarTech
- E-Commerce
- Advertising
- Personalization
- Loyalty
- Consumer Packaged Goods
- Grocery
- Promotions
- Gamification
- Shopper Marketing
- First-Party Data
- France
website: https://www.luckycart.com/
---
