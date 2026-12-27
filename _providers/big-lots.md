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
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/big-lots/security/big-lots-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/big-lots-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/big-lots
- group: company
  title: ''
  type: Website
  url: https://www.biglots.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://biglots.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://biglots.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://biglots.com/faq/
- group: operate
  title: ''
  type: Contact
  url: https://biglots.com/contact-us/
- group: company
  title: ''
  type: About
  url: https://biglots.com/about-us/
- group: company
  title: ''
  type: Careers
  url: https://biglots.com/jobs/
- group: commercial
  href: https://artifacts.apis.io/big-lots/terms/big-lots-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/big-lots-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/big-lots/privacy/big-lots-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/big-lots-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/big-lots/eligibility/big-lots-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/big-lots-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/big-lots/ai-preferences/big-lots-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/big-lots-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/big-lots/data-license/big-lots-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/big-lots-data-license.yml
coverage:
  checked: '2026-09-17'
  detail: Big Lots is a closeout discount retailer whose relaunched biglots.com is a WordPress marketing site (weekly ad, store locator, departments) that 404s on every developer, API, OpenAPI, agent-card and llms.txt path, blocks its own /wp-json/ index with a 403, points vendors at Word-document routing guides on vwstores.com rather than an EDI or supplier API, and api./developer./help.biglots.com no longer resolve.
  evidence:
  - status: 404
    url: https://biglots.com/developers
  - status: 404
    url: https://biglots.com/openapi.json
  - status: 404
    url: https://biglots.com/.well-known/agent-card.json
  - status: 404
    url: https://biglots.com/llms.txt
  - status: 403
    url: https://biglots.com/wp-json/
  reason: not-a-software-company
  state: none
created: '2025-01-01'
description: Big Lots is a discount retailer offering a wide assortment of brand-name closeout merchandise including furniture, food, consumables, seasonal products, soft home, hard home, and electronics. Big Lots operated hundreds of stores across the United States. Big Lots filed for Chapter 11 in September 2024; a planned sale to Nexus Capital Management fell through, and in January 2025 Gordon Brothers Retail Partners acquired the company's assets and sold the Big Lots brand, up to 400 stores and distribution centers to Variety Wholesalers, which relaunched biglots.com in 2026. Big Lots publishes no developer program, API, SDK or machine-readable contract.
features:
- description: Brand-name products purchased as closeout lots at below-market prices.
  name: Closeout Merchandise
- description: Large selection of furniture, rugs, and decorative accessories.
  name: Furniture and Home Decor
- description: Discounted food, beverages, and consumable household products.
  name: Food and Consumables
- description: Holiday and seasonal merchandise at discount prices.
  name: Seasonal Products
- description: Customer loyalty program offering rewards and personalized offers.
  name: BIG Rewards Loyalty Program
- description: E-commerce platform with ship-to-store and home delivery options.
  name: Online Shopping
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/big-lots.png
layout: provider
modified: '2026-09-17'
name: Big Lots
nav: Providers
network: true
overview: 'Big Lots is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Retail, Discounts, Consumer Goods, E-Commerce, and Closeout.


  Big Lots'' developer surface includes support and 13 more developer resources.'
press:
- date: ''
  title: I think AI is confused - that's BIG LOTS🤦‍♀️🤦‍♀️
  url: https://www.facebook.com/groups/552120983463431/posts/1324936509515204/
- date: ''
  title: Manhattan Archives
  url: https://coresight.com/coresight_100_type/manhattan/
- date: ''
  title: Big Lots Closes Strategic Deal With Gordon Brothers
  url: https://www.mytotalretail.com/article/big-lots-closes-strategic-deal-with-gordon-brothers-saving-200-to-400-stores/
- date: ''
  title: Big Lots, Inc. News and Press Releases
  url: https://www.prnewswire.com/news/big-lots%2C-inc./
- date: ''
  title: Big Lots Says Previously Announced Sale Has Fallen ...
  url: https://www.pymnts.com/news/retail/2024/big-lots-says-previously-announced-sale-has-fallen-through/
random_paper: 1
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.04
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/big-lots/big-lots-2026-06-20T173227.png
security:
- kind: domain-security
  name: Big Lots Domain Security
  slug: big-lots-domain-security
  summary_line: TLSv1.3 · DMARC
slug: big-lots
tags:
- Retail
- Discounts
- Consumer Goods
- E-Commerce
- Closeout
- Bankruptcy
- Fortune 500
use_cases:
- description: Consumers seeking value pricing on home goods, furniture, and food.
  name: Discount Retail Shopping
- description: Understanding closeout retail purchasing and inventory management models.
  name: Closeout Procurement
- description: Analyzing discount retail sector trends and competitive positioning.
  name: Retail Market Analysis
website: https://www.biglots.com
---
