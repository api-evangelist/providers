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
- group: other
  href: https://artifacts.apis.io/nextnav/hosts/nextnav-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nextnav-hosts.yml
- group: other
  href: https://artifacts.apis.io/nextnav/vendors/nextnav-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nextnav-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://nextnav.com/news/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://nextnav.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.nextnav.com/
- group: auth
  href: https://artifacts.apis.io/nextnav/security/nextnav-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nextnav-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nextnav.com
coverage:
  checked: '2026-12-17'
  detail: Developer portal provides HTML docs but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract was found.
  evidence:
  - status: 200
    url: https://nextnav.com/developers/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: NextNav is a leader in next‑generation 3D Positioning, Navigation, and Timing (PNT) solutions. The company provides accurate vertical location services, resilient terrestrial PNT, and indoor geolocation for public safety, critical infrastructure, and location‑based applications. It leverages licensed low‑band spectrum and 5G to deliver reliable, high‑precision positioning for telecom, emergency services, and enterprise developers.
image: https://i0.wp.com/nextnav.com/wp-content/uploads/2020/12/hero-video-poster.jpg?w=2600&quality=85&strip=color&ssl=1
layout: provider
modified: '2026-12-17'
name: NextNav
nav: Providers
network: true
overview: 'NextNav is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Geolocation, Positioning, 3D, and Public Safety.


  NextNav''s developer surface includes documentation and 6 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 15.1
      score: 4.2
      weight: 0.15
    base: 8.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.09
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NextNav Domain Security
  slug: nextnav-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nextnav
tags:
- Company
- Geolocation
- Positioning
- 3D
- Public Safety
website: https://nextnav.com
---
