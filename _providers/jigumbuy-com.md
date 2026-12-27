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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: JIGUMBUY (지금사) Agentic Access
  operation_count: 5
  slug: jigumbuy-com-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- description: Korean PC parts price comparison API providing product search, price history and MCP tools.
  name: JIGUMBUY API
  slug: jigumbuy-api
- baseURL: https://jigumbuy.com
  baseurl_source: declared
  description: The Ask API from JIGUMBUY (지금사), for ask.
  name: JIGUMBUY (지금사) Ask API
  slug: jigumbuy-com-ask-api
- baseURL: https://jigumbuy.com
  baseurl_source: declared
  description: The Mcp API from JIGUMBUY (지금사), for mcp.
  name: JIGUMBUY (지금사) MCP API
  slug: jigumbuy-com-mcp-api
- baseURL: https://jigumbuy.com
  baseurl_source: declared
  description: The Price History API from JIGUMBUY (지금사), for price history.
  name: JIGUMBUY (지금사) Price History API
  slug: jigumbuy-com-price-history-api
- baseURL: https://jigumbuy.com
  baseurl_source: declared
  description: The Search API from JIGUMBUY (지금사), for search.
  name: JIGUMBUY (지금사) Search API
  slug: jigumbuy-com-search-api
- baseURL: https://jigumbuy.com
  baseurl_source: declared
  description: The .well Known API from JIGUMBUY (지금사), for .well known.
  name: JIGUMBUY (지금사) .well Known API
  slug: jigumbuy-com-well-known-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/jigumbuy-com/agentic-access/jigumbuy-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jigumbuy-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/jigumbuy-com/rules/jigumbuy-com-rules.yml
  title: ''
  type: Spectral
  url: rules/jigumbuy-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/jigumbuy-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/jigumbuy-com/errors/jigumbuy-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jigumbuy-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jigumbuy-com/conformance/jigumbuy-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jigumbuy-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jigumbuy-com/llms/jigumbuy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jigumbuy-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/jigumbuy-com/mcp/jigumbuy-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jigumbuy-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/jigumbuy-com/well-known/jigumbuy-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jigumbuy-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/jigumbuy-com/hosts/jigumbuy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jigumbuy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/jigumbuy-com/vendors/jigumbuy-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jigumbuy-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jigumbuy.com/terms
- group: start
  title: ''
  type: Sandbox
  url: https://jigumbuy.com/products/console
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jigumbuy.com/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://jigumbuy.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://jigumbuy.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/jigumbuy-com/security/jigumbuy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jigumbuy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jigumbuy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://jigumbuy.com/openapi.json
- group: agent
  title: ''
  type: MCP
  url: https://jigumbuy.com/mcp
created: '2026-12-13'
description: JIGUMBUY (지금사) provides a Korean PC parts price comparison platform, offering aggregated price data, historical price trends, and a searchable API for product details. Users can query product prices, compatibility, and receive up-to-date information across components like CPUs, GPUs, RAM, SSDs, and even laptops. The service includes an MCP endpoint for tool integration and aims to simplify PC building decisions with transparent pricing and comparison features.
image: https://jigumbuy.com/og-image.png?v=price-please-20260913
layout: provider
mcp_servers:
- description: Remote MCP server at jigumbuy.com.
  name: JIGUMBUY (지금사) MCP Server
  slug: jigumbuy-com-mcp-yml
modified: '2026-12-13'
name: JIGUMBUY (지금사)
nav: Providers
network: true
overview: 'JIGUMBUY (지금사) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Ask API, MCP API, Price History API, and 3 more. Tagged areas include Company, PC Parts, Price Comparison, and Korean.


  The JIGUMBUY (지금사) catalog on APIs.io includes 1 Spectral governance ruleset.


  JIGUMBUY (지금사)''s developer surface includes sandbox, API reference, documentation, and 16 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: JIGUMBUY (지금사) API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: jigumbuy-com-rules
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 15.1
      score: 14.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.59
  coverage:
    artifact_dirs: 15
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 49.3
    developer_ergonomics: 38.8
    discoverability: 76.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: unknown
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
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: JIGUMBUY (지금사) Domain Security
  slug: jigumbuy-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: jigumbuy-com
tags:
- Company
- PC Parts
- Price Comparison
- Korean
website: https://jigumbuy.com/
---
