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
- group: company
  title: ''
  type: Website
  url: https://craftcoffee.com
- group: company
  title: ''
  type: Blog
  url: https://craftcoffee.com/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://craftcoffee.com/pages/contact
- group: start
  title: ''
  type: SignUp
  url: https://craftcoffee.com/account/register
- group: start
  title: ''
  type: Login
  url: https://craftcoffee.com/account/login
- group: commercial
  title: ''
  type: Pricing
  url: https://craftcoffee.com/collections/all
- group: commercial
  title: ''
  type: TermsOfService
  url: https://craftcoffee.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://craftcoffee.com/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/craftcoffee/well-known/craftcoffee-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/craftcoffee-well-known.yml
- group: auth
  href: https://artifacts.apis.io/craftcoffee/security/craftcoffee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/craftcoffee-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/craftcoffee/terms/craftcoffee-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/craftcoffee-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/craftcoffee/privacy/craftcoffee-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/craftcoffee-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/craftcoffee/eligibility/craftcoffee-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/craftcoffee-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/craftcoffee/ai-preferences/craftcoffee-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/craftcoffee-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/craftcoffee/data-license/craftcoffee-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/craftcoffee-data-license.yml
created: '2026-07-17'
description: Craft Coffee is a direct-to-consumer specialty coffee company operating since 2011 that sources, roasts, and ships freshly roasted coffee to subscribers across the United States. Its storefront offers flexible, commitment-free coffee subscriptions plus one-off bags, gift subscriptions, and a preference-matching engine that recommends blends and single-origin coffees (Into the Black, Streetlight, Sumatra, Throwback, and more) based on customer taste. The business runs on a Shopify commerce stack with Shopify Customer Accounts for authenticated login; it is a consumer e-commerce brand and does not currently publish a public developer API, SDKs, or API documentation. Added to the API Evangelist network as a 500 Global portfolio company for ongoing discovery and enrichment.
image: https://www.craftcoffee.com/cdn/shop/files/Craft_Coffee_logo_c513151c-b0a6-4616-bca4-7bb90d7fbb45.png?height=52&v=1736786717
layout: provider
modified: '2026-07-18'
name: CraftCoffee
nav: Providers
network: true
overview: 'CraftCoffee is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Coffee, Coffee Subscription, Direct to Consumer, and E-Commerce.


  CraftCoffee''s developer surface includes engineering blog, support, signup flow, pricing, and 11 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 17.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.18
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 17.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/craftcoffee/craftcoffee-2026-08-07T163829.png
security:
- kind: domain-security
  name: CraftCoffee Domain Security
  slug: craftcoffee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: craftcoffee
tags:
- Company
- Coffee
- Coffee Subscription
- Direct to Consumer
- E-Commerce
- Food and Beverage
- Subscription Commerce
- Retail
website: https://craftcoffee.com
---
