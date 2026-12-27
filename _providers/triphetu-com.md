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
    consent_identity: signal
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/triphetu-com/well-known/triphetu-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/triphetu-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/triphetu-com/hosts/triphetu-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/triphetu-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/triphetu-com/vendors/triphetu-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/triphetu-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/triphetu-com/security/triphetu-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/triphetu-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://triphetu.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://triphetu.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://triphetu.com/terms
- group: operate
  title: ''
  type: Support
  url: https://triphetu.com/support
- group: other
  title: ''
  type: x-coverage
  url: https://api.triphetu.com/openapi.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.triphetu.com/api/mcp
  - status: 200
    url: https://triphetu.com/
  reason: partner-login
  state: gated
created: '2026-11-27'
description: Triphetu provides a group trip planning app that lets friends coordinate routes, schedules, expenses, and real‑time updates. Users can create itineraries, vote on stops, share photos, and settle costs automatically. The platform integrates AI assistance for itinerary suggestions and supports live tracking during trips. It offers features like shared maps, expense splitting, chat, and AI‑driven recommendations, aiming to simplify collaborative travel planning.
image: https://triphetu.com/share/og-image.png
layout: provider
modified: '2026-11-27'
name: Triphetu
nav: Providers
network: true
overview: 'Triphetu is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Trip Planning, Group Travel, Live Map, AI Assistant, and Travel App.


  Triphetu''s developer surface includes support and 8 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 17.9
      score: 8.5
      weight: 0.15
    base: 9.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.75
  coverage:
    artifact_dirs: 7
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Triphetu Domain Security
  slug: triphetu-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: triphetu-com
tags:
- Trip Planning
- Group Travel
- Live Map
- AI Assistant
- Travel App
website: https://triphetu.com/
---
