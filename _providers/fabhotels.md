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
  href: https://artifacts.apis.io/fabhotels/security/fabhotels-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fabhotels-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.fabhotels.com
- group: company
  title: ''
  type: Blog
  url: https://www.fabhotels.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fabhotels.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fabhotels.com/terms-conditions
- group: commercial
  href: https://artifacts.apis.io/fabhotels/terms/fabhotels-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fabhotels-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fabhotels/privacy/fabhotels-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fabhotels-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fabhotels/eligibility/fabhotels-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fabhotels-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fabhotels/ai-preferences/fabhotels-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fabhotels-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fabhotels/data-license/fabhotels-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fabhotels-data-license.yml
created: '2026-07-17'
description: FabHotels is an Indian branded-budget hotel chain and online booking platform, founded in 2014 by Vaibhav Aggarwal and Adarsh Manpuria and headquartered in Gurugram. It operates a network of 1500+ standardized economy hotels across 80+ cities under the FabHotel, FabHotel Prime, and Via brands, with quality-controlled amenities such as free WiFi, air conditioning, and 24/7 security. Consumers book stays through the FabHotels website and its iOS and Android apps; the company also runs a franchise program for property owners and corporate-stay offerings, and is backed by Accel and Goldman Sachs. No public developer API, SDK, or partner integration surface is advertised — this remains a business-to-consumer travel brand rather than an API provider.
image: https://static.fabhotels.com/icons/logo_blue_220px.png
layout: provider
modified: '2026-07-19'
name: FabHotels
nav: Providers
network: true
overview: 'FabHotels is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Travel, Hospitality, and Hotels.


  FabHotels'' developer surface includes engineering blog and 9 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.67
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 10.7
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
screenshot: https://apis.io/screenshots/fabhotels/fabhotels-2026-07-25T214110.png
security:
- kind: domain-security
  name: FabHotels Domain Security
  slug: fabhotels-domain-security
  summary_line: TLSv1.2 · DMARC
slug: fabhotels
tags:
- Company
- Consumer
- Travel
- Hospitality
- Hotels
- Booking
- India
website: http://www.fabhotels.com
---
