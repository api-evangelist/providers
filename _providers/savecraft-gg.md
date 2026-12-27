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
- description: API for Savecraft companion service providing strategic game advice and save management.
  name: Savecraft API
  slug: savecraft-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/savecraft-gg/conformance/savecraft-gg-conformance.yml
  title: ''
  type: Conformance
  url: conformance/savecraft-gg-conformance.yml
- group: agent
  href: https://artifacts.apis.io/savecraft-gg/llms/savecraft-gg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/savecraft-gg-llms.txt
- group: agent
  href: https://artifacts.apis.io/savecraft-gg/well-known/savecraft-gg-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/savecraft-gg-well-known.yml
- group: other
  href: https://artifacts.apis.io/savecraft-gg/hosts/savecraft-gg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/savecraft-gg-hosts.yml
- group: other
  href: https://artifacts.apis.io/savecraft-gg/vendors/savecraft-gg-vendors.yml
  title: ''
  type: Vendors
  url: vendors/savecraft-gg-vendors.yml
- group: auth
  href: https://artifacts.apis.io/savecraft-gg/security/savecraft-gg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/savecraft-gg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://savecraft.gg/
- group: docs
  title: ''
  type: Documentation
  url: https://savecraft.gg/docs
- group: operate
  title: ''
  type: Support
  url: https://savecraft.gg/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://savecraft.gg/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://savecraft.gg/terms
- group: start
  title: ''
  type: SignUp
  url: https://my.savecraft.gg/sign-in
coverage:
  checked: '2026-11-23'
  detail: Documentation at https://savecraft.gg/docs is a JavaScript‑rendered SPA, providing no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://savecraft.gg/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-23'
description: Savecraft provides an AI-powered companion for video game saves, allowing players to get strategic advice, plan improvements, and receive real‑time assistance across a growing list of supported games. The platform integrates with game data to offer context‑aware recommendations, supports multiple languages, and is open‑source, ensuring transparency and community contributions. Users can chat with the AI to optimize builds, manage resources, and solve in‑game challenges, all without modifying save files directly.
image: https://savecraft.gg/og/home.png
layout: provider
modified: '2026-11-23'
name: Savecraft
nav: Providers
network: true
overview: 'Savecraft is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Gaming, Artificial Intelligence, Companion, Open Source, and Save Management.


  Savecraft''s developer surface includes documentation, support, signup flow, and 9 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 14.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.12
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.1
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Savecraft Domain Security
  slug: savecraft-gg-domain-security
  summary_line: TLSv1.3
slug: savecraft-gg
tags:
- Gaming
- Artificial Intelligence
- Companion
- Open Source
- Save Management
website: https://savecraft.gg/
---
