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
  url: https://playershealth.com/
- group: operate
  title: ''
  type: Support
  url: https://playershealth.com/support
- group: company
  title: ''
  type: Blog
  url: https://playershealth.com/resources
- group: start
  title: ''
  type: SignUp
  url: https://phquote.com/quote/apply
- group: commercial
  title: ''
  type: TermsOfService
  url: https://playershealth.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://playershealth.com/privacy
- group: auth
  href: https://artifacts.apis.io/players-health/security/players-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/players-health-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/players-health/terms/players-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/players-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/players-health/privacy/players-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/players-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/players-health/eligibility/players-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/players-health-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/players-health/data-license/players-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/players-health-data-license.yml
created: '2026-07-17'
description: Player's Health is an insurance and athlete-safety technology company founded in 2016 and based in Minneapolis, Minnesota, serving youth sports organizations, fitness facilities, schools, and collegiate athletic programs. The platform combines specialty insurance products (general liability, sexual abuse and molestation liability, accident medical, directors and officers, equipment and property, cyber, and employee benefits) with athlete-safety and risk-management tooling including coach credentialing and background checks, injury and incident reporting, investigations, mental-health support, and training. Player's Health operates login-gated web portals for claims, certificates of insurance, and safety/compliance (SafetyHub) rather than a public developer API. It is a Techstars-backed company surfaced through the API Evangelist network and profiled here for discovery.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/players-health.png
layout: provider
modified: '2026-07-20'
name: Player's Health
nav: Providers
network: true
overview: 'Player''s Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Sports, and Youth Sports.


  Player''s Health''s developer surface includes support, engineering blog, signup flow, and 8 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 16.6
      score: 3.0
      weight: 0.15
    base: 8.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.06
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/players-health/players-health-2026-09-02T151451.png
security:
- kind: domain-security
  name: Player's Health Domain Security
  slug: players-health-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: players-health
tags:
- Company
- Insurance
- Insurtech
- Sports
- Youth Sports
- Athlete Safety
- Risk Management
- Compliance
- Background Screening
website: https://playershealth.com/
---
