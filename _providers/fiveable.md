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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://fiveable.me
- group: commercial
  title: ''
  type: Pricing
  url: https://fiveable.me/pricing
- group: start
  title: ''
  type: SignUp
  url: https://fiveable.me/signup
- group: start
  title: ''
  type: Login
  url: https://fiveable.me/login
- group: operate
  title: ''
  type: Support
  url: https://fiveable.me/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fiveable.me/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fiveable.me/privacy
- group: auth
  href: https://artifacts.apis.io/fiveable/security/fiveable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fiveable-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/fiveable/terms/fiveable-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fiveable-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fiveable/privacy/fiveable-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fiveable-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fiveable/eligibility/fiveable-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fiveable-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fiveable/ai-preferences/fiveable-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fiveable-ai-preferences.yml
created: '2026-07-17'
description: Fiveable is an Advanced Placement (AP) exam preparation platform covering all 38 AP subjects. It provides study guides, unit-organized subject review hubs, practice questions modeled on real AP exam formats, AI-scored free-response questions (FRQs), cheatsheets, key-term glossaries, and AP score calculators that predict likely exam outcomes. Fiveable serves three audiences - secondary students cramming and reviewing for AP exams, teachers seeking classroom and assessment materials, and schools needing district-wide exam-prep support. The platform blends traditional study resources with AI-powered scoring and feedback. Surfaced as a portfolio company of Union Square Ventures and added to the API Evangelist network; Fiveable publishes a consumer web application but no public developer API surface at this time.
image: https://fiveable.me/favicon.ico
layout: provider
modified: '2026-07-19'
name: Fiveable
nav: Providers
network: true
overview: 'Fiveable is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, AP Exam Prep, and Study Tools.


  Fiveable''s developer surface includes pricing, signup flow, support, and 9 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.97
      facet: regulatory
      mean: 18.4
      score: 11.9
      weight: 0.15
    base: 16.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.29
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.3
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
screenshot: https://apis.io/screenshots/fiveable/fiveable-2026-08-07T165331.png
security:
- kind: domain-security
  name: Fiveable Domain Security
  slug: fiveable-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: fiveable
tags:
- Company
- Education
- EdTech
- AP Exam Prep
- Study Tools
- Practice Questions
- AI Scoring
- Students
website: https://fiveable.me
---
