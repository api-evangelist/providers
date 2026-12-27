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
- description: Provides MCP tools list for Nearwick, exposing country directory data.
  name: Nearwick MCP
  slug: nearwick-mcp
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/nearwick-com/llms/nearwick-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nearwick-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/nearwick-com/mcp/nearwick-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nearwick-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/nearwick-com/hosts/nearwick-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nearwick-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nearwick.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nearwick.com/legal/privacy
- group: auth
  href: https://artifacts.apis.io/nearwick-com/security/nearwick-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nearwick-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nearwick.com/
- group: docs
  title: ''
  type: Documentation
  url: https://nearwick.com/help
- group: company
  title: ''
  type: Blog
  url: https://nearwick.com/blog
- group: operate
  title: ''
  type: Support
  url: https://nearwick.com/support
coverage:
  checked: '2026-11-19'
  detail: Nearwick provides an MCP tools list but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://nearwick.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Nearwick provides a global directory of businesses, listing over 136,000 companies across 246 countries. Each entry includes up-to-date details such as the date of information, and the platform allows users to browse by country or search for specific businesses. Nearwick aims to make business information accessible worldwide, supporting users in discovering and exploring enterprises in any region.
layout: provider
mcp_servers:
- description: Remote MCP server at nearwick.com.
  name: Nearwick MCP Server
  slug: nearwick-com-mcp-yml
modified: '2026-11-19'
name: Nearwick
nav: Providers
network: true
overview: 'Nearwick is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Business Directory, Global, Data, and Open Data.


  Nearwick''s developer surface includes documentation, engineering blog, support, and 7 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 13.3
      score: 8.5
      weight: 0.15
    base: 12.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.44
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.0
    operational_transparency: 0.0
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
  previous_composite: 11.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nearwick Domain Security
  slug: nearwick-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nearwick-com
tags:
- Business Directory
- Global
- Data
- Open Data
website: https://nearwick.com/
---
