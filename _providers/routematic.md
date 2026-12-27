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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/routematic/well-known/routematic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/routematic-well-known.yml
- group: other
  href: https://artifacts.apis.io/routematic/hosts/routematic-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/routematic-hosts.yml
- group: other
  href: https://artifacts.apis.io/routematic/vendors/routematic-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/routematic-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://routematic.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://routematic.com/news/
- group: company
  title: ''
  type: Blog
  url: https://routematic.com/blog/
- group: auth
  href: https://artifacts.apis.io/routematic/security/routematic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/routematic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://routematic.com
coverage:
  checked: '2026-12-21'
  detail: No OpenAPI or other machine-readable spec found; attempted https://api.routematic.com/openapi.json returned 404.
  evidence:
  - status: 404
    url: https://api.routematic.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: RouteMatic, part of Nivaata Systems Pvt. Ltd., provides a cloud‑based employee transportation platform that streamlines corporate commute management. Founded in 2013, it offers Transport‑as‑a‑Service solutions including TaaS, a SuperApp, parking, dynamic shift transport, and corporate car rentals. Serving over 300 organizations across 23 cities, RouteMatic emphasizes AI‑driven routing, sustainability, and 24/7 support, with certifications such as ISO 27001 and ISO 27701.
image: https://routematic.com/wp-content/uploads/RouteMatic-OG-1200x630.png
layout: provider
modified: '2026-12-20'
name: Routematic
nav: Providers
network: true
overview: 'Routematic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Employee Transport, Corporate Mobility, Transport-as-a-Service, Super App, and Parking Management.


  Routematic''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 7.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.79
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Routematic Domain Security
  slug: routematic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: routematic
tags:
- Employee Transport
- Corporate Mobility
- Transport-as-a-Service
- Super App
- Parking Management
- Shift Transport
- Fleet Management
- Software-as-a-Service
website: https://routematic.com
---
