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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/embarktrucks-com/hosts/embarktrucks-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/embarktrucks-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/embarktrucks-com/vendors/embarktrucks-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/embarktrucks-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/embarktrucks-com/packages/embarktrucks-com-packages.yml
  title: ''
  type: SDKs
  url: packages/embarktrucks-com-packages.yml
- group: build
  href: https://artifacts.apis.io/embarktrucks-com/packages/embarktrucks-com-packages.yml
  title: ''
  type: Packages
  url: packages/embarktrucks-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/embarktrucks-com/security/embarktrucks-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/embarktrucks-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.embarktrucks.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/embarktrucks
coverage:
  checked: '2026-12-15'
  detail: Embark wound down in 2023 and was absorbed by Applied Intuition. www.embarktrucks.com now answers 421 Misdirected Request and the apex domain answers 404. The last archived homepage (June 2025) shows only the self-driving semi truck marketing site, with no developer program.
  evidence:
  - status: 421
    url: https://www.embarktrucks.com
  - status: 404
    url: https://embarktrucks.com
  - status: 200
    url: http://web.archive.org/web/20250618073321/https://embarktrucks.com/
  - status: 200
    url: https://www.appliedintuition.com/press-releases/embark
  - status: 200
    url: https://github.com/embarktrucks
  reason: defunct
  state: none
created: '2026-12-15'
description: 'Embark (Embark Technology, Inc., Embark Trucks) was a San Francisco autonomous trucking company that developed a plug-and-play self-driving software system for Class 8 semi trucks, with coverage on US highway freight lanes. It went public via SPAC (Nasdaq: EMBK), wound down operations in early 2023, and was acquired by Applied Intuition in a deal that closed in August 2023. It became a wholly owned subsidiary of Applied Intuition. Its embarktrucks.com site no longer serves content, and the company never published a public developer API.'
image: https://avatars.githubusercontent.com/u/20801827?v=4
layout: provider
modified: '2026-12-15'
name: Embark
nav: Providers
network: true
overview: Embark is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Autonomous Vehicles, Self-Driving Trucks, Trucking, and Freight.
plans:
- name: Embark Plans Pricing
  plan_count: 0
  slug: embarktrucks-com-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Embark Rate Limits
  slug: embarktrucks-com-rate-limits
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 6.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.79
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Embark Domain Security
  slug: embarktrucks-com-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: embarktrucks-com
tags:
- Company
- Autonomous Vehicles
- Self-Driving Trucks
- Trucking
- Freight
- Logistics
- Transportation
website: https://www.embarktrucks.com
---
