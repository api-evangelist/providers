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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/toko/plans/toko-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/toko-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/toko/llms/toko-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/toko-llms.txt
- group: other
  href: https://artifacts.apis.io/toko/hosts/toko-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/toko-hosts.yml
- group: auth
  href: https://artifacts.apis.io/toko/security/toko-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toko-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tokotutor.com/
- group: company
  title: ''
  type: Blog
  url: https://www.tokotutor.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tokotutor.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tokotutor.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.tokotutor.com/en/faq
- group: start
  title: ''
  type: SignUp
  url: https://app.tokotutor.com/onboarding
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tokotutor
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.tokotutor.com/llms.txt
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.tokotutor.com/terms
coverage:
  checked: '2026-12-24'
  detail: Toko is a consumer AI English tutoring app whose site, FAQ, llms.txt and Toko for Business page document no API, SDK or developer docs; api.tokotutor.com (inferred, not advertised) answers its root with 401 as the private app backend.
  evidence:
  - status: 200
    url: https://www.tokotutor.com/llms.txt
  - status: 200
    url: https://www.tokotutor.com/en/organizations
  - status: 401
    url: https://api.tokotutor.com/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: 'Toko (Toko Inc.) is a Y Combinator-backed AI English speaking-practice app: learners hold realistic conversations with an AI tutor and get instant grammar and pronunciation feedback, saved words and phrases, and a personalized study plan. It serves speakers of Traditional and Simplified Chinese, Thai, Vietnamese, Korean, Japanese and Spanish, and sells Toko for Business with an HR admin dashboard. It publishes no public developer API.'
layout: provider
modified: '2026-12-24'
name: Toko
nav: Providers
network: true
overview: 'Toko is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Language Learning, Artificial Intelligence, and English.


  Toko''s developer surface includes engineering blog, support, signup flow, and 10 more developer resources.'
plans:
- name: Toko Plans Pricing
  plan_count: 2
  slug: toko-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 18.4
      score: 12.4
      weight: 0.15
    base: 16.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.24
  coverage:
    artifact_dirs: 8
    catalog_earned: 33.0
    catalog_earned_first_party: 8.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.8
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Toko Domain Security
  slug: toko-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: toko
tags:
- Company
- Education
- Language Learning
- Artificial Intelligence
- English
- Mobile App
- EdTech
website: https://tokotutor.com/
---
