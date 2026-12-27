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
  href: https://artifacts.apis.io/bloomy/security/bloomy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bloomylearning.com/
- group: start
  title: ''
  type: Login
  url: https://www.bloomylearning.com/login
- group: start
  title: ''
  type: SignUp
  url: https://app.bloomylearning.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bloomylearning.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bloomylearning.com/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:hello@bloomylearning.com
- group: agent
  href: https://artifacts.apis.io/bloomy/llms/bloomy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bloomy-llms.txt
- group: commercial
  href: https://artifacts.apis.io/bloomy/terms/bloomy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloomy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloomy/privacy/bloomy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bloomy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bloomy/eligibility/bloomy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloomy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bloomy/ai-preferences/bloomy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bloomy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bloomy/data-license/bloomy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloomy-data-license.yml
created: '2026-07-17'
description: Bloomy (bloomylearning.com) is an AI-powered adaptive learning platform for K-12 students, founded by Alex Southmayd and backed by Y Combinator (Summer 2026 batch). The product diagnoses each student's knowledge gaps, builds a personalized standards-aligned learning path across English Language Arts, Math, and Writing, and delivers Socratic AI tutoring plus mastery-based practice, requiring 90%+ mastery before a student advances. It integrates third-party diagnostic/assessment data (i-Ready, NWEA MAP) and provides a real-time teacher dashboard. Bloomy serves traditional districts, charter schools, homeschools, and microschools, and sells to families via monthly or annual subscriptions (with ESA/EFA fund eligibility in some states). As of this profile Bloomy publishes no public API, developer portal, SDKs, or developer documentation; this record captures its verified public identity and legal/account surface only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bloomy.png
layout: provider
modified: '2026-07-18'
name: Bloomy
nav: Providers
network: true
overview: 'Bloomy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Artificial Intelligence, and Adaptive Learning.


  Bloomy''s developer surface includes signup flow, support, and 11 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 18.4
      score: 9.0
      weight: 0.15
    base: 12.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.45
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bloomy/bloomy-2026-07-25T203416.png
security:
- kind: domain-security
  name: Bloomy Domain Security
  slug: bloomy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bloomy
tags:
- Company
- Education
- EdTech
- Artificial Intelligence
- Adaptive Learning
- K-12
- E-Learning
- Personalization
- AI Tutor
website: https://bloomylearning.com/
---
