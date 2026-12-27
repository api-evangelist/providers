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
  url: https://www.boxgreen.co
- group: company
  title: ''
  type: Blog
  url: https://www.boxgreen.co/blogs/the-pantry
- group: operate
  title: ''
  type: Support
  url: https://www.boxgreen.co/pages/faq
- group: start
  title: ''
  type: SignUp
  url: https://www.boxgreen.co/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.boxgreen.co/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.boxgreen.co/pages/privacy-policy
- group: agent
  href: https://artifacts.apis.io/boxgreen/well-known/boxgreen-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/boxgreen-well-known.yml
- group: auth
  href: https://artifacts.apis.io/boxgreen/security/boxgreen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boxgreen-domain-security.yml
- group: other
  href: https://artifacts.apis.io/boxgreen/privacy/boxgreen-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/boxgreen-privacy-policy.yml
created: '2026-07-17'
description: BoxGreen (BoxGreen Pte. Ltd., incorporated 2014 in Singapore) is a Certified B Corporation and social enterprise selling all-natural, individually packaged healthy snacks direct to consumers and to businesses. Its consumer offering is a Shopify-based e-commerce store with build-your-own snack boxes, curated collections (nut mixes, crunchies, vegan and gluten-free ranges), gift and party packs, and a subscription delivery model; its B2B side covers corporate gifting, office pantry supply, and cashless healthy-snack vending machines. Every BoxGreen snack is packed in prison by beneficiaries of Singapore's Yellow Ribbon Project to build skills and employability. Surfaced as a 500 Global portfolio company, BoxGreen publishes no first-party API or developer program; the only machine-readable surface on its domain is Shopify's New Customer Accounts OIDC/OAuth discovery.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/boxgreen.png
layout: provider
modified: '2026-07-18'
name: BoxGreen
nav: Providers
network: true
overview: 'BoxGreen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthy Snacks, E-Commerce, Consumer Packaged Goods, and Subscription.


  BoxGreen''s developer surface includes engineering blog, support, signup flow, and 6 more developer resources.'
random_paper: 18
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
    artifact_dirs: 8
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
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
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
screenshot: https://apis.io/screenshots/boxgreen/boxgreen-2026-08-07T162734.png
security:
- kind: domain-security
  name: BoxGreen Domain Security
  slug: boxgreen-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: boxgreen
tags:
- Company
- Healthy Snacks
- E-Commerce
- Consumer Packaged Goods
- Subscription
- Corporate Gifting
- Social Enterprise
- B Corporation
- Food and Beverage
- Singapore
website: https://www.boxgreen.co
---
