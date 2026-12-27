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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/aloha-fyi/llms/aloha-fyi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aloha-fyi-llms.txt
- group: other
  href: https://artifacts.apis.io/aloha-fyi/hosts/aloha-fyi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aloha-fyi-hosts.yml
- group: other
  href: https://artifacts.apis.io/aloha-fyi/vendors/aloha-fyi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aloha-fyi-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.aloha.fyi/blog
- group: auth
  href: https://artifacts.apis.io/aloha-fyi/security/aloha-fyi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aloha-fyi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aloha.fyi/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aloha.fyi/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aloha.fyi/privacy
- group: commercial
  href: https://artifacts.apis.io/aloha-fyi/terms/aloha-fyi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aloha-fyi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aloha-fyi/privacy/aloha-fyi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aloha-fyi-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/aloha-fyi/ai-preferences/aloha-fyi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aloha-fyi-ai-preferences.yml
coverage:
  checked: '2026-11-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's API host.
  evidence:
  - status: 404
    url: https://api.aloha.fyi/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: ALOHA.FYI is an AI‑powered Hawaiian travel concierge that helps visitors discover, plan, and book tours, activities, and stays across Oʻahu, Maui, Kauaʻi, and the Big Island. It aggregates referrals to operators, provides AI‑generated itineraries, and earns commissions on bookings. The service emphasizes privacy, with a clear policy outlining data collection and use.
image: https://www.aloha.fyi/img/og-image.jpg
layout: provider
modified: '2026-11-01'
name: ALOHA.FYI
nav: Providers
network: true
overview: 'ALOHA.FYI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Tours, Activities, and AI Concierge.


  ALOHA.FYI''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 10.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.16
  coverage:
    artifact_dirs: 13
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aloha-fyi/aloha-fyi-2026-12-08T192016.png
security:
- kind: domain-security
  name: ALOHA.FYI Domain Security
  slug: aloha-fyi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aloha-fyi
tags:
- Tours
- Activities
- AI Concierge
website: https://aloha.fyi/
---
