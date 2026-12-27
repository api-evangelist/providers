---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
api_count: 1
apis:
- description: English Test Coach provides AI-powered writing assistance and IELTS preparation tools.
  name: English Test Coach API
  slug: english-test-coach-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/englishtestcoach-com/plans/englishtestcoach-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/englishtestcoach-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/englishtestcoach-com/llms/englishtestcoach-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/englishtestcoach-com-llms.txt
- group: other
  href: https://artifacts.apis.io/englishtestcoach-com/hosts/englishtestcoach-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/englishtestcoach-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/englishtestcoach-com/vendors/englishtestcoach-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/englishtestcoach-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://englishtestcoach.com/terms
- group: operate
  title: ''
  type: Support
  url: https://englishtestcoach.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://englishtestcoach.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/englishtestcoach
- group: auth
  href: https://artifacts.apis.io/englishtestcoach-com/security/englishtestcoach-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/englishtestcoach-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://englishtestcoach.com/
- group: docs
  title: ''
  type: Documentation
  url: https://englishtestcoach.com/learn
- group: commercial
  title: ''
  type: Pricing
  url: https://englishtestcoach.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://englishtestcoach.com/writing
created: '2026-11-06'
description: English Test Coach is an independent IELTS preparation website offering original writing questions, annotated sample answers, planning tools, AI feedback, and a range of free and paid resources to help learners improve their IELTS writing skills. The platform provides practice tasks, detailed explanations, band score calculators, and personalized coaching without requiring an account for many features.
image: https://englishtestcoach.com/opengraph-image.png
layout: provider
modified: '2026-11-06'
name: English Test Coach
nav: Providers
network: true
overview: 'English Test Coach is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, IELTS, Writing, Test Preparation, and English.


  English Test Coach''s developer surface includes support, documentation, pricing, getting-started guide, and 9 more developer resources.'
plans:
- name: English Test Coach Plans Pricing
  plan_count: 5
  slug: englishtestcoach-com-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 18.4
      score: 10.7
      weight: 0.15
    base: 22.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.24
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: English Test Coach Domain Security
  slug: englishtestcoach-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: englishtestcoach-com
tags:
- Education
- IELTS
- Writing
- Test Preparation
- English
website: https://englishtestcoach.com/
---
