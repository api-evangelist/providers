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
  href: https://artifacts.apis.io/bevspot/security/bevspot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bevspot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bevspot.com/
- group: company
  title: ''
  type: Blog
  url: https://bevspot.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://bevspot.com/plans-pricing/
- group: operate
  title: ''
  type: Support
  url: https://bevspot.elevio.help/en
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bevspot.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bevspot.com/privacy-policy/
- group: start
  title: ''
  type: SignUp
  url: https://app.bevspot.com/auth/signup
- group: start
  title: ''
  type: Login
  url: https://app.bevspot.com/auth/
- group: build
  title: ''
  type: Integrations
  url: https://bevspot.com/integrations/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bevspot
- group: commercial
  href: https://artifacts.apis.io/bevspot/terms/bevspot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bevspot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bevspot/privacy/bevspot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bevspot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bevspot/eligibility/bevspot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bevspot-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bevspot/data-license/bevspot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bevspot-data-license.yml
created: '2026-07-17'
description: BevSpot is a Boston-based food and beverage inventory management platform for restaurants, bars, and hospitality groups. The web application streamlines back-of-house operations including inventory counting, ordering, invoice management, recipe and menu costing, and sales-driven analytics. BevSpot ingests point-of-sale data through integrations with more than a dozen POS systems (Toast, Square, Clover, Lightspeed, SpotOn, NCR Aloha, Upserve, Brink, Lavu, and others), plus accounting and vendor connections (QuickBooks, Microsoft Dynamics GP, Ottimate, Fintech, US Foods, Sysco). It is a portfolio company of Bain Capital Ventures. BevSpot does not currently publish a public developer API, SDK, or developer portal; this profile captures its public web, commercial, and security surface.
image: https://bevspot.com/wp-content/uploads/2020/05/cropped-favicon-192x192.png
layout: provider
modified: '2026-07-18'
name: BevSpot
nav: Providers
network: true
overview: 'BevSpot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ai Apps, Restaurant, Hospitality, and Inventory.


  BevSpot''s developer surface includes engineering blog, pricing, support, signup flow, and 11 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 15.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.69
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bevspot/bevspot-2026-07-25T202824.png
security:
- kind: domain-security
  name: BevSpot Domain Security
  slug: bevspot-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bevspot
tags:
- Company
- Ai Apps
- Restaurant
- Hospitality
- Inventory
- Food and Beverage
- Point-of-Sale
- Analytics
- Software-as-a-Service
website: https://bevspot.com/
---
