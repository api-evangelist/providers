---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
    consent_identity: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation is behind a sign‑in page; public machine‑readable contract not available.
  name: Fabling API
  slug: fabling-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/fabling-app/llms/fabling-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fabling-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/fabling-app/well-known/fabling-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fabling-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/fabling-app/hosts/fabling-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fabling-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/fabling-app/vendors/fabling-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fabling-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fabling-app/security/fabling-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fabling-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fabling.app/
- group: company
  title: ''
  type: Blog
  url: https://fabling.app/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fabling.app/privacy
- group: start
  title: ''
  type: SignUp
  url: https://fabling.app/start
- group: operate
  title: ''
  type: Support
  url: https://fabling.app/connect/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fabling.app/terms
- group: docs
  title: ''
  type: Documentation
  url: https://fabling.app/api
- group: docs
  title: ''
  type: APIReference
  url: https://fabling.app/api
- group: commercial
  href: https://artifacts.apis.io/fabling-app/terms/fabling-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fabling-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fabling-app/privacy/fabling-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fabling-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fabling-app/eligibility/fabling-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fabling-app-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fabling-app/ai-preferences/fabling-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fabling-app-ai-preferences.yml
coverage:
  checked: '2026-11-07'
  detail: API documentation requires sign‑in; no public contract available.
  evidence:
  - status: 200
    url: https://fabling.app/api
  reason: auth-required
  state: gated
created: '2026-11-07'
description: Fabling is a language learning platform that provides comprehensible input through leveled stories, customized spoken podcasts, and a real-time AI speaking tutor. It helps users practice Spanish and French with personalized content, vocabulary review, and speaking practice, making language learning personal and engaging.
image: https://fabling.app/brand/og-default.jpg
layout: provider
modified: '2026-11-07'
name: Fabling
nav: Providers
network: true
overview: 'Fabling is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Language Learning, Education, Artificial Intelligence, Personalized, and Stories.


  Fabling''s developer surface includes engineering blog, signup flow, support, documentation, API reference, and 12 more developer resources.'
plans:
- name: Fabling Plans Pricing
  plan_count: 0
  slug: fabling-app-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Fabling Rate Limits
  slug: fabling-app-rate-limits
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 18.4
      score: 14.1
      weight: 0.15
    base: 15.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.27
  coverage:
    artifact_dirs: 27
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.3
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Fabling Authentication
  slug: fabling-app-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Fabling Domain Security
  slug: fabling-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fabling-app
tags:
- Language Learning
- Education
- Artificial Intelligence
- Personalized
- Stories
website: https://fabling.app/
---
