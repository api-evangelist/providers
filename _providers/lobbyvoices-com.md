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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 2.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Lobby Agentic Access
  operation_count: 3
  slug: lobbyvoices-com-agentic-access
  summary_line: 3 operations · 3 acting
api_count: 1
apis:
- description: Free, no-key API from Lobby's AI receptionist stack offering phone-script writing, voicemail, on‑hold music, and cost calculations.
  name: Lobby Voice & Receptionist API
  slug: lobby-voice-receptionist-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/lobbyvoices-com/agentic-access/lobbyvoices-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lobbyvoices-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/lobbyvoices-com/plans/lobbyvoices-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lobbyvoices-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lobbyvoices-com/rules/lobbyvoices-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lobbyvoices-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lobbyvoices-com/errors/lobbyvoices-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lobbyvoices-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lobbyvoices-com/conformance/lobbyvoices-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lobbyvoices-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lobbyvoices-com/llms/lobbyvoices-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lobbyvoices-com-llms.txt
- group: other
  href: https://artifacts.apis.io/lobbyvoices-com/hosts/lobbyvoices-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lobbyvoices-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lobbyvoices-com/vendors/lobbyvoices-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lobbyvoices-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://lobbyvoices.com/security
- group: start
  title: ''
  type: Login
  url: https://lobbyvoices.com/login
- group: auth
  href: https://artifacts.apis.io/lobbyvoices-com/security/lobbyvoices-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lobbyvoices-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lobbyvoices.com/
- group: docs
  title: ''
  type: Documentation
  url: https://lobbyvoices.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://lobbyvoices.com/api/v1/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://lobbyvoices.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lobbyvoices.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lobbyvoices.com/privacy
created: '2026-11-17'
description: Lobby provides an AI-powered virtual receptionist service for businesses, answering calls 24/7 in English and Spanish. It replaces traditional phone trees with a single spoken sentence, offering features like call routing, voicemail, and on‑hold music. Plans start at $95 per month with a free 7‑day trial and include a set number of answered calls. The platform integrates with existing phone numbers and offers tools for hiring decisions, call calculators, and AI voice generation.
image: https://lobbyvoices.com/opengraph-image/en
layout: provider
modified: '2026-11-17'
name: Lobby
nav: Providers
network: true
overview: 'Lobby is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Receptionist, Voice, Business, and Automation.


  The Lobby catalog on APIs.io includes 1 Spectral governance ruleset.


  Lobby''s developer surface includes documentation, API reference, pricing, and 14 more developer resources.'
plans:
- name: Lobby Plans Pricing
  plan_count: 4
  slug: lobbyvoices-com-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Lobby API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: lobbyvoices-com-rules
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 26.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.68
  coverage:
    artifact_dirs: 16
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 26.7
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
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
screenshot: https://apis.io/screenshots/lobbyvoices-com/lobbyvoices-com-2026-12-08T225107.png
security:
- kind: domain-security
  name: Lobby Domain Security
  slug: lobbyvoices-com-domain-security
  summary_line: TLSv1.3
slug: lobbyvoices-com
tags:
- Artificial Intelligence
- Receptionist
- Voice
- Business
- Automation
website: https://lobbyvoices.com/
---
