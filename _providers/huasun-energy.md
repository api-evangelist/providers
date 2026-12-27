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
  href: https://artifacts.apis.io/huasun-energy/hosts/huasun-energy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/huasun-energy-hosts.yml
- group: other
  href: https://artifacts.apis.io/huasun-energy/vendors/huasun-energy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/huasun-energy-vendors.yml
- group: auth
  href: https://artifacts.apis.io/huasun-energy/security/huasun-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/huasun-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hiive.com/securities/huasun-energy-stock
coverage:
  checked: '2026-12-04'
  detail: The provider's website presents only static HTML without any machine‑readable API specification.
  evidence:
  - status: 200
    url: https://www.huasunsolar.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Huasun Energy is a renewable energy company focused on solar power generation and energy storage solutions. It develops, builds, and operates solar farms and battery systems, aiming to provide clean, reliable electricity to industrial and residential customers. The company emphasizes sustainability, innovative technology, and grid integration to support the transition to low‑carbon energy sources.
layout: provider
modified: '2026-12-04'
name: Huasun Energy
nav: Providers
network: true
overview: Huasun Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 35
score:
  band: minimal
  composite: 2.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.97
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  previous_composite: 2.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/huasun-energy/huasun-energy-2026-12-08T215302.png
security:
- kind: domain-security
  name: Huasun Energy Domain Security
  slug: huasun-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Huasun Energy Vulnerability Disclosure
  slug: huasun-energy-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: huasun-energy
tags:
- Company
website: https://www.hiive.com/securities/huasun-energy-stock
---
