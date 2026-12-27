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
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/streamline-systems/hosts/streamline-systems-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/streamline-systems-hosts.yml
- group: other
  href: https://artifacts.apis.io/streamline-systems/vendors/streamline-systems-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/streamline-systems-vendors.yml
- group: auth
  href: https://artifacts.apis.io/streamline-systems/security/streamline-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/streamline-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://streamlinesystems.ltd/
coverage:
  checked: '2026-12-23'
  detail: streamlinesystems.ltd is a two-page pre-launch site for a GPS-denied navigation hardware module (on sale Q1 2027) with only an early-access email form; no docs, API host, spec, SDK or developer pages exist.
  evidence:
  - status: 200
    url: https://streamlinesystems.ltd/
  - status: 200
    url: https://streamlinesystems.ltd/early-access.html
  - status: 404
    url: https://streamlinesystems.ltd/docs
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Streamline Systems is a Y Combinator-backed hardware startup founded in 2026 and based in San Francisco, building the Streamline Positioning System: GPS-denied navigation for expendable unmanned systems. Its site describes a drop-in GPS replacement for the Ardupilot, INAV and PX4 autopilots that operates day and night over land and water, resists electronic warfare and emits no RF signature; the product is announced as available to buy in Q1 2027. The company publishes no developer program, API or documentation.'
layout: provider
modified: '2026-12-23'
name: Streamline Systems
nav: Providers
network: true
overview: Streamline Systems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Navigation, GPS, Drones, and Hardware.
plans:
- name: Streamline Systems Plans Pricing
  plan_count: 0
  slug: streamline-systems-plans-pricing
random_paper: 33
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.2
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Streamline Systems Domain Security
  slug: streamline-systems-domain-security
  summary_line: TLSv1.3 · DMARC
slug: streamline-systems
tags:
- Company
- Navigation
- GPS
- Drones
- Hardware
- Defense
website: https://streamlinesystems.ltd/
---
