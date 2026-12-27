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
  href: https://artifacts.apis.io/menovex/hosts/menovex-hosts.yml
  title: ''
  type: Hosts
  url: hosts/menovex-hosts.yml
- group: auth
  href: https://artifacts.apis.io/menovex/security/menovex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/menovex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://menovex.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://medical.menovex.com
coverage:
  checked: '2026-12-16'
  detail: The provider's documentation site (https://medical.menovex.com) serves static HTML without any machine‑readable OpenAPI, GraphQL or other contract, and no spec could be discovered despite probing common endpoints.
  evidence:
  - status: 404
    url: https://medical.menovex.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-15'
description: Menovex Medical Technology (Shenzhen) Co., Ltd. provides advanced laser solutions for medical, industrial and research applications. Their portfolio includes the Grandark fiber laser series, the Tamburo urological laser, and comprehensive CDMO services for laser-based medical devices. The company emphasizes regulatory compliance, offering CE MDR certification for European markets and FDA clearance in the United States, and delivers end‑to‑end product development from design through manufacturing and post‑market support.
layout: provider
modified: '2026-12-15'
name: Menovex
nav: Providers
network: true
overview: Menovex is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Medical, Lasers, Photonics, Manufacturing, and China.
random_paper: 10
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 12.1
      score: 1.1
      weight: 0.15
    base: 6.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.67
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Menovex Domain Security
  slug: menovex-domain-security
  summary_line: TLSv1.2
slug: menovex
tags:
- Medical
- Lasers
- Photonics
- Manufacturing
- China
- Company
website: https://menovex.com
---
