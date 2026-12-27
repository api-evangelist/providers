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
  band: agent-aware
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
    mcp_server: verified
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
  score: 8.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/aidatanorge-no/mcp/aidatanorge-no-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/aidatanorge-no-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/aidatanorge-no/hosts/aidatanorge-no-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aidatanorge-no-hosts.yml
- group: other
  href: https://artifacts.apis.io/aidatanorge-no/vendors/aidatanorge-no-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aidatanorge-no-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aidatanorge-no/security/aidatanorge-no-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aidatanorge-no-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aidatanorge.no/
coverage:
  checked: '2026-10-29'
  detail: No machine‑readable API specification was found on the provider's site.
  evidence:
  - status: 200
    url: https://aidatanorge.no/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Aidata Norge provides a Nordic financial data platform for AI agents, offering semantic search across company filings, macroeconomic data, energy prices, and commodities. The service aggregates and indexes over a million data points, delivering real-time day-ahead power prices for all Nordic bidding zones, detailed company information for Norway, Denmark, and Finland, and comprehensive macro context. It enables analysts and AI applications to perform due‑diligence‑ready queries, cross‑referencing financial reports with market trends, all without requiring an API key.
layout: provider
modified: '2026-10-29'
name: aidatanorge-no
nav: Providers
network: true
overview: aidatanorge-no is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Artificial Intelligence, Data, and Nordic.
random_paper: 17
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 4.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.72
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 48.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aidatanorge-no/aidatanorge-no-2026-11-03T120451.png
security:
- kind: domain-security
  name: aidatanorge-no Domain Security
  slug: aidatanorge-no-domain-security
  summary_line: TLSv1.3 · DMARC
slug: aidatanorge-no
tags:
- Company
- Finance
- Artificial Intelligence
- Data
- Nordic
website: https://aidatanorge.no/
---
