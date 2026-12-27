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
  href: https://artifacts.apis.io/cado-gifts-inc/security/cado-gifts-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cado-gifts-inc-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/cado-gifts-inc/well-known/cado-gifts-inc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cado-gifts-inc-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://cadogifting.com
- group: company
  title: ''
  type: Blog
  url: https://cadogifting.com/en-ae/blogs/blogs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cadogifting.com/en-ae/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cadogifting.com/en-ae/policies/terms-of-service
- group: start
  title: ''
  type: Login
  url: https://cadogifting.com/en-ae/account/login
- group: commercial
  href: https://artifacts.apis.io/cado-gifts-inc/terms/cado-gifts-inc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cado-gifts-inc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cado-gifts-inc/privacy/cado-gifts-inc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cado-gifts-inc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cado-gifts-inc/eligibility/cado-gifts-inc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cado-gifts-inc-eligibility.yml
created: '2026-07-17'
description: Cado Gifts, Inc. (CADO Gifting) is a luxury and corporate gifting company operating a Shopify-hosted direct-to-consumer storefront at cadogifting.com, serving the UAE and international markets with curated executive, host, and occasion gift collections plus a corporate/bulk gifting program. The business runs on Shopify (customer accounts, checkout, and blog/journal content) rather than a first-party public API; it was surfaced as a portfolio company of 500 Global and added to the API Evangelist network for enrichment. No developer program, OpenAPI, or public API documentation is published; the only machine surface discovered is Shopify's Customer Account OIDC/OAuth well-known documents served under the store's own host.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cado-gifts-inc.png
layout: provider
modified: '2026-07-18'
name: Cado Gifts
nav: Providers
network: true
overview: 'Cado Gifts is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gifts, Corporate Gifting, Luxury Goods, and E-Commerce.


  Cado Gifts'' developer surface includes engineering blog and 9 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 13.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.68
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 13.7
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
screenshot: https://apis.io/screenshots/cado-gifts-inc/cado-gifts-inc-2026-08-07T162901.png
security:
- kind: domain-security
  name: Cado Gifts Domain Security
  slug: cado-gifts-inc-domain-security
  summary_line: TLSv1.3 · HSTS
slug: cado-gifts-inc
tags:
- Company
- Gifts
- Corporate Gifting
- Luxury Goods
- E-Commerce
- Retail
- Shopify
- United Arab Emirates
website: https://cadogifting.com
---
