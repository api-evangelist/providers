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
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Developer guides and documentation for Japan Direct Trucks API (none publicly available)
  name: Guides
  slug: guides
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/japandirecttrucks-com/llms/japandirecttrucks-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/japandirecttrucks-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/japandirecttrucks-com/mcp/japandirecttrucks-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/japandirecttrucks-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/japandirecttrucks-com/hosts/japandirecttrucks-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/japandirecttrucks-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/japandirecttrucks-com/vendors/japandirecttrucks-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/japandirecttrucks-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://japandirecttrucks.com/news
- group: start
  title: ''
  type: Login
  url: https://japandirecttrucks.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://japandirecttrucks.com/guides
- group: auth
  href: https://artifacts.apis.io/japandirecttrucks-com/security/japandirecttrucks-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/japandirecttrucks-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://japandirecttrucks.com/
coverage:
  checked: '2026-11-13'
  detail: No public API documentation or machine-readable contract was found on the provider's site.
  evidence:
  - status: 200
    url: https://japandirecttrucks.com/guides
  reason: no-developer-program
  state: none
created: '2026-11-12'
description: Japan Direct Trucks (JDT) is an American‑owned exporter that purchases Japanese trucks, pickups, SUVs and vans from dealers in Tokyo and ships them to customers worldwide. The company acts as an official exporting partner of the Japanese government through JETRO and has exported over 1,000 vehicles since 2018. It offers live photos, inspection on request, and freight quotes after the destination port is set.
image: https://japandirecttrucks.com/images/og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at japandirecttrucks.com.
  name: Japan Direct Trucks MCP Server
  slug: japandirecttrucks-com-mcp-yml
modified: '2026-11-12'
name: Japan Direct Trucks
nav: Providers
network: true
overview: 'Japan Direct Trucks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Export, Trucks, and Japan.


  Japan Direct Trucks'' developer surface includes documentation and 8 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 10.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.88
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 68.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/japandirecttrucks-com/japandirecttrucks-com-2026-12-08T221614.png
security:
- kind: domain-security
  name: Japan Direct Trucks Domain Security
  slug: japandirecttrucks-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: japandirecttrucks-com
tags:
- Company
- Automotive
- Export
- Trucks
- Japan
website: https://japandirecttrucks.com/
---
