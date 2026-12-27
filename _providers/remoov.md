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
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.remoovit.com/feed/
- group: company
  title: ''
  type: Website
  url: https://remoovit.com
- group: company
  title: ''
  type: Blog
  url: https://blog.remoovit.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://remoovit.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://help.remoovit.com/support/home
- group: start
  title: ''
  type: SignUp
  url: https://remoovit.com/your-quote
- group: start
  title: ''
  type: Login
  url: https://remoovit.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://remoovit.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://remoovit.com/privacy
- group: auth
  href: https://artifacts.apis.io/remoov/security/remoov-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remoov-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/remoov/terms/remoov-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/remoov-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/remoov/privacy/remoov-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/remoov-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/remoov/eligibility/remoov-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/remoov-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/remoov/data-license/remoov-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/remoov-data-license.yml
created: '2026-07-17'
description: Remoov is a San Francisco-based full-service removal, resale, donation, and recycling company that helps households and businesses declutter by picking up unwanted furniture and goods, then reselling them on consignment (via reperch.com), donating them to charities, or recycling them responsibly. Customers schedule a pickup, receive a quote, and earn a share of resale proceeds. Remoov also serves realtors, stagers, property managers, and living communities as partners. Backed by 500 Global. This profile was added to the API Evangelist network as a portfolio lead; Remoov publishes a consumer web app and help desk but no public developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/remoov.png
layout: provider
modified: '2026-10-06'
name: Remoov
nav: Providers
network: true
overview: 'Remoov is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Junk Removal, Furniture Resale, Consignment, and Recycling.


  Remoov''s developer surface includes engineering blog, pricing, support, signup flow, and 10 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.9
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
  previous_composite: 15.9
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
screenshot: https://apis.io/screenshots/remoov/remoov-2026-09-02T153356.png
security:
- kind: domain-security
  name: Remoov Domain Security
  slug: remoov-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: remoov
tags:
- Company
- Junk Removal
- Furniture Resale
- Consignment
- Recycling
- Donation
- Home Services
- Decluttering
- Moving
- Sustainability
website: https://remoovit.com
---
