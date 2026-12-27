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
  href: https://artifacts.apis.io/hazel-health/security/hazel-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hazel-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hazel.co/
- group: start
  title: ''
  type: SignUp
  url: https://www.hazel.co/get-started
- group: start
  title: ''
  type: Login
  url: https://my.hazel.co/
- group: operate
  title: ''
  type: Support
  url: https://www.hazel.co/faq
- group: company
  title: ''
  type: Blog
  url: https://www.hazel.co/resources/newsroom
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hazel.co/pages/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hazel.co/pages/terms-of-service
- group: company
  title: ''
  type: About
  url: https://www.hazel.co/company/about-us
- group: company
  title: ''
  type: Careers
  url: https://www.hazel.co/company/careers
- group: commercial
  href: https://artifacts.apis.io/hazel-health/terms/hazel-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hazel-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hazel-health/privacy/hazel-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hazel-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hazel-health/eligibility/hazel-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hazel-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hazel-health/ai-preferences/hazel-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hazel-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hazel-health/data-license/hazel-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hazel-health-data-license.yml
created: '2026-07-17'
description: Hazel Health is the nation's leading provider of school-based telehealth, delivering virtual physical and mental health care to K-12 students. Founded in 2015 and headquartered in San Francisco, California, Hazel partners directly with school districts and families to connect students with licensed, linguistically and culturally diverse clinicians and therapists — at school or at home — often within minutes for medical care and within days for teletherapy, at no cost to families. The company serves more than two million students across 100-plus districts nationwide, helping reduce chronic absenteeism and address gaps in access to care as an extension of the school health team. Hazel operates HIPAA- and FERPA-compliant systems with full encryption and secure access controls. It is a B2B/B2G healthcare provider and does not currently publish a public developer API, SDK, or developer portal.
image: https://cdn.prod.website-files.com/6726adae0a7647e5cdcb00e3/68474e66e54ff774a3c054b2_hazel-og.jpg
layout: provider
modified: '2026-07-19'
name: Hazel Health
nav: Providers
network: true
overview: 'Hazel Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Telehealth, Mental Health, and Behavioral Health.


  Hazel Health''s developer surface includes signup flow, support, engineering blog, and 12 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.96
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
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
  previous_composite: 14.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hazel-health/hazel-health-2026-07-25T220810.png
security:
- kind: domain-security
  name: Hazel Health Domain Security
  slug: hazel-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hazel-health
tags:
- Company
- Healthcare
- Telehealth
- Mental Health
- Behavioral Health
- K-12 Education
- Digital Health
- Virtual Care
website: https://www.hazel.co/
---
