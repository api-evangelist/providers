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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/triphook-me/llms/triphook-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/triphook-me-llms.txt
- group: other
  href: https://artifacts.apis.io/triphook-me/hosts/triphook-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/triphook-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/triphook-me/vendors/triphook-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/triphook-me-vendors.yml
- group: auth
  href: https://artifacts.apis.io/triphook-me/security/triphook-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/triphook-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://triphook.me/
- group: docs
  title: ''
  type: Documentation
  url: https://triphook.me/help
- group: start
  title: ''
  type: GettingStarted
  url: https://triphook.me/about
- group: operate
  title: ''
  type: Support
  url: https://triphook.me/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://triphook.me/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://triphook.me/privacy
coverage:
  checked: '2026-11-27'
  detail: No public API documentation or machine‑readable contract was found on the provider’s hosts.
  evidence:
  - status: 404
    url: https://api.triphook.me/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-27'
description: TripHook is a travel search platform that helps users discover trips based on mood, budget, and preferences. By allowing travelers to set a feeling and parameters, the service curates destinations, activities, and price estimates, integrating weather data and local events to provide personalized recommendations. The platform aims to simplify trip planning and connect users with like‑minded travelers, offering tools for mood‑based searches, budgeting, and itinerary suggestions.
image: https://triphook.me/invite-og-a98285fabd.jpg
layout: provider
modified: '2026-11-27'
name: TripHook
nav: Providers
network: true
overview: 'TripHook is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Search, Mood, Budgets, and Community.


  TripHook''s developer surface includes documentation, getting-started guide, support, and 7 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 14.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.58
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
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.6
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: TripHook Domain Security
  slug: triphook-me-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: triphook-me
tags:
- Travel
- Search
- Mood
- Budgets
- Community
website: https://triphook.me/
---
