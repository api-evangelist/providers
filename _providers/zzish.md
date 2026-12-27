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
  url: https://zzish.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.quizalize.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.quizalize.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.quizalize.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.quizalize.com/terms-of-service?lang=en-US
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.quizalize.com/privacy-policy?lang=en-US
- group: auth
  href: https://artifacts.apis.io/zzish/security/zzish-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zzish-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/zzish/terms/zzish-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zzish-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zzish/privacy/zzish-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zzish-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zzish/eligibility/zzish-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zzish-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zzish/ai-preferences/zzish-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zzish-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zzish/data-license/zzish-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zzish-data-license.yml
created: '2026-07-17'
description: Zzish is an EdTech company (a Techstars-backed startup) building a K-12 learning product suite used by teachers and students across 180 countries. Its flagship product, Quizalize, is a classroom quiz and formative-assessment platform; the portfolio also includes Blockerzz (a 3D game engine with quiz games and coding tutorials), Marvely.ai (AI-powered, exam-aligned language tutoring), Quizalize Insights (leadership dashboards for tracking academic progress), and QUAT (a customer-analytics platform for schools and EdTech partners). Zzish reports 250k+ teachers onboarded in the last two years and 250m+ questions answered since launch. As of this enrichment pass, Zzish publishes no public developer API, OpenAPI, or developer-documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zzish.png
layout: provider
modified: '2026-07-21'
name: Zzish
nav: Providers
network: true
overview: 'Zzish is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, K-12, and Assessment.


  Zzish''s developer surface includes engineering blog, signup flow, and 10 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.97
      facet: regulatory
      mean: 18.4
      score: 11.9
      weight: 0.15
    base: 13.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.83
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zzish/zzish-2026-09-02T171926.png
security:
- kind: domain-security
  name: Zzish Domain Security
  slug: zzish-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zzish
tags:
- Company
- Education
- EdTech
- K-12
- Assessment
- Quizzes
- Learning
- AI Tutoring
website: https://zzish.com/
---
