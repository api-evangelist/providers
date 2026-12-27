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
  score: 7.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Instant 3D printing quote API providing price estimates and checkout links. No authentication required, rate limited per IP.
  name: Formada3D Quote API
  slug: formada3d-quote-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/formada3d-com/conformance/formada3d-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/formada3d-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/formada3d-com/llms/formada3d-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/formada3d-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/formada3d-com/mcp/formada3d-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/formada3d-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/formada3d-com/well-known/formada3d-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/formada3d-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/formada3d-com/hosts/formada3d-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/formada3d-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/formada3d-com/vendors/formada3d-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/formada3d-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://formada3d.com/terrain-builder/media/demo_landscape_v2.mp4
- group: docs
  title: ''
  type: Documentation
  url: https://formada3d.com/guides/
- group: docs
  title: ''
  type: APIReference
  url: https://formada3d.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/formada3d-com/security/formada3d-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/formada3d-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://formada3d.com/
created: '2026-11-08'
description: Formada 3D is a Melbourne‑based 3D printing service offering on‑demand printing of custom designs, prototypes, and small‑batch production. The site showcases a wide catalog of printable items, from paint racks and planters to custom letters and accessories. Customers can upload STL files for instant quotes, choose materials, and have finished parts shipped Australia‑wide. The company emphasizes rapid turnaround, high‑quality prints, and a user‑friendly online shop.
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.formada3d.com.
  name: Formada 3D MCP Server
  slug: formada3d-com-mcp-yml
modified: '2026-11-08'
name: Formada 3D
nav: Providers
network: true
overview: 'Formada 3D is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include 3D Printing, Prototypes, Replacement Parts, Ready‑Made Designs, and Australia Shipping.


  Formada 3D''s developer surface includes documentation, API reference, and 9 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 11.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.9
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 73.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.9
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/formada3d-com/formada3d-com-2026-12-08T210451.png
security:
- kind: domain-security
  name: Formada 3D Domain Security
  slug: formada3d-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: formada3d-com
tags:
- 3D Printing
- Prototypes
- Replacement Parts
- Ready‑Made Designs
- Australia Shipping
website: https://formada3d.com/
---
