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
    agentic_access: derived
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
  score: 9.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: EVLease.net Agentic Access
  operation_count: 2
  slug: evlease-net-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: Read‑only public API offering electric vehicle lease, salary‑sacrifice, loan and charger offers across multiple countries.
  name: EVLease Public Data API
  slug: evlease-public-data-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/evlease-net/agentic-access/evlease-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/evlease-net-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/evlease-net/rules/evlease-net-rules.yml
  title: ''
  type: Spectral
  url: rules/evlease-net-rules.yml
- group: design
  href: https://artifacts.apis.io/evlease-net/conformance/evlease-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/evlease-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/evlease-net/llms/evlease-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evlease-net-llms.txt
- group: build
  href: https://artifacts.apis.io/evlease-net/mcp/evlease-net-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/evlease-net-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/evlease-net/mcp/evlease-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/evlease-net-mcp.yml
- group: agent
  href: https://artifacts.apis.io/evlease-net/well-known/evlease-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/evlease-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/evlease-net/hosts/evlease-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evlease-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/evlease-net/vendors/evlease-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/evlease-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://evlease.net/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://evlease.net/legal/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://evlease.net/developers
- group: company
  title: ''
  type: Blog
  url: https://evlease.net/blog
- group: auth
  href: https://artifacts.apis.io/evlease-net/security/evlease-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evlease-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://evlease.net
- group: docs
  title: ''
  type: Documentation
  url: https://evlease.net/openapi.json
- group: docs
  title: ''
  type: APIReference
  url: https://evlease.net/openapi.json
created: '2026-12-13'
description: EVLease.net provides a public, read‑only API offering electric vehicle lease and finance deals across multiple markets, including US, UK, EU and Germany. The service aggregates verified lease offers, calculates effective monthly costs, and publishes data under a CC‑BY‑4.0 license. Users can retrieve price lists and seller information via simple endpoints without authentication.
image: https://evlease.net/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at evlease.net.
  name: EVLease.net MCP Server
  slug: evlease-net-mcp-yml
modified: '2026-12-13'
name: EVLease.net
nav: Providers
network: true
overview: 'EVLease.net is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electric Vehicles, Leasing, and Finance.


  The EVLease.net catalog on APIs.io includes 1 Spectral governance ruleset.


  EVLease.net''s developer surface includes engineering blog, documentation, API reference, and 14 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: EVLease.net API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: evlease-net-rules
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 15.1
      score: 14.8
      weight: 0.15
    base: 18.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.79
  coverage:
    artifact_dirs: 13
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 76.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.8
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EVLease.net Domain Security
  slug: evlease-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: evlease-net
tags:
- Company
- Electric Vehicles
- Leasing
- Finance
website: https://evlease.net
---
