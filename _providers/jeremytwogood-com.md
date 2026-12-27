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
    mcp_registry_listing: listed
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
  score: 6.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API discovered via MCP endpoint, no OpenAPI spec available.
  name: jeremytwogood API
  slug: api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/jeremytwogood-com/llms/jeremytwogood-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jeremytwogood-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/jeremytwogood-com/mcp/jeremytwogood-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jeremytwogood-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/jeremytwogood-com/well-known/jeremytwogood-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jeremytwogood-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/jeremytwogood-com/hosts/jeremytwogood-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jeremytwogood-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/jeremytwogood-com/vendors/jeremytwogood-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jeremytwogood-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/jeremytwogood-com/security/jeremytwogood-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jeremytwogood-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jeremytwogood.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.jeremytwogood.com/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://www.jeremytwogood.com/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://www.jeremytwogood.com/mcp
- group: operate
  title: ''
  type: Contact
  url: https://www.jeremytwogood.com/
coverage:
  checked: '2026-11-13'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found despite MCP endpoint indicating API surface.
  evidence:
  - status: 200
    url: https://www.jeremytwogood.com/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Jeremy Twogood is a Toronto‑based multimedia producer and video editor with twenty years of experience across broadcast, documentary, and corporate production. He also builds AI‑native production workflows and offers open tools via an MCP server, including profile, project listings, AI builds, and booking services.
image: https://jeremytwogood.com/og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.jeremytwogood.com.
  name: Jeremy Twogood MCP Server
  slug: jeremytwogood-com-mcp-yml
modified: '2026-11-12'
name: Jeremy Twogood
nav: Providers
network: true
overview: 'Jeremy Twogood is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Multimedia, Video Editing, AI Tools, and Toronto.


  Jeremy Twogood''s developer surface includes documentation, API reference, getting-started guide, and 8 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 12.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.32
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.3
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
screenshot: https://apis.io/screenshots/jeremytwogood-com/jeremytwogood-com-2026-12-08T221714.png
security:
- kind: domain-security
  name: Jeremy Twogood Domain Security
  slug: jeremytwogood-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: jeremytwogood-com
tags:
- Company
- Multimedia
- Video Editing
- AI Tools
- Toronto
website: https://jeremytwogood.com/
---
