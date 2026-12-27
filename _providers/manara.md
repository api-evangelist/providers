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
  href: https://artifacts.apis.io/manara/security/manara-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/manara-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://manara.tech
- group: company
  title: ''
  type: Blog
  url: https://medium.com/@manara.tech
- group: start
  title: ''
  type: SignUp
  url: https://app.manara.tech/auth/signup
- group: operate
  title: ''
  type: Support
  url: https://manara.tech/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://manara.tech/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://manara.tech/privacy
- group: commercial
  href: https://artifacts.apis.io/manara/terms/manara-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/manara-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/manara/privacy/manara-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/manara-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/manara/eligibility/manara-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/manara-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/manara/ai-preferences/manara-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/manara-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/manara/data-license/manara-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/manara-data-license.yml
created: '2026-07-17'
description: Manara is an upskilling and professional development platform focused on the Middle East and North Africa (MENA) region, specializing in training for emerging technologies including AI and cloud computing. It runs enterprise workforce-development programs, national government training initiatives, and individual learning and certification courses, connecting a community of MENA software engineers and technologists with global career opportunities. The company reports 300,000+ learners trained, 2,500+ certifications awarded, operations across 40+ countries, and 500+ job placements. Manara publishes no public developer API surface as of this enrichment pass.
image: https://manara.tech/hubfs/favicon.ico
layout: provider
modified: '2026-07-20'
name: Manara
nav: Providers
network: true
overview: 'Manara is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Training, Upskilling, and Talent.


  Manara''s developer surface includes engineering blog, signup flow, support, and 9 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.11
      facet: regulatory
      mean: 18.4
      score: 11.0
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.49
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
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/manara/manara-2026-07-25T230022.png
security:
- kind: domain-security
  name: Manara Domain Security
  slug: manara-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: manara
tags:
- Company
- Education
- Training
- Upskilling
- Talent
- Workforce Development
- MENA
- Cloud
- Artificial Intelligence
website: https://manara.tech
---
