---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 8.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Geometry and CAD file metadata extraction API.
  name: Caliper API
  slug: caliper-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/caliper-fit/conformance/caliper-fit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/caliper-fit-conformance.yml
- group: agent
  href: https://artifacts.apis.io/caliper-fit/llms/caliper-fit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/caliper-fit-llms.txt
- group: other
  href: https://artifacts.apis.io/caliper-fit/a2a/caliper-fit-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/caliper-fit-a2a.yml
- group: agent
  href: https://artifacts.apis.io/caliper-fit/mcp/caliper-fit-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/caliper-fit-mcp.yml
- group: agent
  href: https://artifacts.apis.io/caliper-fit/well-known/caliper-fit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/caliper-fit-well-known.yml
- group: other
  href: https://artifacts.apis.io/caliper-fit/hosts/caliper-fit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/caliper-fit-hosts.yml
- group: auth
  href: https://artifacts.apis.io/caliper-fit/security/caliper-fit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/caliper-fit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://caliper.fit/
- group: docs
  title: ''
  type: APIReference
  url: https://caliper.fit/mcp/manifest
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://caliper.fit/privacy
- group: other
  href: https://artifacts.apis.io/caliper-fit/privacy/caliper-fit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/caliper-fit-privacy-policy.yml
created: '2026-10-30'
description: Caliper provides a Geometry and CAD file metadata extraction API. It accepts 3D geometry files via URL or base64 and returns structured statistics such as bounding boxes, triangle counts, manifold analysis, point cloud statistics, and more. Files under 150KB are processed for free, while larger files are billed at $0.02 per MB with optional card surcharge. The service operates as an MCP server with no signup required, supporting formats like STL, OBJ, PLY, PCD, LAS/LAZ, and glTF/GLB, with upcoming support for STEP and IGES.
layout: provider
mcp_servers:
- description: Remote MCP server at caliper.fit.
  name: caliper-fit MCP Server
  slug: caliper-fit-mcp-yml
modified: '2026-10-30'
name: caliper-fit
nav: Providers
network: true
overview: 'caliper-fit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Geometry, CAD, Metadata, and MCP.


  caliper-fit''s developer surface includes API reference and 10 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 15.1
      score: 9.4
      weight: 0.15
    base: 11.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.82
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 71.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.8
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/caliper-fit/caliper-fit-2026-11-03T123022.png
security:
- kind: domain-security
  name: caliper-fit Domain Security
  slug: caliper-fit-domain-security
  summary_line: TLSv1.3
slug: caliper-fit
tags:
- Company
- Geometry
- CAD
- Metadata
- MCP
website: https://caliper.fit/
---
