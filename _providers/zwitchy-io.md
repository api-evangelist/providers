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
    mcp_registry_listing: na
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
  score: 7.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Travel eSIM API providing data plan management and activation.
  name: Zwitchy API
  slug: zwitchy-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/zwitchy-io/llms/zwitchy-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zwitchy-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/zwitchy-io/mcp/zwitchy-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zwitchy-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/zwitchy-io/well-known/zwitchy-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zwitchy-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/zwitchy-io/hosts/zwitchy-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zwitchy-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/zwitchy-io/vendors/zwitchy-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zwitchy-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zwitchy.io/partners/terms
- group: operate
  title: ''
  type: Support
  url: https://zwitchy.io/help
- group: operate
  title: ''
  type: StatusPage
  url: https://zwitchy.io/status
- group: start
  title: ''
  type: Login
  url: https://zwitchy.io/login
- group: docs
  title: ''
  type: Documentation
  url: https://zwitchy.io/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://zwitchy.io/guides/the-best-esim-setup-for-digital-nomads-and-long-stays
- group: auth
  href: https://artifacts.apis.io/zwitchy-io/security/zwitchy-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zwitchy-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zwitchy.io/
coverage:
  checked: '2026-11-29'
  detail: MCP endpoint requires POST JSON-RPC, no public GET spec available.
  evidence:
  - status: 405
    url: https://zwitchy.io/api/mcp
  reason: auth-required
  state: gated
created: '2026-11-29'
description: Zwitchy provides travel eSIM solutions that enable users to connect to cellular data networks in over 200 countries without needing a physical SIM card. The service offers flexible data plans, seamless activation through a mobile app, and real‑time usage monitoring. Backed by Now On Company Limited, Zwitchy aims to simplify global connectivity for travelers, digital nomads, and remote workers, delivering reliable coverage and transparent pricing across multiple regions.
image: https://zwitchy.io/en/opengraph-image?8fb3789713bc768e
layout: provider
mcp_servers:
- description: Remote MCP server at zwitchy.io.
  name: Now On Company Limited MCP Server
  slug: zwitchy-io-mcp-yml
modified: '2026-11-29'
name: Now On Company Limited
nav: Providers
network: true
overview: 'Now On Company Limited is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, eSIM, Connectivity, Mobile, and Global.


  Now On Company Limited''s developer surface includes support, documentation, getting-started guide, and 10 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 18.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.09
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 76.7
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.1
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
  name: Now On Company Limited Domain Security
  slug: zwitchy-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zwitchy-io
tags:
- Travel
- eSIM
- Connectivity
- Mobile
- Global
website: https://zwitchy.io/
---
