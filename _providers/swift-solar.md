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
api_count: 1
apis:
- description: API reference not publicly documented; attempts to fetch OpenAPI spec returned no data.
  name: Swift Solar API
  slug: swift-solar-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/swift-solar/hosts/swift-solar-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/swift-solar-hosts.yml
- group: other
  href: https://artifacts.apis.io/swift-solar/vendors/swift-solar-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/swift-solar-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.swiftsolar.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.swiftsolar.com/news
- group: auth
  href: https://artifacts.apis.io/swift-solar/security/swift-solar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swift-solar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.swiftsolar.com/
coverage:
  checked: '2026-12-22'
  detail: OpenAPI spec endpoints on api.swiftsolar.com returned no data, indicating no machine‑readable contract is available.
  evidence:
  - status: 0
    url: https://api.swiftsolar.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: Swift Solar is a US‑based solar technology company focused on unlocking the full potential of solar energy through advanced perovskite tandem and silicon technologies. The firm combines scientific founders who pioneered perovskite tandems with manufacturing leaders operating gigawatt‑scale solar factories. Their mission is to deliver ultra‑efficient, cost‑effective solar solutions for a range of applications, from data‑center power to space deployments, while scaling production in the United States.
image: https://cdn.prod.website-files.com/673c2999a50fdcbfdf42a51e/6787d558181c45a97d31b864_meta%20swift.png
layout: provider
modified: '2026-12-22'
name: Swift Solar
nav: Providers
network: true
overview: Swift Solar is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Solar, Energy, Technology, and Manufacturing.
random_paper: 27
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 7.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.5
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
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
  name: Swift Solar Domain Security
  slug: swift-solar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: swift-solar
tags:
- Company
- Solar
- Energy
- Technology
- Manufacturing
website: https://www.swiftsolar.com/
---
