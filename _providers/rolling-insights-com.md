---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Sports DataFeeds by Rolling Insights Agentic Access
  operation_count: 85
  slug: rolling-insights-com-agentic-access
  summary_line: 85 operations
api_count: 1
apis:
- baseURL: https://rest.datafeeds.rolling-insights.com/api/v1
  baseurl_source: declared
  description: REST API for schedules, live scores, play-by-play, player and team info and stats, depth charts, injuries, events and fields across nine sports, authenticated with an RSC_token query parameter.
  name: DataFeeds REST API
  slug: datafeeds-rest-api
- description: 'Hosted remote MCP server (streamable HTTP) exposing one tool per DataFeeds REST resource, authenticated with Authorization: Bearer <RSC_token>.'
  name: DataFeeds MCP Server
  slug: datafeeds-mcp-server
- description: GraphQL API with separate credentials using the OAuth2 client-credentials flow; explored through an Apollo Sandbox. Schema not published anonymously.
  name: DataFeeds GraphQL API
  slug: datafeeds-graphql-api
artifact_total: 19
asyncapis:
- description: ''
  name: Rolling Insights Com Webhooks
  slug: rolling-insights-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/rolling-insights-com/agentic-access/rolling-insights-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rolling-insights-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rolling-insights-com/plans/rolling-insights-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rolling-insights-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rolling-insights-com/rules/rolling-insights-com-rules.yml
  title: ''
  type: Spectral
  url: rules/rolling-insights-com-rules.yml
- group: design
  href: https://artifacts.apis.io/rolling-insights-com/json-ld/rolling-insights-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rolling-insights-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/rolling-insights-com/vocabulary/rolling-insights-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rolling-insights-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rolling-insights-com/asyncapi/rolling-insights-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rolling-insights-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/rolling-insights-com/data-model/rolling-insights-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rolling-insights-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/rolling-insights-com/conventions/rolling-insights-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rolling-insights-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/rolling-insights-com/errors/rolling-insights-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/rolling-insights-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/rolling-insights-com/errors/rolling-insights-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rolling-insights-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rolling-insights-com/conformance/rolling-insights-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rolling-insights-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rolling-insights-com/llms/rolling-insights-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rolling-insights-com-llms.txt
- group: other
  href: https://artifacts.apis.io/rolling-insights-com/a2a/rolling-insights-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rolling-insights-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/rolling-insights-com/well-known/rolling-insights-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rolling-insights-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/rolling-insights-com/hosts/rolling-insights-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rolling-insights-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rolling-insights-com/vendors/rolling-insights-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rolling-insights-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rolling-insights-com/authentication/rolling-insights-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rolling-insights-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rolling-insights-com/security/rolling-insights-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rolling-insights-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rolling-insights.com/datafeeds/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.datafeeds.rolling-insights.com/
- group: company
  title: ''
  type: Blog
  url: https://rolling-insights.com/latest-news-from-rolling-insights/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rolling-insights.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rolling-insights.com/terms-of-services/
- group: commercial
  title: ''
  type: Pricing
  url: https://rolling-insights.com/datafeeds/price-plans/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.datafeeds.rolling-insights.com/agent-setup/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Rolling-Insights
- group: operate
  title: ''
  type: Support
  url: https://rolling-insights.com/contact/
- group: other
  title: ''
  type: APICatalog
  url: https://rolling-insights.com/.well-known/api-catalog
- group: agent
  title: ''
  type: MCPServerCard
  url: https://rolling-insights.com/.well-known/mcp/server-card.json
- group: auth
  title: ''
  type: Authentication
  url: https://rolling-insights.com/auth.md
created: '2026-12-17'
description: Rolling Insights publishes DataFeeds, a sports data API delivering pre-game, post-game and live data - schedules, team and player profiles, season and game stats, box scores, play-by-play, depth charts and injuries - for NFL, NBA, MLB, NHL, NCAA football and basketball, European soccer (EPL, Serie A, La Liga), PGA and darts. It is served as a REST API with a published OpenAPI 3.1 spec (RSC_token query parameter), a hosted MCP server authenticated with a Bearer RSC_token, a GraphQL API using OAuth2 client credentials, and a published Sports AI agent skill. Plans are priced per sport with a 30-day free trial.
image: https://rolling-insights.com/swa-media/og/rolling-insights-default-1200x630.png
json_schemas:
- name: MLBDepthChartsResponse
  property_count: 1
  slug: rolling-insights-com-mlbdepth-charts-response
- name: NFLDepthChartsResponse
  property_count: 1
  slug: rolling-insights-com-nfldepth-charts-response
- name: SOCCERDepthChartsResponse
  property_count: 1
  slug: rolling-insights-com-soccerdepth-charts-response
- name: SOCCERLiveResponse
  property_count: 1
  slug: rolling-insights-com-soccerlive-response
- name: SOCCERPlayerStatsResponse
  property_count: 1
  slug: rolling-insights-com-soccerplayer-stats-response
- name: SOCCERTeamInfoResponse
  property_count: 1
  slug: rolling-insights-com-soccerteam-info-response
jsonld:
- class_count: 120
  name: Rolling Insights Com Context
  property_count: 335
  slug: rolling-insights-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.datafeeds.rolling-insights.com requiring an API key; 13 tools listed.
  name: DataFeeds MCP server
  slug: datafeeds-mcp-server
modified: '2026-12-18'
name: Sports DataFeeds by Rolling Insights
nav: Providers
network: true
overview: 'Sports DataFeeds by Rolling Insights publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including DataFeeds REST API, and 2 more. Tagged areas include Company, Sports, Sports Data, Fantasy Sports, and Live Scores.


  The Sports DataFeeds by Rolling Insights catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Sports DataFeeds by Rolling Insights'' developer surface includes authentication, documentation, engineering blog, pricing, getting-started guide, support, and 24 more developer resources.'
plans:
- name: Sports DataFeeds by Rolling Insights Plans Pricing
  plan_count: 5
  slug: rolling-insights-com-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Sports DataFeeds by Rolling Insights Rate Limits
  slug: rolling-insights-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Sports DataFeeds by Rolling Insights API Rules
  rule_count: 57
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 4
  slug: rolling-insights-com-rules
score:
  band: developing
  composite: 51.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    base: 50.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.36
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 74.0
    developer_ergonomics: 45.8
    discoverability: 85.0
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Sports DataFeeds by Rolling Insights Authentication
  slug: rolling-insights-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Sports DataFeeds by Rolling Insights Domain Security
  slug: rolling-insights-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: datafeeds-sports-api
  slug: rolling-insights-com-datafeeds-sports-api
  url: https://artifacts.apis.io/rolling-insights-com/skills/rolling-insights-com-datafeeds-sports-api.md
slug: rolling-insights-com
tags:
- Company
- Sports
- Sports Data
- Fantasy Sports
- Live Scores
- MCP
- Agent Skills
website: https://rolling-insights.com/datafeeds/
---
