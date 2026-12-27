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
  href: https://artifacts.apis.io/qnovo/hosts/qnovo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/qnovo-hosts.yml
- group: other
  href: https://artifacts.apis.io/qnovo/vendors/qnovo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/qnovo-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://qnovo.com/news
- group: auth
  href: https://artifacts.apis.io/qnovo/security/qnovo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qnovo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qnovo.com
- group: docs
  title: ''
  type: Documentation
  url: https://qnovo.com/technology
- group: company
  title: ''
  type: About
  url: https://qnovo.com/about
- group: company
  title: ''
  type: Blog
  url: https://qnovo.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://qnovo.com/privacy-policy-cookie-notice
coverage:
  checked: '2026-12-24'
  detail: All attempts to fetch OpenAPI specs from api.qnovo.com returned 403 Forbidden.
  evidence:
  - status: 403
    url: https://api.qnovo.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Qnovo develops advanced software that optimizes lithium‑ion battery safety, performance, and longevity for electric vehicles, fleets, data centers and consumer electronics. Their adaptive fast‑charging technology uses predictive analytics and AI to prevent battery failures, extend life, and enable rapid charging, supporting a sustainable electrification future.
image: https://cdn.prod.website-files.com/621686e1d322487f1abc0482/67f05e601e1f16d8c59fa0d3_Qnovo%20Open%20Graph%20Image.png
layout: provider
modified: '2026-12-20'
name: Qnovo
nav: Providers
network: true
overview: 'Qnovo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Battery, Energy, Software, and Electric Vehicles.


  Qnovo''s developer surface includes documentation, engineering blog, and 7 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 9.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.93
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Qnovo Domain Security
  slug: qnovo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: qnovo
tags:
- Company
- Battery
- Energy
- Software
- Electric Vehicles
website: https://qnovo.com
---
