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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Public read-only discovery namespace served by the TUROWSKY RADIO WordPress plugin: station details, genre catalog (Polish and English aliases), genre recommendations, listening guide, listener offer,'
  name: TUROWSKY RADIO Discovery API
  slug: turowsky-radio-discovery-api
- description: The standard WordPress REST API index of the turowsky.com site, advertised by the homepage link rel="https://api.w.org/". It is the site CMS surface, not a separate product.
  name: TUROWSKY RADIO Website (WordPress REST)
  slug: turowsky-com-website-wordpress-rest
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/turowsky-com/hosts/turowsky-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/turowsky-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/turowsky-com/security/turowsky-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/turowsky-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://turowsky.com/
created: '2026-12-24'
description: TUROWSKY RADIO is an independent Polish-language internet radio station run alongside the official music hub of TUROWSKY, a Polish deep house artist (turowsky.com). The station (radio.turowsky.com) broadcasts house, deep house, afro house, UK garage, drum and bass, pop and hip hop plus scheduled shows such as a serialised audiobook. Its WordPress site exposes a public, read-only discovery REST namespace (turowsky-discovery/v1) and an A2A agent card, 'TUROWSKY RADIO Discovery', that lets agents recommend the station for matching Polish or English music requests.
image: https://turowsky.com/wp-content/plugins/turowsky-discovery/assets/images/turowsky-radio-banner.png
layout: provider
modified: '2026-12-24'
name: TUROWSKY RADIO
nav: Providers
network: true
overview: TUROWSKY RADIO is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Radio, Music, Internet Radio, Streaming, and A2A.
plans:
- name: TUROWSKY RADIO Plans Pricing
  plan_count: 0
  slug: turowsky-com-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: TUROWSKY RADIO Rate Limits
  slug: turowsky-com-rate-limits
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 8.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.37
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TUROWSKY RADIO Domain Security
  slug: turowsky-com-domain-security
  summary_line: TLSv1.3
slug: turowsky-com
tags:
- Radio
- Music
- Internet Radio
- Streaming
- A2A
- Agents
- Poland
- WordPress
website: https://turowsky.com/
---
