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
  type: Blog
  url: https://giftr.my/blogs/giftrlogy
- group: company
  title: ''
  type: BlogRSS
  url: https://giftr.my/blogs/giftrlogy.atom
- group: auth
  href: https://artifacts.apis.io/helprnow/security/helprnow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helprnow-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/helprnow/well-known/helprnow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/helprnow-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://giftr.my
- group: start
  title: ''
  type: Login
  url: https://giftr.my/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://giftr.my/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://giftr.my/policies/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/helprnow/terms/helprnow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/helprnow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/helprnow/privacy/helprnow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/helprnow-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/helprnow/eligibility/helprnow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/helprnow-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/helprnow/data-license/helprnow-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/helprnow-data-license.yml
created: '2026-07-17'
description: HelprNow (operating as Giftr, by Helpr Asia) is Malaysia's leading online gift marketplace, helping people improve relationships with loved ones through a seamless gifting experience. It delivers flowers, cakes, balloons, chocolates, personalised gifts, hampers and gift cards with same-day and nationwide delivery options. The storefront runs on Shopify (helpr-asia.myshopify.com), so its public technical surface is a consumer commerce site rather than a developer API program; the only machine-discoverable interfaces are Shopify's customer-account OAuth2/OpenID Connect endpoints served under giftr.my/.well-known/. Backed by 500 Global; profiled in the API Evangelist network as a portfolio lead.
image: https://cdn.shopify.com/s/files/1/1428/2106/files/Giftr_Logo_Social_Media_Sharing_-_1200_X_628.jpg?v=1624515691
layout: provider
modified: '2026-10-06'
name: HelprNow
nav: Providers
network: true
overview: 'HelprNow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gifting, E-Commerce, Retail, and Marketplace.


  HelprNow''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 14.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.1
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - malaysia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 14.1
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
screenshot: https://apis.io/screenshots/helprnow/helprnow-2026-08-07T170108.png
security:
- kind: domain-security
  name: HelprNow Domain Security
  slug: helprnow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: helprnow
tags:
- Company
- Gifting
- E-Commerce
- Retail
- Marketplace
- Malaysia
- Shopify
- Flowers
website: https://giftr.my
---
