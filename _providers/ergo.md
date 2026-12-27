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
  href: https://artifacts.apis.io/ergo/security/ergo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ergo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ergooffers.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ergooffers.com/legal/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.ergooffers.com/#faqs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ergo-offers
- group: other
  title: ''
  type: AppStore
  url: https://apps.shopify.com/ergo
created: '2026-07-17'
description: 'Ergo (ergo Offers, Inc.) is a New York-based e-commerce pricing company that lets online shoppers name their own price. Its flagship product is a Shopify app that adds a "Make an Offer with ergo" button to product pages: a customer submits the price they are willing to pay and how long they are willing to wait, and the merchant accepts or rejects the offer from a backend dashboard. Beyond bartering, Ergo captures true willingness-to-pay data and turns it into pricing analytics and a price-discovery and optimization tool, helping retailers clear excess inventory and reduce blanket discounting. Founded and led by CEO Claire Stepanek (previously supply chain at Apple), Ergo raised a $1.5M pre-seed round in October 2023 led by Anthemis with Wischoff Ventures. Ergo does not currently publish a public developer API; this profile captures its company identity.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ergo.png
layout: provider
modified: '2026-07-19'
name: Ergo
nav: Providers
network: true
overview: 'Ergo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Retail, Pricing, and Shopify.


  Ergo''s developer surface includes support and 5 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.89
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 2.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ergo Domain Security
  slug: ergo-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ergo
tags:
- Company
- E-Commerce
- Retail
- Pricing
- Shopify
- Analytics
- Merchandising
- Pricing Optimization
website: https://www.ergooffers.com/
---
