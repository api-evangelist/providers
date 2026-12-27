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
  href: https://artifacts.apis.io/atomo-coffee/security/atomo-coffee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atomo-coffee-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/atomo-coffee/well-known/atomo-coffee-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/atomo-coffee-well-known.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://atomocoffee.com/pages/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://atomocoffee.com/pages/contact
- group: company
  title: ''
  type: Website
  url: https://atomocoffee.com/
- group: other
  href: https://artifacts.apis.io/atomo-coffee/privacy/atomo-coffee-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atomo-coffee-privacy-policy.yml
created: '2026-07-17'
description: 'Atomo Coffee is a Seattle-based food-tech company that makes beanless "molecular" coffee: it reverse-engineers the coffee bean and reconstructs the taste, aroma, and caffeine of coffee from upcycled, naturally derived plant ingredients, producing cold brew, ground, and canned products with a lower carbon and water footprint than conventional bean-grown coffee. Backed by bessemer-venture-partners and other investors, it sells direct-to-consumer through a Shopify storefront at atomocoffee.com. Atomo is a consumer packaged-goods brand and publishes no first-party developer API; this profile is maintained in the API Evangelist network as a company record. Sector: deep-tech / food-tech.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/atomo-coffee.png
layout: provider
modified: '2026-07-18'
name: Atomo Coffee
nav: Providers
network: true
overview: 'Atomo Coffee is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Deep Tech, Food Tech, Coffee, and Consumer Packaged Goods.


  Atomo Coffee''s developer surface includes support and 5 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 9.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.5
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atomo-coffee/atomo-coffee-2026-08-07T161902.png
security:
- kind: domain-security
  name: Atomo Coffee Domain Security
  slug: atomo-coffee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: atomo-coffee
tags:
- Company
- Deep Tech
- Food Tech
- Coffee
- Consumer Packaged Goods
- Sustainability
- E-Commerce
website: https://atomocoffee.com/
---
