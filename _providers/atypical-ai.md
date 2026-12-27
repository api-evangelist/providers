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
  url: https://www.atypicalai.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.atypicalai.com/get-started
- group: operate
  title: ''
  type: Support
  url: https://www.atypicalai.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.atypicalai.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.atypicalai.com/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/atypical-ai/security/atypical-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atypical-ai-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/atypical-ai/terms/atypical-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/atypical-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/atypical-ai/privacy/atypical-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atypical-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/atypical-ai/eligibility/atypical-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/atypical-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/atypical-ai/ai-preferences/atypical-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/atypical-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/atypical-ai/data-license/atypical-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/atypical-ai-data-license.yml
created: '2026-07-17'
description: Atypical AI is an artificial-intelligence and learning-science lab building generative-AI learning products for educators, learners, and content creators. Its flagship product, ExamJam, is an AI tutor that pairs adaptive, personalized tutoring with trusted exam content from major publishers (Pearson, McGraw Hill, Collins) to help students prepare for and revise toward their exams. Founded in 2023 and based in San Francisco, the woman-owned company builds personalized tutoring, exam preparation, content creation, collaboration, and student-success measurement tools grounded in learning science. This profile was surfaced as a portfolio company of bloomberg-beta; it publishes a consumer product surface (web + mobile) and no public developer API at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/atypical-ai.png
layout: provider
modified: '2026-07-18'
name: Atypical AI
nav: Providers
network: true
overview: 'Atypical AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Education, EdTech, and Learning Science.


  Atypical AI''s developer surface includes getting-started guide, support, and 9 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.11
      facet: regulatory
      mean: 18.4
      score: 11.0
      weight: 0.15
    base: 14.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.35
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.4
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
screenshot: https://apis.io/screenshots/atypical-ai/atypical-ai-2026-07-25T201646.png
security:
- kind: domain-security
  name: Atypical AI Domain Security
  slug: atypical-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: atypical-ai
tags:
- Company
- Artificial Intelligence
- Education
- EdTech
- Learning Science
- Generative AI
- Tutoring
- Exam Preparation
website: https://www.atypicalai.com/
---
