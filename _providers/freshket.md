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
  href: https://artifacts.apis.io/freshket/security/freshket-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freshket-domain-security.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://freshket.co/blog/feed/
- group: company
  title: ''
  type: Website
  url: https://freshket.co
- group: company
  title: ''
  type: About
  url: https://freshket.co/about-us
- group: company
  title: ''
  type: Blog
  url: https://freshket.co/blog/
- group: start
  title: ''
  type: SignUp
  url: https://freshket.co/registration
- group: start
  title: ''
  type: Login
  url: https://freshket.co/admin/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://freshket.co/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://freshket.co/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://freshket.co/contact
- group: company
  title: ''
  type: Careers
  url: https://careers.freshket.co
- group: commercial
  href: https://artifacts.apis.io/freshket/terms/freshket-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/freshket-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/freshket/privacy/freshket-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/freshket-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/freshket/eligibility/freshket-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/freshket-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/freshket/data-license/freshket-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/freshket-data-license.yml
created: '2026-07-17'
description: Freshket is a Thai agri-food supply chain technology company that operates a B2B online marketplace connecting farmers and food producers directly with restaurants, hotels, catering operations, and food manufacturers. The platform uses technology to manage the fresh-produce and ingredient supply chain more efficiently and transparently, giving buyers quality ingredients at fair prices with reliable next-day delivery while giving growers better market access and pricing. Founded in Bangkok and backed by 500 Global, Freshket covers ordering, sourcing, cold-chain logistics, and account management for foodservice businesses across Thailand. It was added to the API Evangelist network as a portfolio-company lead; as of this enrichment pass Freshket publishes a customer-facing web and mobile ordering platform but no public developer API, SDKs, or documented API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/freshket.png
layout: provider
modified: '2026-10-06'
name: Freshket
nav: Providers
network: true
overview: 'Freshket is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food and Beverage, Supply Chain, Marketplace, and Agriculture.


  Freshket''s developer surface includes engineering blog, signup flow, support, and 12 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.36
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - thailand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 14.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freshket/freshket-2026-07-25T215208.png
security:
- kind: domain-security
  name: Freshket Domain Security
  slug: freshket-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: freshket
tags:
- Company
- Food and Beverage
- Supply Chain
- Marketplace
- Agriculture
- Logistics
- E-Commerce
- Food Service
- Thailand
website: https://freshket.co
---
