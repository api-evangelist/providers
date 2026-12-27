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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Developer portal for Podstow providing API documentation and resources.
  name: Podstow API
  slug: podstow-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/podstow-app/well-known/podstow-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/podstow-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/podstow-app/hosts/podstow-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/podstow-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/podstow-app/vendors/podstow-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/podstow-app-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.podstow.app/
- group: auth
  href: https://artifacts.apis.io/podstow-app/security/podstow-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/podstow-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://podstow.app/
coverage:
  checked: '2026-11-21'
  detail: Developer portal pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing common spec endpoints.
  evidence:
  - status: 403
    url: https://dev.podstow.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Podstow provides a personal listen‑later podcast service that lets users save web articles, AI‑assistant outputs, and other content to enjoy later during commutes, workouts, or chores. The platform offers a web app and progressive web app with offline capabilities, allowing seamless capture and playback of saved items. It emphasizes privacy, with a clear description meta stating its purpose, and presents a modern UI built with responsive design. The service targets users who want to curate and revisit content in audio form, integrating with browsers and mobile devices for convenient listening.
layout: provider
modified: '2026-11-21'
name: Podstow
nav: Providers
network: true
overview: 'Podstow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Podcasts, Listen Later, Personal, Web App, and PWA.


  Podstow''s developer surface includes documentation and 5 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 7.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.13
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Podstow Domain Security
  slug: podstow-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: podstow-app
tags:
- Podcasts
- Listen Later
- Personal
- Web App
- PWA
website: https://podstow.app/
---
