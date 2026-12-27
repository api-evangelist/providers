---
access_model:
  confidence: high
  label: Free, no key
  onboarding: unknown
  pricing: free
  public: true
  source:
  - https://pdata.world/pricing
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: pdata Agentic Access
  operation_count: 23
  slug: pdata-world-agentic-access
  summary_line: 23 operations
api_count: 1
apis:
- baseURL: https://api.pdata.world
  baseurl_source: declared
  description: Compare prices on the same question across pairs of prediction-market venues.
  name: pdata Compare API
  slug: pdata-world-compare-api
- baseURL: https://api.pdata.world
  baseurl_source: declared
  description: List the countries that pdata events are tagged with.
  name: pdata Countries API
  slug: pdata-world-countries-api
- baseURL: https://api.pdata.world
  baseurl_source: declared
  description: Machine-readable descriptor of the pdata MCP server and agent resources.
  name: pdata Discovery API
  slug: pdata-world-discovery-api
- baseURL: https://api.pdata.world
  baseurl_source: declared
  description: List, search, batch-fetch and read prediction-market events with briefs, price history and similar events.
  name: pdata Events API
  slug: pdata-world-events-api
- baseURL: https://api.pdata.world
  baseurl_source: declared
  description: Liveness check for the pdata API.
  name: pdata Health API
  slug: pdata-world-health-api
- baseURL: https://api.pdata.world
  baseurl_source: declared
  description: Geographic heat and timeline views of prediction-market activity.
  name: pdata Map API
  slug: pdata-world-map-api
- baseURL: https://api.pdata.world
  baseurl_source: declared
  description: List, batch-fetch and read individual markets, top movers and markets closing soon.
  name: pdata Markets API
  slug: pdata-world-markets-api
- baseURL: https://api.pdata.world
  baseurl_source: declared
  description: Markets with the largest odds moves, overall and by category.
  name: pdata News API
  slug: pdata-world-news-api
- baseURL: https://api.pdata.world
  baseurl_source: declared
  description: Find events from a plain-language question or name.
  name: pdata Search API
  slug: pdata-world-search-api
- baseURL: https://api.pdata.world
  baseurl_source: declared
  description: Paged lists of event and mover URLs for crawlers.
  name: pdata Sitemap API
  slug: pdata-world-sitemap-api
- baseURL: https://api.pdata.world
  baseurl_source: declared
  description: Aggregate summary and chart data across all tracked venues.
  name: pdata Summary API
  slug: pdata-world-summary-api
- baseURL: https://api.pdata.world
  baseurl_source: declared
  description: Venue status, refresh cycle timing and API version.
  name: pdata Status API
  slug: pdata-world-status-api
- description: Remote, read-only Model Context Protocol server exposing pdata prediction-market tools (search, events, markets, history, comparisons, news movers, maps) with no key required.
  name: pdata MCP Server
  slug: pdata-world-mcp-server
artifact_total: 36
common:
- group: operate
  href: https://artifacts.apis.io/pdata-world/rate-limits/pdata-world-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pdata-world-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pdata-world/plans/pdata-world-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pdata-world-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pdata-world/changelog/pdata-world-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pdata-world-changelog.yml
- group: design
  href: https://artifacts.apis.io/pdata-world/conventions/pdata-world-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pdata-world-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pdata-world/security/pdata-world-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/pdata-world-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://pdata.world/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pdata.world/
- group: design
  href: https://artifacts.apis.io/pdata-world/lifecycle/pdata-world-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pdata-world-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/pdata-world/well-known/pdata-world-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pdata-world-security.txt
- group: build
  href: https://artifacts.apis.io/pdata-world/integrations/pdata-world-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pdata-world-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/pdata-world/packages/pdata-world-packages.yml
  title: ''
  type: SDKs
  url: packages/pdata-world-packages.yml
- group: build
  href: https://artifacts.apis.io/pdata-world/packages/pdata-world-packages.yml
  title: ''
  type: Packages
  url: packages/pdata-world-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://pdata.world/changelog
- group: auth
  href: https://artifacts.apis.io/pdata-world/security/pdata-world-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pdata-world-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/pdata-world/capabilities/pdata-world-capability-edges.yml
  title: pdata Business Capability Map
  type: X-CapabilityMap
  url: capabilities/pdata-world-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pdata-world/agentic-access/pdata-world-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pdata-world-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/pdata-world/rules/pdata-world-rules.yml
  title: ''
  type: Spectral
  url: rules/pdata-world-rules.yml
- group: design
  href: https://artifacts.apis.io/pdata-world/json-ld/pdata-world-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pdata-world-context.jsonld
- group: design
  href: https://artifacts.apis.io/pdata-world/vocabulary/pdata-world-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pdata-world-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pdata-world/data-model/pdata-world-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pdata-world-data-model.yml
- group: design
  href: https://artifacts.apis.io/pdata-world/errors/pdata-world-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pdata-world-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pdata-world/conformance/pdata-world-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pdata-world-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pdata-world/llms/pdata-world-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pdata-world-llms.txt
- group: build
  href: https://artifacts.apis.io/pdata-world/mcp/pdata-world-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/pdata-world-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pdata-world/mcp/pdata-world-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pdata-world-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pdata-world/well-known/pdata-world-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pdata-world-well-known.yml
- group: other
  href: https://artifacts.apis.io/pdata-world/hosts/pdata-world-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pdata-world-hosts.yml
- group: other
  href: https://artifacts.apis.io/pdata-world/vendors/pdata-world-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pdata-world-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pdata.world/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://pdata.world/news
- group: docs
  title: ''
  type: APIReference
  url: https://api.pdata.world/docs
- group: auth
  href: https://artifacts.apis.io/pdata-world/security/pdata-world-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pdata-world-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pdata.world/
- group: commercial
  title: ''
  type: Pricing
  url: https://pdata.world/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pdata.world/terms
- group: docs
  title: ''
  type: Documentation
  url: https://pdata.world/agents
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/noskillcoding/pdata-client
- group: company
  title: ''
  type: Blog
  url: https://pdata.world/research
created: '2026-11-20'
description: 'pdata (pdata.world) aggregates live prediction-market data across 14 public venues: Polymarket, Kalshi, Manifold, Myriad, Limitless, Predict, Opinion, Gemini, Hyperliquid, MNX, Seer, XO Market, Polymarket US and Crypto.com. Its read-only REST API and remote MCP server are free and need no API key, giving developers and agents current odds, price history, cross-venue comparisons, news movers and map views, plus nightly bulk files, all published under CC BY 4.0 attribution.'
image: https://pdata.world/opengraph-image?7629fa5f8687ed21
json_schemas:
- name: ChartOut
  property_count: 5
  slug: pdata-world-chart-out
- name: ComparePairsOut
  property_count: 7
  slug: pdata-world-compare-pairs-out
- name: CountriesOut
  property_count: 2
  slug: pdata-world-countries-out
- name: EventBriefOut
  property_count: 20
  slug: pdata-world-event-brief-out
- name: EventDetailOut
  property_count: 43
  slug: pdata-world-event-detail-out
- name: EventHistoryOut
  property_count: 8
  slug: pdata-world-event-history-out
- name: EventTombstoneOut
  property_count: 10
  slug: pdata-world-event-tombstone-out
- name: MapHeatOut
  property_count: 8
  slug: pdata-world-map-heat-out
- name: MapTimelineOut
  property_count: 3
  slug: pdata-world-map-timeline-out
- name: MarketDetailOut
  property_count: 36
  slug: pdata-world-market-detail-out
- name: NewsMoversResponse
  property_count: 6
  slug: pdata-world-news-movers-response
- name: SearchSuggestOut
  property_count: 5
  slug: pdata-world-search-suggest-out
- name: SitemapEventOut
  property_count: 3
  slug: pdata-world-sitemap-event-out
- name: StatusOut
  property_count: 4
  slug: pdata-world-status-out
- name: SummaryOut
  property_count: 7
  slug: pdata-world-summary-out
jsonld:
- class_count: 50
  name: Pdata World Context
  property_count: 189
  slug: pdata-world-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.pdata.world over streamable HTTP; 20 tools listed.
  name: pdata MCP server
  slug: pdata-mcp-server
modified: '2026-12-23'
name: pdata
nav: Providers
network: true
overview: 'pdata publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Compare API, Countries API, Discovery API, and 10 more. Tagged areas include Company, Data, Prediction-Market, Finance, and MCP.


  The pdata catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  pdata''s developer surface includes changelog, API reference, pricing, documentation, engineering blog, and 33 more developer resources.'
plans:
- name: pdata Plans Pricing
  plan_count: 1
  slug: pdata-world-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 2
  name: pdata Rate Limits
  slug: pdata-world-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: pdata API Rules
  rule_count: 65
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 11
  slug: pdata-world-rules
score:
  band: developing
  composite: 53.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.81
      facet: regulatory
      mean: 13.3
      score: 25.4
      weight: 0.15
    base: 51.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.56
  coverage:
    artifact_dirs: 26
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 22.2
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 71.3
    developer_ergonomics: 25.6
    discoverability: 86.7
    operational_transparency: 69.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: pdata Domain Security
  slug: pdata-world-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: pdata Vulnerability Disclosure
  slug: pdata-world-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pdata-world
tags:
- Company
- Data
- Prediction-Market
- Finance
- MCP
- Open Data
website: https://pdata.world/
---
