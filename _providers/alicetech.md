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
  href: https://artifacts.apis.io/alicetech/plans/alicetech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alicetech-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/alicetech/llms/alicetech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alicetech-llms.txt
- group: other
  href: https://artifacts.apis.io/alicetech/hosts/alicetech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alicetech-hosts.yml
- group: other
  href: https://artifacts.apis.io/alicetech/vendors/alicetech-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alicetech-vendors.yml
- group: auth
  href: https://artifacts.apis.io/alicetech/security/alicetech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alicetech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alice.tech/
- group: company
  title: ''
  type: About
  url: https://alice.tech/about
- group: company
  title: ''
  type: Blog
  url: https://alice.tech/en/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://alice.tech/pricing
- group: operate
  title: ''
  type: Support
  url: https://alice.tech/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alice.tech/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alice.tech/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/alice-tech/
created: '2026-12-09'
description: 'Alice (alice.tech, legal entity Alice AI ApS, Copenhagen, Denmark) builds an AI tutor for students: users upload course slides, notes and readings, and Alice turns them into a study podcast, an AI chat tutor, quizzes, flashcards, oral-exam practice and explainer videos, available on the web and as iPhone and Android apps. Founded in 2024 by Kim Rants and backed by Y Combinator. No public developer API, documentation or developer portal is advertised on its site.'
image: https://alice.tech/logo.png
layout: provider
modified: '2026-12-09'
name: Alice
nav: Providers
network: true
overview: 'Alice is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Artificial Intelligence, and AI Tutor.


  Alice''s developer surface includes engineering blog, pricing, support, and 10 more developer resources.'
plans:
- name: Alice Plans Pricing
  plan_count: 3
  slug: alicetech-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Alice Rate Limits
  slug: alicetech-rate-limits
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 18.4
      score: 9.5
      weight: 0.15
    base: 17.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.83
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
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
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Alice Domain Security
  slug: alicetech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: alicetech
tags:
- Company
- Education
- EdTech
- Artificial Intelligence
- AI Tutor
- Studying
- Flashcards
- Y Combinator
website: https://alice.tech/
---
