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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Lexica provides AI-generated flashcards API. Currently no public machine‑readable contract is available.
  name: Lexica API
  slug: lexica-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/uselexica-com/llms/uselexica-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uselexica-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/uselexica-com/well-known/uselexica-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uselexica-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/uselexica-com/hosts/uselexica-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uselexica-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/uselexica-com/vendors/uselexica-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/uselexica-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://uselexica.com/terms
- group: operate
  title: ''
  type: Support
  url: https://uselexica.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uselexica.com/privacy
- group: auth
  href: https://artifacts.apis.io/uselexica-com/security/uselexica-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uselexica-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uselexica.com/
coverage:
  checked: '2026-11-27'
  detail: No public API documentation or machine‑readable contract is provided; attempts to fetch OpenAPI at known paths returned 404.
  evidence:
  - status: 404
    url: https://api.uselexica.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-27'
description: Lexica provides AI-generated flashcards to help language learners memorize vocabulary efficiently. Users can upload their own study materials, and the platform creates personalized flashcards that leverage artificial intelligence to schedule reviews just before forgetting. The service is free on the web and offers a beta iPhone app, aiming to enhance language acquisition through spaced repetition and AI insights.
image: https://uselexica.com/og.png
layout: provider
modified: '2026-11-27'
name: Lexica
nav: Providers
network: true
overview: 'Lexica is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Flashcards, Language Learning, Artificial Intelligence, and Spaced Repetition.


  Lexica''s developer surface includes support and 8 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 9.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.9
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Lexica Domain Security
  slug: uselexica-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: uselexica-com
tags:
- Flashcards
- Language Learning
- Artificial Intelligence
- Spaced Repetition
website: https://uselexica.com/
---
