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
  url: https://careerkarma.com
- group: company
  title: ''
  type: Blog
  url: https://careerkarma.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://careerkarma.com/blog/feed/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://careerkarma.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.careerkarma.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/career-karma/security/career-karma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/career-karma-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/career-karma/terms/career-karma-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/career-karma-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/career-karma/privacy/career-karma-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/career-karma-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/career-karma/eligibility/career-karma-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/career-karma-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/career-karma/ai-preferences/career-karma-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/career-karma-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/career-karma/data-license/career-karma-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/career-karma-data-license.yml
created: '2026-07-17'
description: Career Karma is a consumer edtech platform that helps people find and compare career training programs and get matched to the right one based on their goals, learning style, schedule, and budget. Its catalog spans technology paths (coding bootcamps, software engineering, data science, cybersecurity, AI, UX design), skilled trades (CDL truck driving, HVAC, electrical), healthcare, beauty, and sales, alongside rankings, school comparisons, financing guidance (scholarships, deferred tuition, GI Bill), and a resource center of career guides. Backed by GV, Career Karma runs a guided quiz-and-advisor matching experience rather than a public developer API; this profile captures the company identity and the security and link surface probed from its public web properties.
image: https://ck-staging-s3-assets.s3.amazonaws.com/previews/preview.jpg
layout: provider
modified: '2026-07-18'
name: Career Karma
nav: Providers
network: true
overview: 'Career Karma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Education, Career Training, and Bootcamps.


  Career Karma''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.34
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.3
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
screenshot: https://apis.io/screenshots/career-karma/career-karma-2026-07-25T204534.png
security:
- kind: domain-security
  name: Career Karma Domain Security
  slug: career-karma-domain-security
  summary_line: TLSv1.3 · DMARC
slug: career-karma
tags:
- Company
- Consumer
- Education
- Career Training
- Bootcamps
- EdTech
- Program Matching
website: https://careerkarma.com
---
