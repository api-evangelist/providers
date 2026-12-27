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
  href: https://artifacts.apis.io/pahamify/plans/pahamify-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pahamify-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/pahamify/hosts/pahamify-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pahamify-hosts.yml
- group: other
  href: https://artifacts.apis.io/pahamify/vendors/pahamify-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pahamify-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://pahamify.com/
- group: auth
  href: https://artifacts.apis.io/pahamify/security/pahamify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pahamify-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://pahamify.com/blog/index.html
- group: operate
  title: ''
  type: Support
  url: https://help.pahamify.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://pahamify.com/paketbelajar.html
- group: start
  title: ''
  type: Login
  url: https://app.pahamify.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api.pahamify.com/privacy/privacypolicy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api.pahamify.com/snk/syaratdanketentuan.html
- group: company
  title: ''
  type: LinkedIn
  url: https://id.linkedin.com/company/pahamify
coverage:
  checked: '2026-12-23'
  detail: Pahamify is a consumer exam-prep app whose site, help center (help.pahamify.com) and legal pages document no developer program, and contract discovery on pahamify.com, app., help. and api.pahamify.com found no OpenAPI, GraphQL, MCP or agent card; sandbox.pahamify.com redirects to a Google staff sign-in.
  evidence:
  - status: 200
    url: https://pahamify.com/
  - status: 200
    url: https://help.pahamify.com/
  - status: 404
    url: https://pahamify.com/llms.txt
  - status: 200
    url: https://api.pahamify.com/privacy/privacypolicy.html
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Pahamify is an Indonesian online learning platform operated by PT. Pahami Cipta Edukasi that helps students prepare for school and university entrance exams (TKA SMP, TKA SMA, UTBK/SNBT, Ujian Mandiri) and civil-service selection (CPNS) through tryouts, live classes, a question bank, animated learning videos and personalised practice recommendations, delivered via its Android/iOS apps and web app. It is backed by Y Combinator and publishes no public developer API.
layout: provider
modified: '2026-12-23'
name: Pahamify
nav: Providers
network: true
overview: 'Pahamify is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Exam Preparation, and E-Learning.


  Pahamify''s developer surface includes engineering blog, support, pricing, and 9 more developer resources.'
plans:
- name: Pahamify Plans Pricing
  plan_count: 4
  slug: pahamify-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 18.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.88
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pahamify Domain Security
  slug: pahamify-domain-security
  summary_line: TLSv1.3 · HSTS
slug: pahamify
tags:
- Company
- Education
- EdTech
- Exam Preparation
- E-Learning
- Indonesia
website: https://pahamify.com/
---
