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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/paperee-co-kr/hosts/paperee-co-kr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paperee-co-kr-hosts.yml
- group: other
  href: https://artifacts.apis.io/paperee-co-kr/vendors/paperee-co-kr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paperee-co-kr-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.paperee.co.kr/terms
- group: operate
  title: ''
  type: Support
  url: https://www.paperee.co.kr/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paperee.co.kr/privacy
- group: start
  title: ''
  type: Login
  url: https://www.paperee.co.kr/login
- group: auth
  href: https://artifacts.apis.io/paperee-co-kr/security/paperee-co-kr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paperee-co-kr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paperee.co.kr/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://paperee.co.kr/
  reason: no-developer-program
  state: none
created: '2026-11-20'
description: Paperee provides an all‑in‑one online exam management platform for teachers. It lets educators create question banks, design exams, print and scan OMR answer sheets, and automatically grade results. The service stores all data locally on the user’s device, ensuring privacy, and offers AI‑assisted question generation via integrated MCPs like ChatGPT. Free basic plans are available with optional paid Pro features.
layout: provider
modified: '2026-11-20'
name: paperee
nav: Providers
network: true
overview: 'paperee is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Exam-Management, Artificial Intelligence, and OMR.


  paperee''s developer surface includes support and 7 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.72
      facet: regulatory
      mean: 18.4
      score: 6.9
      weight: 0.15
    base: 10.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.28
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: paperee Domain Security
  slug: paperee-co-kr-domain-security
  summary_line: TLSv1.3
slug: paperee-co-kr
tags:
- Company
- Education
- Exam-Management
- Artificial Intelligence
- OMR
website: https://paperee.co.kr/
---
