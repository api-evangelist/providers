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
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://finwavesemi.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FinwaveSemi
- group: other
  href: https://artifacts.apis.io/finwave-semiconductor/hosts/finwave-semiconductor-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/finwave-semiconductor-hosts.yml
- group: other
  href: https://artifacts.apis.io/finwave-semiconductor/vendors/finwave-semiconductor-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/finwave-semiconductor-vendors.yml
- group: auth
  href: https://artifacts.apis.io/finwave-semiconductor/security/finwave-semiconductor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finwave-semiconductor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://finwavesemi.com
coverage:
  checked: '2026-12-22'
  detail: No OpenAPI, AsyncAPI, GraphQL, or gRPC/WSDL spec found on discovered hosts.
  evidence:
  - status: no-response
    url: https://api.finwavesemi.com/openapi.json
  - status: no-response
    url: https://api.finwavesemi.com/graphql
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Finwave Semiconductor designs and manufactures advanced semiconductor components for high‑frequency and power‑efficient applications. The company focuses on innovative silicon‑on‑insulator (SOI) technologies, delivering custom ASICs and RF modules to automotive, aerospace, and telecommunications sectors. Their solutions emphasize low latency, high reliability, and scalable integration for next‑generation electronic systems, supporting both legacy and emerging standards.
layout: provider
modified: '2026-12-01'
name: Finwave Semiconductor
nav: Providers
network: true
overview: Finwave Semiconductor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Hardware, RF, and ASIC.
random_paper: 4
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 6.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.24
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.5
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Finwave Semiconductor Domain Security
  slug: finwave-semiconductor-domain-security
  summary_line: TLSv1.3
slug: finwave-semiconductor
tags:
- Company
- Semiconductors
- Hardware
- RF
- ASIC
website: https://finwavesemi.com
---
