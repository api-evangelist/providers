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
  href: https://artifacts.apis.io/allara/security/allara-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allara-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.allarahealth.com
- group: start
  title: ''
  type: SignUp
  url: https://www.allarahealth.com/get-ready-to-feel-like-your-best-self
- group: start
  title: ''
  type: Login
  url: https://app.allarahealth.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.allarahealth.com/insurance-pricing
- group: company
  title: ''
  type: Blog
  url: https://www.allarahealth.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.allarahealth.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.allarahealth.com/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://allarahealth.kustomer.help/
- group: commercial
  href: https://artifacts.apis.io/allara/terms/allara-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/allara-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/allara/privacy/allara-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/allara-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/allara/eligibility/allara-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/allara-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/allara/ai-preferences/allara-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/allara-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/allara/data-license/allara-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/allara-data-license.yml
created: '2026-07-17'
description: Allara Health is a virtual women's healthcare platform focused on complex hormonal, metabolic, and gynecological conditions such as PCOS, insulin resistance, endometriosis, thyroid disorders, menopause, and PMDD. Serving more than 85,000 patients across 45 states and D.C., Allara connects members with board-certified OB-GYNs, endocrinologists, women's health nurse practitioners, and registered dietitians for virtual consultations, advanced hormonal and metabolic lab testing, personalized treatment plans, and ongoing care coordination. The company operates consumer-facing web and patient portal applications; it publishes no public developer API, SDK, or documentation surface at this time. Added to the API Evangelist network as an index-ventures portfolio company.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/allara.png
layout: provider
modified: '2026-07-17'
name: Allara
nav: Providers
network: true
overview: 'Allara is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Telehealth, Women''s Health, and Hormonal Health.


  Allara''s developer surface includes signup flow, pricing, engineering blog, support, and 10 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 17.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.65
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/allara/allara-2026-07-25T195640.png
security:
- kind: domain-security
  name: Allara Domain Security
  slug: allara-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: allara
tags:
- Company
- Healthcare
- Telehealth
- Women's Health
- Hormonal Health
- Digital Health
- PCOS
- Virtual Care
website: https://www.allarahealth.com
---
