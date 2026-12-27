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
  name: The Scramble Agentic Access
  operation_count: 4
  slug: the-scramble-com-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://the-scramble.com/api/v1
  baseurl_source: declared
  description: Free, keyless, read-only JSON for every number published on The Scramble -- the API index, the newest reading of every series, the quotable headline statistics and each series' full dated history -- w
  name: The Scramble Data API
  slug: the-scramble-data-api
- description: A keyless remote MCP server (Streamable HTTP) exposing The Scramble's data as read-only tools for search, the latest readings, full series history, readable series text and headline statistics.
  name: The Scramble MCP Server
  slug: the-scramble-mcp-server
artifact_total: 8
common:
- group: build
  href: https://artifacts.apis.io/the-scramble-com/mcp/the-scramble-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/the-scramble-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/the-scramble-com/agentic-access/the-scramble-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/the-scramble-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/the-scramble-com/rate-limits/the-scramble-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/the-scramble-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/the-scramble-com/plans/the-scramble-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/the-scramble-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/the-scramble-com/rules/the-scramble-com-rules.yml
  title: ''
  type: Spectral
  url: rules/the-scramble-com-rules.yml
- group: design
  href: https://artifacts.apis.io/the-scramble-com/conventions/the-scramble-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/the-scramble-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/the-scramble-com/errors/the-scramble-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/the-scramble-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/the-scramble-com/conformance/the-scramble-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/the-scramble-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/the-scramble-com/llms/the-scramble-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/the-scramble-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/the-scramble-com/mcp/the-scramble-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/the-scramble-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/the-scramble-com/hosts/the-scramble-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/the-scramble-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/the-scramble-com/vendors/the-scramble-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/the-scramble-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/the-scramble-com/security/the-scramble-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-scramble-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://the-scramble.com
- group: docs
  title: ''
  type: Documentation
  url: https://the-scramble.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://the-scramble.com/guides
- group: operate
  title: ''
  type: Support
  url: https://the-scramble.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://the-scramble.com/faq
- group: company
  title: ''
  type: About
  url: https://the-scramble.com/about
- group: company
  title: ''
  type: Blog
  url: https://the-scramble.com/issues
- group: company
  title: ''
  type: BlogRSS
  url: https://the-scramble.com/rss.xml
created: '2026-12-16'
description: 'The Scramble (the-scramble.com) publishes the US shell-egg market in one screen: USDA wholesale and BLS retail egg prices, New York and cage-free prices, egg products, shell egg inventory, cold storage, US production and an HPAI (bird flu) layer-flock tracker. Its free Data API serves every published number as static JSON with no key, open CORS and an OpenAPI 3.1 description, and the same data is exposed to AI assistants through a keyless remote MCP server. One of seven sister sites from the same publisher, each profiled as its own provider.'
image: https://the-scramble.com/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at the-scramble.com; 5 tools listed.
  name: The Scramble MCP Server
  slug: the-scramble-mcp-server
modified: '2026-12-16'
name: The Scramble
nav: Providers
network: true
overview: 'The Scramble publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Data API, and 1 more. Tagged areas include Agriculture, Eggs, Commodity Prices, Market Data, and Open Data.


  The The Scramble catalog on APIs.io includes 1 Spectral governance ruleset.


  The Scramble''s developer surface includes documentation, getting-started guide, support, FAQ, engineering blog, and 16 more developer resources.'
plans:
- name: The Scramble Plans Pricing
  plan_count: 1
  slug: the-scramble-com-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 1
  name: The Scramble Rate Limits
  slug: the-scramble-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: The Scramble API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: the-scramble-com-rules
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
  name: The Scramble Domain Security
  slug: the-scramble-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: the-scramble-com
tags:
- Agriculture
- Eggs
- Commodity Prices
- Market Data
- Open Data
- MCP
website: https://the-scramble.com
---
