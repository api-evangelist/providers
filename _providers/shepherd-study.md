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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/shepherd-study/plans/shepherd-study-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shepherd-study-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/shepherd-study/hosts/shepherd-study-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/shepherd-study-hosts.yml
- group: other
  href: https://artifacts.apis.io/shepherd-study/vendors/shepherd-study-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/shepherd-study-vendors.yml
- group: auth
  href: https://artifacts.apis.io/shepherd-study/security/shepherd-study-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shepherd-study-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.shepherd.study
- group: company
  title: Marketing Site
  type: Website
  url: https://info.shepherd.study/students
- group: start
  title: ''
  type: SignUp
  url: https://app.shepherd.study/onboard
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/shepherdtutors
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/ShepherdLearn
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shepherd-learn/about/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/shepherd.study/
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/us/app/shepherd-ai-study-co-pilot/id6738656668
- group: operate
  title: ''
  type: Support
  url: mailto:hello@shepherd.study
coverage:
  checked: '2026-12-23'
  detail: Shepherd publishes no developer docs, API reference or contract; www.shepherd.study is a JS SPA that answers 200 for every path (including /llms.txt and /developers), info.shepherd.study has no /api or /llms.txt, its GitHub org shepherdtutors holds only ai-proxy and multi_rag with no specs, and the API hosts seen in its app bundle (api.shepherdtutors.com, subapi.shepherdtutors.com, ai.shepherd.study) are private, undocumented and were not called.
  evidence:
  - status: 200
    url: https://www.shepherd.study/developers
  - status: 404
    url: https://info.shepherd.study/api
  - status: 404
    url: https://info.shepherd.study/llms.txt
  - status: 200
    url: https://github.com/shepherdtutors
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Shepherd (Shepherd Learn, shepherd.study) is a Y Combinator-backed (Winter 2024) edtech company building an all-in-one AI learning co-pilot for students and schools. Its web and iOS app lets learners chat with uploaded PDFs and documents, take notes, work with an AI tutor, generate courses, flashcards and quizzes, and manage study plans and to-dos. No public developer API or documentation is published; the app is backed by private services.
image: https://avatars.githubusercontent.com/u/134288936?s=280
layout: provider
modified: '2026-12-23'
name: Shepherd
nav: Providers
network: true
overview: 'Shepherd is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Artificial Intelligence, and Studying.


  Shepherd''s developer surface includes signup flow, support, and 11 more developer resources.'
plans:
- name: Shepherd Plans Pricing
  plan_count: 2
  slug: shepherd-study-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Shepherd Rate Limits
  slug: shepherd-study-rate-limits
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.3
      facet: regulatory
      mean: 18.4
      score: 3.1
      weight: 0.15
    base: 11.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.63
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Shepherd Domain Security
  slug: shepherd-study-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shepherd-study
tags:
- Company
- Education
- EdTech
- Artificial Intelligence
- Studying
- Tutoring
- Learning
- Y Combinator
website: https://www.shepherd.study
---
