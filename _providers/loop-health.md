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
  href: https://artifacts.apis.io/loop-health/security/loop-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loop-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.loophealth.com/
- group: company
  title: ''
  type: About
  url: https://www.loophealth.com/our-story
- group: company
  title: ''
  type: Careers
  url: https://www.loophealth.com/careers
- group: company
  title: ''
  type: Blog
  url: https://www.loophealth.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.loophealth.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.loophealth.com/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/loop-health/terms/loop-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/loop-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/loop-health/privacy/loop-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/loop-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/loop-health/eligibility/loop-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/loop-health-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/loop-health/data-license/loop-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/loop-health-data-license.yml
created: '2026-07-17'
description: Loop Health is an India-based health assurance and group insurance company, founded in 2018 by Mayank Kale and Amrit Singh and headquartered in Pune. It combines traditional group hospitalization insurance with unlimited primary care, telemedicine, wellness programs, mental-health counseling, and an Employee Assistance Program, delivered to employers and their teams through asset-light clinics and a member app. Backed by General Catalyst, Elevation Capital and Y Combinator, Loop serves 1,250+ companies and 950,000+ members across India. This profile was surfaced as a General Catalyst portfolio company; as of this enrichment pass Loop Health publishes no public developer portal, API documentation, or machine-readable API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/loop-health.png
layout: provider
modified: '2026-07-20'
name: Loop Health
nav: Providers
network: true
overview: 'Loop Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Insurance, Insurance, Healthcare, and Employee Benefits.


  Loop Health''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.21
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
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
  previous_composite: 10.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/loop-health/loop-health-2026-07-25T225525.png
security:
- kind: domain-security
  name: Loop Health Domain Security
  slug: loop-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: loop-health
tags:
- Company
- Health Insurance
- Insurance
- Healthcare
- Employee Benefits
- Health Assurance
- Telehealth
- Insurtech
- India
website: https://www.loophealth.com/
---
