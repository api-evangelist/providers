---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/schoolai/plans/schoolai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/schoolai-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://schoolai.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.schoolai.com
- group: operate
  title: ''
  type: Support
  url: https://help.schoolai.com
- group: commercial
  title: ''
  type: Pricing
  url: https://schoolai.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.schoolai.com/welcome/sign-up
- group: company
  title: ''
  type: Blog
  url: https://schoolai.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://schoolai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://schoolai.com/trust/privacy-notices
- group: auth
  href: https://artifacts.apis.io/schoolai/security/schoolai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/schoolai-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://schoolai.com/trust
- group: auth
  title: ''
  type: Security
  url: https://schoolai.com/trust/compliance
- group: auth
  href: https://artifacts.apis.io/schoolai/security/schoolai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/schoolai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/schoolai/security/schoolai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/schoolai-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/schoolai/terms/schoolai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/schoolai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/schoolai/compliance/schoolai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/schoolai-compliance.yml
- group: other
  href: https://artifacts.apis.io/schoolai/eligibility/schoolai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/schoolai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/schoolai/ai-preferences/schoolai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/schoolai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/schoolai/data-license/schoolai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/schoolai-data-license.yml
created: '2026-07-17'
description: SchoolAI is an AI platform built specifically for K-12 and higher education that helps teachers personalize learning, monitor student progress in real time, and provide timely interventions while keeping educators in control of student safety. Its core surfaces include Spaces (teacher-designed AI learning environments), Mission Control (a live dashboard of student engagement and where learners are struggling), PowerUps (focused AI activities for creation, practice, and exploration), a browser extension, and professional-learning programs. The platform integrates with LMS and identity systems via Canvas LTI, Google Classroom, and Google Workspace, and is FERPA, COPPA, SOC 2 Type 2, 1EdTech TrustEd Apps, FIPPA, and ESSA Tier 3 validated. Backed by Homebrew; surfaced as a portfolio-lead company in the API Evangelist network.
image: https://schoolai.com/opengraph-image.png
layout: provider
modified: '2026-07-21'
name: SchoolAI
nav: Providers
network: true
overview: 'SchoolAI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Education, EdTech, and Learning.


  SchoolAI''s developer surface includes documentation, support, pricing, signup flow, engineering blog, and 14 more developer resources.'
plans:
- name: SchoolAI Plans Pricing
  plan_count: 3
  slug: schoolai-plans-pricing
random_paper: 10
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.95
      facet: regulatory
      mean: 18.4
      score: 24.7
      weight: 0.15
    base: 27.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.86
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 28.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/schoolai/schoolai-2026-09-02T154529.png
security:
- kind: domain-security
  name: SchoolAI Domain Security
  slug: schoolai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SchoolAI Vulnerability Disclosure
  slug: schoolai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: SchoolAI Trust Center
  slug: schoolai-trust-center
  summary_line: SOC 2 Type 2, FERPA, COPPA, 1EdTech TrustEd Apps, FIPPA, ESSA Tier 3
slug: schoolai
tags:
- Company
- Artificial Intelligence
- Education
- EdTech
- Learning
- Teachers
- K-12
- Higher Education
website: https://schoolai.com
---
