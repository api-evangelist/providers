---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/hallo/plans/hallo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hallo-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/hallo/security/hallo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hallo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hallo.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hallo.ai/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.hallo.ai/demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hallo.ai/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hallo.ai/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.hallo.ai/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.hallo.ai/contact/
- group: build
  title: ''
  type: Integrations
  url: https://www.hallo.ai/integrations/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hallo.
- group: design
  href: https://artifacts.apis.io/hallo/conformance/hallo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hallo-conformance.yml
- group: auth
  href: https://artifacts.apis.io/hallo/conformance/hallo-conformance.yml
  title: ''
  type: Compliance
  url: conformance/hallo-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/hallo/terms/hallo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hallo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hallo/privacy/hallo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hallo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hallo/eligibility/hallo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hallo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hallo/ai-preferences/hallo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hallo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hallo/data-license/hallo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hallo-data-license.yml
created: '2026-07-17'
description: Hallo is an AI-powered language assessment and language-learning company backed by Battery Ventures. Its enterprise platform delivers automated, AI-driven proficiency assessments across speaking, writing, listening, and reading in 80+ languages, with CEFR-aligned scoring, detailed feedback (fluency, vocabulary, grammar, pronunciation, coherence), real-time score reports and dashboards, and proctoring / anti-cheating for high-stakes hiring, placement testing, and employee development. Hallo integrates with major applicant-tracking systems (Greenhouse, Ashby, Workday, SmartRecruiters, Lever, SuccessFactors, Recruitee, and others) and runs assessments across 160+ countries, with a stated SOC 2 Type 2, ISO 27001, GDPR, and EU AI Act compliance posture. The company also operates a consumer language-learning app with AI tutors and native-speaker practice. Hallo does not publish a public developer API or OpenAPI specification; its integration surface is delivered through prebuilt ATS
  connectors and enterprise onboarding rather than a self-serve developer portal.
image: https://www.hallo.ai/wp-content/uploads/Hallo@3x.png
layout: provider
modified: '2026-07-19'
name: Hallo
nav: Providers
network: true
overview: 'Hallo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Language Assessment, Language Learning, Artificial Intelligence, and Recruiting.


  Hallo''s developer surface includes pricing, signup flow, engineering blog, support, and 14 more developer resources.'
plans:
- name: Hallo Plans Pricing
  plan_count: 3
  slug: hallo-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 18.4
      score: 17.6
      weight: 0.15
    base: 23.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.18
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 23.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: eu-ai-act
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hallo/hallo-2026-07-25T220543.png
security:
- kind: domain-security
  name: Hallo Domain Security
  slug: hallo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hallo
tags:
- Company
- Language Assessment
- Language Learning
- Artificial Intelligence
- Recruiting
- Human Resources
- Education
- Speech Recognition
website: https://www.hallo.ai/
---
