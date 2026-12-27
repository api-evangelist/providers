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
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://esparklearning.com
- group: company
  title: ''
  type: Blog
  url: https://www.esparklearning.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://support.esparklearning.com/en/
- group: start
  title: ''
  type: SignUp
  url: https://www.esparklearning.com/get-started/
- group: start
  title: ''
  type: Login
  url: https://student.esparklearning.com/student/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.esparklearning.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.esparklearning.com/terms/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eSpark
- group: auth
  href: https://artifacts.apis.io/espark/security/espark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/espark-domain-security.yml
created: '2026-07-17'
description: eSpark is a K-5 adaptive learning platform that extends a district's core reading and math programs with differentiated, standards-aligned practice in reading, math, and writing. The platform uses adaptive lesson sequencing that adjusts difficulty to each student's performance, interest-based content, and real-time feedback to deliver personalized instruction, and it reports back to teachers and administrators on student progress. eSpark serves 10,000+ schools and districts nationwide and rosters students through Clever, ClassLink, Google Classroom, and QR-code sign-in. eSpark was surfaced as a portfolio company of 500 Global and added to the API Evangelist network; it publishes no public developer API, so this profile captures company identity, its public web properties, and probed domain-security posture rather than API artifacts.
image: https://www.esparklearning.com/app/uploads/2024/07/es-child-brain-3.svg
layout: provider
modified: '2026-07-19'
name: eSpark
nav: Providers
network: true
overview: 'eSpark is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, K-12, and Adaptive Learning.


  eSpark''s developer surface includes engineering blog, support, signup flow, and 6 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.59
      facet: regulatory
      mean: 18.4
      score: 1.1
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.85
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/espark/espark-2026-07-25T213621.png
security:
- kind: domain-security
  name: eSpark Domain Security
  slug: espark-domain-security
  summary_line: TLSv1.3 · DMARC
slug: espark
tags:
- Company
- Education
- EdTech
- K-12
- Adaptive Learning
- Reading
- Math
- Rostering
website: https://esparklearning.com
---
