---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    mcp_server: platform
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
  score: 4.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Huel US customer forum at discourse.huel.com runs Discourse 2026.8.0 and therefore serves the standard Discourse REST API on a Huel-controlled host. Anonymous GET requests to /site.json, /categori
  name: Huel Community API (Discourse)
  slug: community
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://huel.com/
- group: company
  title: ''
  type: About
  url: https://huel.com/pages/about-us
- group: operate
  title: ''
  type: Support
  url: https://huel.com/pages/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://huel.com/pages/faq
- group: operate
  title: ''
  type: Community
  url: https://discourse.huel.com/
- group: company
  title: ''
  type: Blog
  url: https://huel.com/pages/journal
- group: commercial
  title: ''
  type: TermsOfService
  url: https://huel.com/pages/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://huel.com/pages/privacy-policy
- group: other
  title: ''
  type: Accessibility
  url: https://huel.com/pages/accessibility-policy
- group: start
  title: ''
  type: SignUp
  url: https://huel.com/account/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/huel-global
- group: company
  title: ''
  type: Careers
  url: https://careers.huel.com/jobs
- group: company
  title: ''
  type: Press
  url: https://huel.com/pages/press-coverage
- group: other
  title: ''
  type: Sustainability
  url: https://huel.com/pages/sustainability-page
- group: build
  href: https://artifacts.apis.io/huel/packages/huel-packages.yml
  title: ''
  type: Packages
  url: packages/huel-packages.yml
- group: auth
  href: https://artifacts.apis.io/huel/authentication/huel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/huel-authentication.yml
- group: auth
  href: https://artifacts.apis.io/huel/security/huel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/huel-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/huel/llms/huel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/huel-llms.txt
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/huel_stock/
- group: commercial
  href: https://artifacts.apis.io/huel/terms/huel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/huel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/huel/privacy/huel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/huel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/huel/eligibility/huel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/huel-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/huel/ai-preferences/huel-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/huel-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/huel/data-license/huel-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/huel-data-license.yml
created: '2026-08-01'
description: 'Huel (a contraction of "Human Fuel") is a British nutritionally-complete food company founded in June 2015 by Julian Hearn with nutritionist James Collier, headquartered in Tring, Hertfordshire, and operating offices in the UK, US and Europe. It sells plant-based, nutritionally complete powders, ready-to-drink shakes, hot and savoury instant meals, bars and supplements direct to consumers in more than 100 countries, reporting GBP 214 million of revenue in FY2024. Danone SA agreed to acquire Huel in March 2026 in a deal reported at roughly EUR 1 billion / USD 1.1 billion. Huel is a direct-to-consumer commerce and subscription business, not an API provider: it publishes no developer portal, no API documentation and no machine-readable API contract. Its storefront runs as a Next.js application on Vercel in front of a Shopify commerce backend; the only anonymously callable machine-readable surface observed on a Huel-controlled host is the standard Discourse platform REST API served
  by its North American customer community at discourse.huel.com.'
image: https://cdn.huel.io/favicons/android-icon-192x192.png
layout: provider
mcp_servers:
- description: Remote MCP server at checkout.huel.com over HTTP; 13 tools listed.
  name: Huel MCP Server
  slug: huel
modified: '2026-08-01'
name: Huel
nav: Providers
network: true
overview: 'Huel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food and Beverage, Nutrition, Consumer Packaged Goods, and Direct to Consumer.


  Huel''s developer surface includes support, engineering blog, signup flow, authentication, and 20 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 20.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.68
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 76.7
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 20.7
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/huel/huel-2026-08-07T170354.png
security:
- kind: authentication
  name: Huel Authentication
  slug: huel-authentication
  summary_line: none/apiKey · 3 schemes
- kind: domain-security
  name: Huel Domain Security
  slug: huel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: huel
tags:
- Company
- Food and Beverage
- Nutrition
- Consumer Packaged Goods
- Direct to Consumer
- E-Commerce
- Subscription Commerce
- Health and Wellness
- Retail
- United Kingdom
website: https://huel.com/
---
