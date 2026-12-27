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
  href: https://artifacts.apis.io/2ulaundry/security/2ulaundry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/2ulaundry-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://2ulaundry.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.2ulaundry.com/laundry-service-prices/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.2ulaundry.com/residential-commercial-what-to-expect/
- group: operate
  title: ''
  type: Support
  url: https://www.2ulaundry.com/support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.2ulaundry.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.2ulaundry.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.2ulaundry.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.2ulaundry.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/2ulaundry
- group: commercial
  href: https://artifacts.apis.io/2ulaundry/terms/2ulaundry-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/2ulaundry-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/2ulaundry/privacy/2ulaundry-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/2ulaundry-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/2ulaundry/eligibility/2ulaundry-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/2ulaundry-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/2ulaundry/data-license/2ulaundry-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/2ulaundry-data-license.yml
created: '2026-07-17'
description: 2ULaundry is a laundry and dry cleaning pickup-and-delivery service headquartered in Charlotte, North Carolina and backed by Techstars. Customers schedule pickups through a mobile app, leave color-coded bags at their door, and receive cleaned items back within one to two business days. Services include residential wash-and-fold, delicate garment care, dry cleaning, and household linens, plus commercial laundry solutions for Airbnbs, spas, gyms, salons, and healthcare facilities. The company operates its own processing facilities and a fleet-based delivery network across its Southeast US markets. This API Evangelist profile was surfaced from the Techstars portfolio and enriched; 2ULaundry is a consumer service company and publishes no public developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/2ulaundry.png
layout: provider
modified: '2026-07-17'
name: 2ULaundry
nav: Providers
network: true
overview: '2ULaundry is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Laundry, Dry Cleaning, Delivery, and Logistics.


  2ULaundry''s developer surface includes pricing, getting-started guide, support, engineering blog, and 10 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.0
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
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 16.0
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
screenshot: https://apis.io/screenshots/2ulaundry/2ulaundry-2026-07-25T181138.png
security:
- kind: domain-security
  name: 2ULaundry Domain Security
  slug: 2ulaundry-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: 2ulaundry
tags:
- Company
- Laundry
- Dry Cleaning
- Delivery
- Logistics
- Consumer Services
- On-Demand
website: https://2ulaundry.com/
---
