---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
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
  name: The Russet Report Agentic Access
  operation_count: 4
  slug: therussetreport-com-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://therussetreport.com/api/v1
  baseurl_source: declared
  description: 'Free read-only JSON for every number published on The Russet Report: the series index, the newest reading of every series, headline statistics, and the full charted history behind each origin, variety'
  name: The Russet Report Data API
  slug: data-api
- description: 'Remote Streamable HTTP MCP server, read-only and keyless, that lets AI assistants search The Russet Report data series and read the latest readings, full series and headline statistics, each with its '
  name: The Russet Report MCP Server
  slug: mcp
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/therussetreport-com/agentic-access/therussetreport-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/therussetreport-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/therussetreport-com/rate-limits/therussetreport-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/therussetreport-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/therussetreport-com/plans/therussetreport-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/therussetreport-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/therussetreport-com/rules/therussetreport-com-rules.yml
  title: ''
  type: Spectral
  url: rules/therussetreport-com-rules.yml
- group: design
  href: https://artifacts.apis.io/therussetreport-com/conventions/therussetreport-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/therussetreport-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/therussetreport-com/errors/therussetreport-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/therussetreport-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/therussetreport-com/conformance/therussetreport-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/therussetreport-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/therussetreport-com/llms/therussetreport-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/therussetreport-com-llms.txt
- group: build
  href: https://artifacts.apis.io/therussetreport-com/mcp/therussetreport-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/therussetreport-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/therussetreport-com/mcp/therussetreport-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/therussetreport-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/therussetreport-com/hosts/therussetreport-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/therussetreport-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/therussetreport-com/vendors/therussetreport-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/therussetreport-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/therussetreport-com/security/therussetreport-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/therussetreport-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://therussetreport.com
- group: docs
  title: ''
  type: Documentation
  url: https://therussetreport.com/api
- group: operate
  title: ''
  type: Support
  url: https://therussetreport.com/contact
- group: company
  title: ''
  type: About
  url: https://therussetreport.com/about
- group: company
  title: ''
  type: Blog
  url: https://therussetreport.com/issues
- group: start
  title: ''
  type: GettingStarted
  url: https://therussetreport.com/guides
created: '2026-12-16'
description: 'The Russet Report (therussetreport.com) is an independent US potato market site that turns USDA shipping-point FOB price reports into a readable weekly board: prices by origin, variety, pack and carton count normalized per hundredweight, shipment volumes, Canadian import volumes, and a weekly brief. It publishes a free, keyless, CORS-open read-only JSON Data API described by OpenAPI 3.1, an llms.txt index with Markdown twins of every page, and a remote MCP server so AI assistants can look up its figures with attribution. It is one of seven sister sites from the same publisher, each profiled separately.'
image: https://therussetreport.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at therussetreport.com; 5 tools listed.
  name: The Russet Report MCP Server
  slug: the-russet-report-mcp-server
modified: '2026-12-16'
name: The Russet Report
nav: Providers
network: true
overview: 'The Russet Report publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Data API, and 1 more. Tagged areas include Agriculture, Potatoes, Commodity Prices, Market Data, and USDA.


  The The Russet Report catalog on APIs.io includes 1 Spectral governance ruleset.


  The Russet Report''s developer surface includes documentation, support, engineering blog, getting-started guide, and 15 more developer resources.'
plans:
- name: The Russet Report Plans Pricing
  plan_count: 1
  slug: therussetreport-com-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 1
  name: The Russet Report Rate Limits
  slug: therussetreport-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: The Russet Report API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: therussetreport-com-rules
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 20.6
      score: 11.0
      weight: 0.15
    base: 35.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.77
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
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.8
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
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: The Russet Report Domain Security
  slug: therussetreport-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: therussetreport-com
tags:
- Agriculture
- Potatoes
- Commodity Prices
- Market Data
- USDA
- Open Data
- MCP
website: https://therussetreport.com
---
