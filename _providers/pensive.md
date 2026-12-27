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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/pensive/security/pensive-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pensive-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.pensive.com/
- group: auth
  href: https://artifacts.apis.io/pensive/security/pensive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pensive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pensive.com
- group: company
  title: ''
  type: Blog
  url: https://www.pensive.com/schools/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pensive.com/schools/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pensive.com/schools/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://www.pensive.com/sign_up
- group: commercial
  href: https://artifacts.apis.io/pensive/terms/pensive-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pensive-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pensive/privacy/pensive-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pensive-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pensive/compliance/pensive-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pensive-compliance.yml
- group: other
  href: https://artifacts.apis.io/pensive/eligibility/pensive-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pensive-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pensive/ai-preferences/pensive-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pensive-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pensive/data-license/pensive-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pensive-data-license.yml
created: '2026-07-17'
description: Pensive is an AI grading platform for educators at schools and universities. Its "AI Grader" helps instructors evaluate student work — grading assignments and returning feedback at scale — alongside an AI tutor product for students. Pensive serves distinct teacher, student, and administrator surfaces, publishes case studies with university instructors, and maintains a SOC 2 trust center. It is a seed-stage company backed by Mayfield. As of this profiling Pensive operates a private, authenticated web product and publishes no public API, developer portal, or documentation surface.
image: https://www.pensive.com/og-image.png
layout: provider
modified: '2026-07-20'
name: Pensive
nav: Providers
network: true
overview: 'Pensive is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Artificial Intelligence, and Grading.


  Pensive''s developer surface includes engineering blog, signup flow, and 12 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 18.4
      score: 14.3
      weight: 0.15
    base: 15.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.45
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pensive/pensive-2026-08-07T191819.png
security:
- kind: domain-security
  name: Pensive Domain Security
  slug: pensive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Pensive Trust Center
  slug: pensive-trust-center
  summary_line: SOC 2
slug: pensive
tags:
- Company
- Education
- EdTech
- Artificial Intelligence
- Grading
- Assessment
- Teaching
website: https://www.pensive.com
---
