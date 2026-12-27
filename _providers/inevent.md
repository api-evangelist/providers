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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API reference not found; no machine‑readable spec discovered.
  name: InEvent API
  slug: inevent-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/inevent/well-known/inevent-trust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/inevent-trust-security.txt
- group: agent
  href: https://artifacts.apis.io/inevent/well-known/inevent-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inevent-well-known.yml
- group: other
  href: https://artifacts.apis.io/inevent/hosts/inevent-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inevent-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.inevent.com/home
- group: auth
  href: https://artifacts.apis.io/inevent/security/inevent-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/inevent-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/inevent/security/inevent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inevent-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inevent.com
coverage:
  checked: '2026-12-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found after probing known API hosts.
  evidence:
  - status: 404
    url: https://api.inevent.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: InEvent provides an all‑in‑one event management platform enabling virtual, hybrid, and in‑person events. Users can fully customize event experiences, manage registrations, live streaming, networking, and analytics through a unified SaaS solution. The platform supports large‑scale conferences, webinars, trade shows, and community gatherings, offering tools for ticketing, agenda building, sponsor management, and attendee engagement, all hosted securely in the cloud.
image: https://static.inevent.com/images/homepage-meta-image.webp
layout: provider
modified: '2026-12-17'
name: InEvent
nav: Providers
network: true
overview: 'InEvent is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Event Management, Software-as-a-Service, Virtual Events, and Hybrid Events.


  InEvent''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 15.1
      score: 19.9
      weight: 0.15
    base: 9.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.49
  coverage:
    artifact_dirs: 6
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 67.9
    operational_transparency: 9.5
  previous_composite: 10.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: InEvent Domain Security
  slug: inevent-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: trust-center
  name: InEvent Trust Center
  slug: inevent-trust-center
  summary_line: trust center published
slug: inevent
tags:
- Company
- Event Management
- Software-as-a-Service
- Virtual Events
- Hybrid Events
website: https://inevent.com
---
