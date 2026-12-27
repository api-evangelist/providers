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
  title: ''
  type: Leadership
  url: http://velontra.com/team/
- group: other
  href: https://artifacts.apis.io/velontra/hosts/velontra-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/velontra-hosts.yml
- group: other
  href: https://artifacts.apis.io/velontra/vendors/velontra-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/velontra-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.velontra.com/
- group: auth
  href: https://artifacts.apis.io/velontra/security/velontra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/velontra-domain-security.yml
- group: company
  title: ''
  type: About
  url: https://velontra.com/about-us/
- group: operate
  title: ''
  type: Contact
  url: https://velontra.com/contact-us/
- group: company
  title: ''
  type: Careers
  url: https://velontra.com/careers/
- group: company
  title: ''
  type: BlogRSS
  url: https://velontra.com/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/velontra
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/velontra
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCgwSEZY1ES6g-je2sKYkwuQ/
coverage:
  checked: '2026-12-24'
  detail: Velontra builds physical jet engines (subsonic turbojets to hypersonic propulsion) and its WordPress site at velontra.com carries only marketing, careers and contact pages, with no developer docs, API host or machine-readable contract (api.velontra.com does not resolve).
  evidence:
  - status: 200
    url: https://www.velontra.com/
  - status: 200
    url: https://velontra.com/about-us/
  - status: 404
    url: https://velontra.com/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-12-24'
description: 'Velontra is a Cincinnati, Ohio aerospace startup (Y Combinator-backed) rapidly building low-cost air-breathing jet propulsion across the Mach spectrum: low-cost turbojet engines for unmanned systems, high-performance supersonic engines and next-generation hypersonic propulsion, developed through rapid design-build-test cycles. It is a hardware company and publishes no public API or developer program.'
image: https://velontra.com/wp-content/uploads/2022/06/Velontra-Horizontal-Logo-1.png
layout: provider
modified: '2026-12-24'
name: Velontra
nav: Providers
network: true
overview: 'Velontra is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aerospace, Jet Propulsion, Hypersonics, and Defense.


  Velontra''s developer surface includes YouTube channel and 11 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.9
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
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
  name: Velontra Domain Security
  slug: velontra-domain-security
  summary_line: TLSv1.3
slug: velontra
tags:
- Company
- Aerospace
- Jet Propulsion
- Hypersonics
- Defense
- Manufacturing
- Hardware
website: https://www.velontra.com/
---
