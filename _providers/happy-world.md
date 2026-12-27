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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/happy-world/security/happy-world-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/happy-world-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getspice.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getspice.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getspice.com/terms-and-conditions
- group: start
  title: Get the SPICE app
  type: SignUp
  url: https://spice.go.link/3TFBS
- group: commercial
  href: https://artifacts.apis.io/happy-world/terms/happy-world-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/happy-world-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/happy-world/privacy/happy-world-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/happy-world-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/happy-world/eligibility/happy-world-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/happy-world-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/happy-world/data-license/happy-world-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/happy-world-data-license.yml
created: '2026-07-17'
description: Happy World operates SPICE (getspice.com), a premium lifestyle dining and rewards mobile application based in Riyadh, Saudi Arabia. SPICE lets diners discover curated partner restaurants across the Kingdom, reserve or walk in, pay their bill in-app by entering the bill number, and earn instant cashback rewards (advertised as up to 20% cashback with no caps) on every visit. The product emphasizes intelligent personalization and a hand-picked selection of the best restaurants, food, and dining experiences. Surfaced as a portfolio company of 500 Global and added to the API Evangelist network. The company is a consumer mobile-app business with no public API, developer portal, SDKs, or documented developer surface at this time; this profile captures its identity and public web properties.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/happy-world.png
layout: provider
modified: '2026-07-19'
name: Happy World
nav: Providers
network: true
overview: 'Happy World is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Dining, Restaurant, Payments, and Rewards.


  Happy World''s developer surface includes signup flow and 8 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.3
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/happy-world/happy-world-2026-07-25T220646.png
security:
- kind: domain-security
  name: Happy World Domain Security
  slug: happy-world-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: happy-world
tags:
- Company
- Dining
- Restaurant
- Payments
- Rewards
- Loyalty
- Cashback
- Mobile App
- Fintech
- Saudi Arabia
website: https://getspice.com
---
