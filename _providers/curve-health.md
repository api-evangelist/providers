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
  href: https://artifacts.apis.io/curve-health/security/curve-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/curve-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.curvehealth.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.curvehealth.com/
- group: operate
  title: ''
  type: Support
  url: https://www.curvehealth.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.curvehealth.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.curvehealth.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.curvehealth.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/curve-health/terms/curve-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/curve-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/curve-health/privacy/curve-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/curve-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/curve-health/eligibility/curve-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/curve-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/curve-health/ai-preferences/curve-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/curve-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/curve-health/data-license/curve-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/curve-health-data-license.yml
created: '2026-07-17'
description: Curve Health is a New York City-based digital health technology company, founded in 2020, that delivers a virtual care and telemedicine platform purpose-built for skilled nursing facilities (SNFs) and senior care. The platform unifies telemedicine, a health information exchange, predictive analytics, and smart billing into a single system so nurses, physicians, behavioral health providers, and facility operators can deliver care in place and reduce avoidable hospital transfers. Curve Health reports enabling 150,000+ remote care visits and an 80% reduction in hospitalizations for partner facilities, and is backed by Lightspeed Venture Partners and Morningside. This API Evangelist profile tracks the company's public web and product-documentation surface; Curve Health does not currently publish a public developer API, developer portal, or OpenAPI definition.
image: https://cdn.prod.website-files.com/5f629cb2a33e3901e5aeedaa/5f83b8b2dc69f8d4f4c6701c_GettyImages-1245043786.jpg
layout: provider
modified: '2026-07-18'
name: Curve Health
nav: Providers
network: true
overview: 'Curve Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Telehealth, and Digital Health.


  Curve Health''s developer surface includes documentation, support, engineering blog, and 9 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 12.1
      score: 6.0
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.69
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/curve-health/curve-health-2026-07-25T210958.png
security:
- kind: domain-security
  name: Curve Health Domain Security
  slug: curve-health-domain-security
  summary_line: TLSv1.3
slug: curve-health
tags:
- Company
- Health
- Healthcare
- Telehealth
- Digital Health
- Senior Care
- Skilled Nursing
- Health Information Exchange
- Predictive Analytics
website: https://www.curvehealth.com/
---
