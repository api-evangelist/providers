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
  type: Website
  url: https://tripitaca.com
- group: start
  title: ''
  type: SignUp
  url: https://tripitaca.com/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://tripitaca.com/business/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tripitaca.com/terms-condition
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tripitaca.com/privacy
- group: auth
  href: https://artifacts.apis.io/tripitaca-inc/security/tripitaca-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tripitaca-inc-domain-security.yml
- group: other
  href: https://artifacts.apis.io/tripitaca-inc/eligibility/tripitaca-inc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tripitaca-inc-eligibility.yml
created: '2026-07-17'
description: Tripitaca is a Kenya-based travel and hospitality booking marketplace where travelers get the best deals when they travel and where property owners list their properties. The platform lets travelers receive offers from hosts and hotels, while hosts create curated packages and special offers, see travelers interested in their area, and make them offers. Coverage spans destinations including Nairobi, Mombasa, Nakuru, Kisumu, and Maasai Mara safari experiences. Backed by 500 Global.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tripitaca-inc.png
layout: provider
modified: '2026-07-21'
name: Tripitaca
nav: Providers
network: true
overview: 'Tripitaca is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Hospitality, Booking, and Marketplace.


  Tripitaca''s developer surface includes signup flow, pricing, and 5 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 9.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.87
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - kenya
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 7.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tripitaca-inc/tripitaca-inc-2026-09-02T164256.png
security:
- kind: domain-security
  name: Tripitaca Domain Security
  slug: tripitaca-inc-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: tripitaca-inc
tags:
- Company
- Travel
- Hospitality
- Booking
- Marketplace
- Hotels
- Africa
- Kenya
website: https://tripitaca.com
---
