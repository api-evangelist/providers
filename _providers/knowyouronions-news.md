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
  name: Know Your Onions Agentic Access
  operation_count: 3
  slug: knowyouronions-news-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://knowyouronions.news/api/v1
  baseurl_source: declared
  description: 'Free read-only JSON for every number published on Know Your Onions: an API index, the newest reading of every series, and the full dated history of one series by section and slug (origins, varieties, '
  name: Know Your Onions Data API
  slug: know-your-onions-data-api
- description: Read-only remote MCP server over Streamable HTTP exposing the same Know Your Onions data as tools (search, fetch, get_latest, get_series), no authentication, sharing the Data API rate limit and attrib
  name: Know Your Onions MCP Server
  slug: know-your-onions-mcp
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/knowyouronions-news/agentic-access/knowyouronions-news-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/knowyouronions-news-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/knowyouronions-news/rate-limits/knowyouronions-news-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/knowyouronions-news-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/knowyouronions-news/plans/knowyouronions-news-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/knowyouronions-news-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/knowyouronions-news/rules/knowyouronions-news-rules.yml
  title: ''
  type: Spectral
  url: rules/knowyouronions-news-rules.yml
- group: design
  href: https://artifacts.apis.io/knowyouronions-news/errors/knowyouronions-news-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/knowyouronions-news-problem-types.yml
- group: design
  href: https://artifacts.apis.io/knowyouronions-news/conformance/knowyouronions-news-conformance.yml
  title: ''
  type: Conformance
  url: conformance/knowyouronions-news-conformance.yml
- group: agent
  href: https://artifacts.apis.io/knowyouronions-news/llms/knowyouronions-news-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/knowyouronions-news-llms.txt
- group: build
  href: https://artifacts.apis.io/knowyouronions-news/mcp/knowyouronions-news-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/knowyouronions-news-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/knowyouronions-news/mcp/knowyouronions-news-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/knowyouronions-news-mcp.yml
- group: other
  href: https://artifacts.apis.io/knowyouronions-news/hosts/knowyouronions-news-hosts.yml
  title: ''
  type: Hosts
  url: hosts/knowyouronions-news-hosts.yml
- group: other
  href: https://artifacts.apis.io/knowyouronions-news/vendors/knowyouronions-news-vendors.yml
  title: ''
  type: Vendors
  url: vendors/knowyouronions-news-vendors.yml
- group: auth
  href: https://artifacts.apis.io/knowyouronions-news/security/knowyouronions-news-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/knowyouronions-news-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://knowyouronions.news
- group: docs
  title: ''
  type: Documentation
  url: https://knowyouronions.news/api
- group: docs
  title: ''
  type: Guides
  url: https://knowyouronions.news/guides
- group: operate
  title: ''
  type: Support
  url: https://knowyouronions.news/contact
- group: company
  title: ''
  type: About
  url: https://knowyouronions.news/about
- group: company
  title: ''
  type: BlogRSS
  url: https://knowyouronions.news/rss.xml
- group: agent
  title: ''
  type: LLMsTxtURL
  url: https://knowyouronions.news/llms.txt
created: '2026-12-16'
description: Know Your Onions (knowyouronions.news) is a statically generated US onion market site for produce buyers, reporting public USDA Agricultural Marketing Service shipping-point FOB prices and movement by origin, variety and pack, imports from Mexico, Peru and Canada, EU export prices from Eurostat, and a weekly movers board. It publishes every figure as a free, keyless, CORS-open JSON Data API described by OpenAPI 3.1, plus a read-only remote MCP server and an llms.txt index. It is one of seven sister sites from the same publisher, each profiled as its own provider.
image: https://knowyouronions.news/charts/current-price/onions/chart.png
layout: provider
mcp_servers:
- description: Remote MCP server at knowyouronions.news; 4 tools listed.
  name: Know Your Onions MCP server
  slug: know-your-onions-mcp-server
modified: '2026-12-16'
name: Know Your Onions
nav: Providers
network: true
overview: 'Know Your Onions publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Data API, and 1 more. Tagged areas include Agriculture, Commodity Prices, Market Data, Open Data, and Produce.


  The Know Your Onions catalog on APIs.io includes 1 Spectral governance ruleset.


  Know Your Onions'' developer surface includes documentation, support, and 17 more developer resources.'
plans:
- name: Know Your Onions Plans Pricing
  plan_count: 1
  slug: knowyouronions-news-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 1
  name: Know Your Onions Rate Limits
  slug: knowyouronions-news-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Know Your Onions API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: knowyouronions-news-rules
score:
  band: thin
  composite: 31.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 20.6
      score: 11.0
      weight: 0.15
    base: 32.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.99
  coverage:
    artifact_dirs: 16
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
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.0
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
  name: Know Your Onions Domain Security
  slug: knowyouronions-news-domain-security
  summary_line: TLSv1.3 · DMARC
slug: knowyouronions-news
tags:
- Agriculture
- Commodity Prices
- Market Data
- Open Data
- Produce
- MCP
- Food
website: https://knowyouronions.news
---
