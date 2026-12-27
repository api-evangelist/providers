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
- group: operate
  title: ''
  type: StatusPage
  url: https://status.poliglota.org/
- group: commercial
  href: https://artifacts.apis.io/poliglota/plans/poliglota-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/poliglota-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/poliglota/llms/poliglota-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/poliglota-llms.txt
- group: other
  href: https://artifacts.apis.io/poliglota/hosts/poliglota-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/poliglota-hosts.yml
- group: other
  href: https://artifacts.apis.io/poliglota/vendors/poliglota-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/poliglota-vendors.yml
- group: auth
  href: https://artifacts.apis.io/poliglota/security/poliglota-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/poliglota-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.poliglota.org/
- group: company
  title: ''
  type: Blog
  url: https://blog.poliglota.org/
- group: start
  title: ''
  type: Login
  url: https://dashboard.poliglota.org/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.poliglota.org/plans
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.poliglota.org/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.poliglota.org/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.poliglota.org/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/poliglota
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCWGESVmlti1FHFz8lePOy7Q
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.poliglota.org/privacy
coverage:
  checked: '2026-12-23'
  detail: Poliglota sells live online language courses; www.poliglota.org links no developer docs or API (/docs and /developers 404), api.poliglota.org does not answer, and its only app surface is the private student dashboard at dashboard.poliglota.org.
  evidence:
  - status: 200
    url: https://www.poliglota.org/
  - status: 404
    url: https://www.poliglota.org/docs
  - status: 404
    url: https://www.poliglota.org/developers
  - status: 200
    url: https://dashboard.poliglota.org/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Poliglota (Poliglota SpA, Santiago, Chile; Y Combinator-backed) runs live online language courses in English, French, German, Italian and Portuguese for individuals and companies across Latin America, using a conversational "social method" of small coach-led Learning Groups, 1-on-1 coaching, Conversation Clubs and an AI practice assistant (PoliAI). It publishes no public developer API; its student dashboard is a private web application.
image: https://cdn.prod.website-files.com/610b0bb4076d86a9fd96b4ae/610b0bb4076d8675a796b61a_logo-poli.png
layout: provider
modified: '2026-12-23'
name: Poliglota
nav: Providers
network: true
overview: 'Poliglota is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Language Learning, EdTech, and Online Courses.


  Poliglota''s developer surface includes engineering blog, pricing, support, YouTube channel, and 12 more developer resources.'
plans:
- name: Poliglota Plans Pricing
  plan_count: 6
  slug: poliglota-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 18.4
      score: 14.4
      weight: 0.15
    base: 21.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.54
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Poliglota Domain Security
  slug: poliglota-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: poliglota
tags:
- Company
- Education
- Language Learning
- EdTech
- Online Courses
- Chile
- Latin America
website: https://www.poliglota.org/
---
