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
- description: API documented at https://tectonicplates.app/docs (no machine‑readable contract found)
  name: Tectonic Plates API
  slug: tectonic-plates-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/tectonicplates-app/well-known/tectonicplates-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tectonicplates-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/tectonicplates-app/hosts/tectonicplates-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tectonicplates-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/tectonicplates-app/vendors/tectonicplates-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tectonicplates-app-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://tectonicplates.app/login
- group: auth
  href: https://artifacts.apis.io/tectonicplates-app/security/tectonicplates-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tectonicplates-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tectonicplates.app/
- group: docs
  title: ''
  type: Documentation
  url: https://tectonicplates.app/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tectonicplates.app/privacy
- group: company
  title: ''
  type: About
  url: https://tectonicplates.app/about
coverage:
  checked: '2026-11-26'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract found despite docs at https://tectonicplates.app/docs.
  evidence:
  - status: 404
    url: https://tectonicplates.app/openapi.json
  - status: 0
    url: https://api.tectonicplates.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Tectonic Plates is a barbell tracking application that leverages AI assistants like Claude and ChatGPT to plan and adjust lifting programs. Users can connect the app to their AI, receive weekly workout blocks, modify sessions, and track progress with detailed logs. The service is currently free in beta, offering features such as AI‑generated training plans, rest timers, and visual charts of personal bests. It aims to simplify strength training by combining automated planning with manual logging, and provides a privacy policy and contact via Twitter.
image: https://tectonicplates.app/img/screenshot.jpeg
layout: provider
modified: '2026-11-25'
name: Tectonic Plates
nav: Providers
network: true
overview: 'Tectonic Plates is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fitness, Artificial Intelligence, Barbell, Workouts, and Tracking.


  Tectonic Plates'' developer surface includes documentation and 8 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 15.1
      score: 9.7
      weight: 0.15
    base: 11.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.58
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tectonic Plates Domain Security
  slug: tectonicplates-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tectonicplates-app
tags:
- Fitness
- Artificial Intelligence
- Barbell
- Workouts
- Tracking
website: https://tectonicplates.app/
---
