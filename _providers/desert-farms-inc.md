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
  url: https://desertfarms.com
- group: company
  title: ''
  type: Blog
  url: https://desertfarms.com/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://desertfarms.com/pages/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://desertfarms.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://desertfarms.com/policies/terms-of-service
- group: auth
  href: https://artifacts.apis.io/desert-farms-inc/security/desert-farms-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/desert-farms-inc-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/desert-farms-inc/well-known/desert-farms-inc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/desert-farms-inc-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/desert-farms-inc/terms/desert-farms-inc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/desert-farms-inc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/desert-farms-inc/privacy/desert-farms-inc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/desert-farms-inc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/desert-farms-inc/eligibility/desert-farms-inc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/desert-farms-inc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/desert-farms-inc/ai-preferences/desert-farms-inc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/desert-farms-inc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/desert-farms-inc/data-license/desert-farms-inc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/desert-farms-inc-data-license.yml
created: '2026-07-17'
description: Desert Farms Inc. is a direct-to-consumer camel milk brand founded in 2013 by Walid Abdul-Wahab and headquartered in Santa Monica, California. The company sources 100% pure camel milk from a network of small family-owned camel dairies across the United States and sells raw and pasteurized camel milk, frozen and powdered camel milk, plus camel-milk-based soaps and skincare, direct to consumers through its Shopify storefront at desertfarms.com and through select retail grocers. Backed by 500 Global, Desert Farms is a consumer packaged goods and e-commerce company rather than an API provider; it exposes no first-party developer API. Its public web surface runs on Shopify, whose Customer Account API OpenID Connect discovery documents are served on the storefront domain for customer login. This profile was added to the API Evangelist network as a portfolio-lead stub and enriched with the domain-security, well-known, and site link-property signals that are genuinely present.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/desert-farms-inc.png
layout: provider
modified: '2026-07-18'
name: DESERT FARMS
nav: Providers
network: true
overview: 'DESERT FARMS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Camel Milk, Consumer Packaged Goods, E-Commerce, and Food and Beverage.


  DESERT FARMS''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.34
  coverage:
    artifact_dirs: 11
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.3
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
screenshot: https://apis.io/screenshots/desert-farms-inc/desert-farms-inc-2026-08-07T164306.png
security:
- kind: domain-security
  name: DESERT FARMS Domain Security
  slug: desert-farms-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: desert-farms-inc
tags:
- Company
- Camel Milk
- Consumer Packaged Goods
- E-Commerce
- Food and Beverage
- Direct to Consumer
- Shopify
- Retail
website: https://desertfarms.com
---
