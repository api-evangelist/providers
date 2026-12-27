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
  href: https://artifacts.apis.io/tuesday-labs/hosts/tuesday-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tuesday-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/tuesday-labs/vendors/tuesday-labs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tuesday-labs-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tuesday-labs/security/tuesday-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tuesday-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tuesdaylabs.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tuesdaylabs.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://tuesdaylabs.com/privacy
coverage:
  checked: '2026-12-24'
  detail: tuesdaylabs.com is a consumer site for the Voxel home robot (reservations, shop, privacy, reservation terms) with no developer, docs or API section; /developers, /docs and /api return 404 and api.tuesdaylabs.com does not resolve.
  evidence:
  - status: 200
    url: https://tuesdaylabs.com/
  - status: 404
    url: https://tuesdaylabs.com/developers
  - status: 404
    url: https://tuesdaylabs.com/docs
  - status: 404
    url: https://tuesdaylabs.com/api
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Tuesday Labs is a venture-backed robotics company based in New York City, backed by Y Combinator, that engineers home robots which tidy the home for you. Its first product is Voxel Series-1, a robot butler with seven-degree-of-freedom arms that resets rooms, finds misplaced items, fetches objects and tends plants, sold through refundable reservations. The company publishes no public API, SDK or developer program.
image: https://tuesdaylabs.com/og/default.jpg
layout: provider
modified: '2026-12-24'
name: Tuesday Labs
nav: Providers
network: true
overview: Tuesday Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Home Robotics, Consumer Hardware, and Smart Home.
random_paper: 30
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.7
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tuesday Labs Domain Security
  slug: tuesday-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tuesday-labs
tags:
- Company
- Robotics
- Home Robotics
- Consumer Hardware
- Smart Home
- Y Combinator
website: https://www.tuesdaylabs.com
---
