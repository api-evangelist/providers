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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides access to Qalimo rental management data via the Model Context Protocol (MCP) as described in the help center.
  name: Qalimo MCP Connector
  slug: qalimo-mcp-connector
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/qalimo-fr/llms/qalimo-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qalimo-fr-llms.txt
- group: agent
  href: https://artifacts.apis.io/qalimo-fr/mcp/qalimo-fr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/qalimo-fr-mcp.yml
- group: agent
  href: https://artifacts.apis.io/qalimo-fr/well-known/qalimo-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/qalimo-fr-well-known.yml
- group: other
  href: https://artifacts.apis.io/qalimo-fr/hosts/qalimo-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qalimo-fr-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.qalimo.fr/
- group: auth
  href: https://artifacts.apis.io/qalimo-fr/security/qalimo-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qalimo-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qalimo.fr/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://help.qalimo.fr/mcp
  - status: 401
    url: https://api.qalimo.fr/mcp
  reason: partner-login
  state: gated
created: '2026-11-22'
description: Qalimo is a French SaaS platform offering an all‑in‑one rental property management software. It automates rent collection, lease management, accounting, and banking synchronization, providing landlords with tools to manage tenants, contracts, and finances efficiently. The service includes a 30‑day free trial and is rated 4.9/5 by users.
layout: provider
mcp_servers:
- description: Remote MCP server at help.qalimo.fr.
  name: Qalimo MCP Server
  slug: qalimo-fr-mcp-yml
modified: '2026-11-22'
name: Qalimo
nav: Providers
network: true
overview: 'Qalimo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software-as-a-Service, Property Management, Real Estate, France, and Rental Software.


  Qalimo''s developer surface includes documentation and 6 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 9.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.94
  coverage:
    artifact_dirs: 7
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 71.7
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
  previous_composite: 7.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Qalimo Domain Security
  slug: qalimo-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: qalimo-fr
tags:
- Software-as-a-Service
- Property Management
- Real Estate
- France
- Rental Software
website: https://qalimo.fr/
---
