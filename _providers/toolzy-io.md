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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 8.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/toolzy-io/llms/toolzy-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/toolzy-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/toolzy-io/mcp/toolzy-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/toolzy-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/toolzy-io/well-known/toolzy-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/toolzy-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/toolzy-io/hosts/toolzy-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/toolzy-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/toolzy-io/vendors/toolzy-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/toolzy-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.toolzy.io/mentions-legales
- group: company
  title: ''
  type: Blog
  url: https://www.toolzy.io/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.toolzy.io/
- group: auth
  href: https://artifacts.apis.io/toolzy-io/security/toolzy-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toolzy-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://toolzy.io/
coverage:
  checked: '2026-11-26'
  detail: The Toolzy website is a JavaScript‑rendered SPA with no machine‑readable API spec discovered.
  evidence:
  - status: 200
    url: https://www.toolzy.io
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: Toolzy is a peer-to-peer tool rental platform that connects individuals and professionals in France, allowing them to list, discover, and rent a wide range of equipment such as drills, pressure washers, and garden tools. Users can browse categories, view listings with photos and prices, and arrange rentals directly through the website, which includes payment via Stripe and insurance guarantees. The service emphasizes affordable, local rentals and community sharing.
image: https://www.toolzy.io/images/optimized/toolzy-app-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at dev.toolzy.io.
  name: Toolzy MCP Server
  slug: toolzy-io-mcp-yml
modified: '2026-11-26'
name: Toolzy
nav: Providers
network: true
overview: 'Toolzy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Tool Rental, Peer-to-Peer, Marketplace, France, and Equipment.


  Toolzy''s developer surface includes engineering blog, documentation, and 8 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 10.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.47
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 68.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Toolzy Domain Security
  slug: toolzy-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: toolzy-io
tags:
- Tool Rental
- Peer-to-Peer
- Marketplace
- France
- Equipment
website: https://toolzy.io/
---
