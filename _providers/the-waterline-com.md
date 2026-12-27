---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: The Waterline Agentic Access
  operation_count: 4
  slug: the-waterline-com-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://the-waterline.com/api/v1
  baseurl_source: declared
  description: 'Read-only JSON for every number published on The Waterline: the API index, latest readings of every series, key statistics, and the full history of any one series. No key; attribution with a link to t'
  name: The Waterline Data API
  slug: data-api
- description: Remote Streamable HTTP MCP server exposing the same public data as read-only tools (search, fetch, latest, series, stats); no key.
  name: The Waterline Data MCP Server
  slug: mcp
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/the-waterline-com/agentic-access/the-waterline-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/the-waterline-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/the-waterline-com/rate-limits/the-waterline-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/the-waterline-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/the-waterline-com/plans/the-waterline-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/the-waterline-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/the-waterline-com/rules/the-waterline-com-rules.yml
  title: ''
  type: Spectral
  url: rules/the-waterline-com-rules.yml
- group: design
  href: https://artifacts.apis.io/the-waterline-com/conventions/the-waterline-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/the-waterline-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/the-waterline-com/errors/the-waterline-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/the-waterline-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/the-waterline-com/conformance/the-waterline-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/the-waterline-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/the-waterline-com/llms/the-waterline-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/the-waterline-com-llms.txt
- group: build
  href: https://artifacts.apis.io/the-waterline-com/mcp/the-waterline-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/the-waterline-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/the-waterline-com/mcp/the-waterline-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/the-waterline-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/the-waterline-com/hosts/the-waterline-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/the-waterline-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/the-waterline-com/vendors/the-waterline-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/the-waterline-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/the-waterline-com/security/the-waterline-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-waterline-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://the-waterline.com
- group: docs
  title: ''
  type: Documentation
  url: https://the-waterline.com/api
- group: agent
  title: ''
  type: LLMsTxt
  url: https://the-waterline.com/llms.txt
- group: operate
  title: ''
  type: Support
  url: https://the-waterline.com/contact
- group: company
  title: ''
  type: Blog
  url: https://the-waterline.com/issues
- group: other
  title: ''
  type: RSSFeed
  url: https://the-waterline.com/rss.xml
- group: company
  title: ''
  type: About
  url: https://the-waterline.com/about
created: '2026-12-16'
description: The Waterline (the-waterline.com) publishes Western US water data -- reservoir storage and levels, drought, snowpack, streamflow and CVP/SWP allocations -- pulled daily from the Bureau of Reclamation, USGS, the US Drought Monitor and state agencies, with a weekly brief. It offers a free, keyless, CORS-open JSON Data API described by OpenAPI 3.1 and a remote MCP server for AI assistants. One of several sister sites from the same publisher, each profiled separately.
image: https://the-waterline.com/charts/reservoir/tracked-total/chart.png
layout: provider
mcp_servers:
- description: Remote MCP server at the-waterline.com over streamable HTTP; 5 tools listed.
  name: The Waterline Data MCP server
  slug: the-waterline-data-mcp-server
modified: '2026-12-16'
name: The Waterline
nav: Providers
network: true
overview: 'The Waterline publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Data API, and 1 more. Tagged areas include Company, Water, Drought, Reservoirs, and Open Data.


  The The Waterline catalog on APIs.io includes 1 Spectral governance ruleset.


  The Waterline''s developer surface includes documentation, support, engineering blog, and 17 more developer resources.'
plans:
- name: The Waterline Plans Pricing
  plan_count: 1
  slug: the-waterline-com-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 1
  name: The Waterline Rate Limits
  slug: the-waterline-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: The Waterline API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: the-waterline-com-rules
score:
  band: thin
  composite: 31.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 13.3
      score: 6.0
      weight: 0.15
    base: 32.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.79
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.5
    catalog_earned_first_party: 16.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 56.3
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: The Waterline Domain Security
  slug: the-waterline-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: the-waterline-com
tags:
- Company
- Water
- Drought
- Reservoirs
- Open Data
- Environment
- MCP
website: https://the-waterline.com
---
