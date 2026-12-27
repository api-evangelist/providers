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
  name: Stumpage Agentic Access
  operation_count: 4
  slug: stumpage-news-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://stumpage.news/api/v1
  baseurl_source: declared
  description: 'Free read-only JSON for every number published on Stumpage: the timber sale board, auction calendar, regions and forests, counties, species and price chart, plus key statistics and full series history'
  name: Stumpage Data API
  slug: stumpage-data-api
- description: Remote Streamable HTTP MCP server exposing Stumpage public timber data as read-only tools for search, fetching series, latest readings and statistics. No key.
  name: Stumpage Data MCP Server
  slug: stumpage-data-mcp
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/stumpage-news/agentic-access/stumpage-news-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stumpage-news-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/stumpage-news/rate-limits/stumpage-news-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stumpage-news-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stumpage-news/plans/stumpage-news-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stumpage-news-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stumpage-news/rules/stumpage-news-rules.yml
  title: ''
  type: Spectral
  url: rules/stumpage-news-rules.yml
- group: design
  href: https://artifacts.apis.io/stumpage-news/conventions/stumpage-news-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stumpage-news-conventions.yml
- group: design
  href: https://artifacts.apis.io/stumpage-news/errors/stumpage-news-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stumpage-news-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stumpage-news/conformance/stumpage-news-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stumpage-news-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stumpage-news/llms/stumpage-news-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stumpage-news-llms.txt
- group: build
  href: https://artifacts.apis.io/stumpage-news/mcp/stumpage-news-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/stumpage-news-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/stumpage-news/hosts/stumpage-news-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stumpage-news-hosts.yml
- group: other
  href: https://artifacts.apis.io/stumpage-news/vendors/stumpage-news-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stumpage-news-vendors.yml
- group: auth
  href: https://artifacts.apis.io/stumpage-news/security/stumpage-news-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stumpage-news-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stumpage.news
- group: docs
  title: ''
  type: Documentation
  url: https://stumpage.news/api
- group: docs
  title: ''
  type: Guides
  url: https://stumpage.news/guides
- group: operate
  title: ''
  type: Support
  url: https://stumpage.news/contact
- group: other
  title: ''
  type: RSS
  url: https://stumpage.news/rss.xml
- group: company
  title: ''
  type: About
  url: https://stumpage.news/about
created: '2026-12-16'
description: Stumpage (stumpage.news) is a public timber sale screen for mills and buyers, publishing timber sale results, stumpage prices and auction dates from public sales in Washington, Oregon, Idaho, Montana and Pennsylvania. It offers a free, keyless, CORS-open JSON Data API described by OpenAPI 3.1, a remote MCP server, llms.txt and Markdown twins of every page. It is one of seven sister sites from the same publisher, each profiled separately.
image: https://stumpage.news/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at stumpage.news; 5 tools listed.
  name: Stumpage Data MCP server
  slug: stumpage-data-mcp-server
modified: '2026-12-16'
name: Stumpage
nav: Providers
network: true
overview: 'Stumpage publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Data API, and 1 more. Tagged areas include Timber, Forestry, Prices, Auctions, and Open Data.


  The Stumpage catalog on APIs.io includes 1 Spectral governance ruleset.


  Stumpage''s developer surface includes documentation, support, and 16 more developer resources.'
plans:
- name: Stumpage Plans Pricing
  plan_count: 1
  slug: stumpage-news-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 1
  name: Stumpage Rate Limits
  slug: stumpage-news-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Stumpage API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: stumpage-news-rules
score:
  band: thin
  composite: 31.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 13.3
      score: 6.0
      weight: 0.15
    base: 32.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.33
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
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.3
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
  name: Stumpage Domain Security
  slug: stumpage-news-domain-security
  summary_line: TLSv1.3 · DMARC
slug: stumpage-news
tags:
- Timber
- Forestry
- Prices
- Auctions
- Open Data
- Public Data
- MCP
website: https://stumpage.news
---
