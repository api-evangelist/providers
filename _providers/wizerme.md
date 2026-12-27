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
  url: https://app.wizer.me
- group: commercial
  title: ''
  type: Pricing
  url: https://info.wizer.me/teacherspage/
- group: start
  title: ''
  type: SignUp
  url: https://app.wizer.me/signup
- group: start
  title: ''
  type: Login
  url: https://app.wizer.me/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.wizer.me/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://info.wizer.me/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: mailto:support@wizer.com
- group: auth
  href: https://artifacts.apis.io/wizerme/security/wizerme-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wizerme-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/wizerme/terms/wizerme-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wizerme-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wizerme/privacy/wizerme-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wizerme-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wizerme/eligibility/wizerme-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wizerme-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wizerme/ai-preferences/wizerme-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wizerme-ai-preferences.yml
created: '2026-07-17'
description: WizerMe (Wizer) is an edtech platform used by more than 700,000 teachers to build interactive, self-grading digital worksheets. Educators turn existing PDFs and documents into engaging assessments with multiple-choice, video, audio, open-response, and puzzle question types, record video or audio instructions, apply differentiation rules, monitor student work in real time, schedule availability and time limits, and sync grades with Google Classroom. Students submit answers as text, audio, or video. Wizer offers a free tier (Wizer Create) and a premium tier (Wizer Boost) plus school and district plans, and is a 500 Global portfolio company. No public API, developer portal, or machine-readable API surface is currently published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wizerme.png
layout: provider
modified: '2026-07-21'
name: WizerMe
nav: Providers
network: true
overview: 'WizerMe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Worksheets, and Assessment.


  WizerMe''s developer surface includes pricing, signup flow, support, and 9 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 15.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.22
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wizerme/wizerme-2026-09-02T170856.png
security:
- kind: domain-security
  name: WizerMe Domain Security
  slug: wizerme-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wizerme
tags:
- Company
- Education
- EdTech
- Worksheets
- Assessment
- Learning
- Teachers
- K-12
website: https://app.wizer.me
---
