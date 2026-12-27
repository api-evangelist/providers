---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Alphader Agentic Access
  operation_count: 21
  slug: alphader-com-agentic-access
  summary_line: 21 operations · 4 acting
api_count: 1
apis:
- baseURL: https://rest.alphader.com
  baseurl_source: declared
  description: The Alphader Market Data REST API API from Alphader, for alphader market data rest api.
  name: Alphader Alphader Market Data REST API
  slug: alphader-com-alphader-market-data-rest-api-api
- baseURL: https://rest.alphader.com
  baseurl_source: declared
  description: The Brief API from Alphader, for brief.
  name: Alphader Brief API
  slug: alphader-com-brief-api
- baseURL: https://rest.alphader.com
  baseurl_source: declared
  description: The Catalog API from Alphader, for catalog.
  name: Alphader Catalog API
  slug: alphader-com-catalog-api
- baseURL: https://rest.alphader.com
  baseurl_source: declared
  description: The Endpoints API from Alphader, for endpoints.
  name: Alphader Endpoints API
  slug: alphader-com-endpoints-api
- baseURL: https://rest.alphader.com
  baseurl_source: declared
  description: The Health API from Alphader, for health.
  name: Alphader Health API
  slug: alphader-com-health-api
- baseURL: https://rest.alphader.com
  baseurl_source: declared
  description: The Llms.txt API from Alphader, for llms.txt.
  name: Alphader Llms.txt API
  slug: alphader-com-llms-txt-api
- baseURL: https://rest.alphader.com
  baseurl_source: declared
  description: The Mcp API from Alphader, for mcp.
  name: Alphader MCP API
  slug: alphader-com-mcp-api
- baseURL: https://rest.alphader.com
  baseurl_source: declared
  description: The Openapi.json API from Alphader, for openapi.json.
  name: Alphader Openapi.json API
  slug: alphader-com-openapi-json-api
- baseURL: https://rest.alphader.com
  baseurl_source: declared
  description: The Series API from Alphader, for series.
  name: Alphader Series API
  slug: alphader-com-series-api
- baseURL: https://rest.alphader.com
  baseurl_source: declared
  description: The Views API from Alphader, for views.
  name: Alphader Views API
  slug: alphader-com-views-api
artifact_total: 28
common:
- group: agent
  href: https://artifacts.apis.io/alphader-com/agentic-access/alphader-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/alphader-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/alphader-com/rate-limits/alphader-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/alphader-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/alphader-com/plans/alphader-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alphader-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/alphader-com/rules/alphader-com-rules.yml
  title: ''
  type: Spectral
  url: rules/alphader-com-rules.yml
- group: design
  href: https://artifacts.apis.io/alphader-com/json-ld/alphader-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/alphader-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/alphader-com/vocabulary/alphader-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/alphader-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/alphader-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/alphader-com/data-model/alphader-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/alphader-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/alphader-com/cli/alphader-com-cli.yml
  title: ''
  type: CLI
  url: cli/alphader-com-cli.yml
- group: design
  href: https://artifacts.apis.io/alphader-com/conventions/alphader-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alphader-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/alphader-com/lifecycle/alphader-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/alphader-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/alphader-com/errors/alphader-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/alphader-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/alphader-com/conformance/alphader-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alphader-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/alphader-com/overlays/alphader-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/alphader-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/alphader-com/llms/alphader-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alphader-com-llms.txt
- group: build
  href: https://artifacts.apis.io/alphader-com/mcp/alphader-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/alphader-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/alphader-com/mcp/alphader-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/alphader-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/alphader-com/hosts/alphader-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/alphader-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/alphader-com/vendors/alphader-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/alphader-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/alphader-com/packages/alphader-com-packages.yml
  title: ''
  type: SDKs
  url: packages/alphader-com-packages.yml
- group: build
  href: https://artifacts.apis.io/alphader-com/packages/alphader-com-packages.yml
  title: ''
  type: Packages
  url: packages/alphader-com-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://alphader.com/docs#quickstart
- group: auth
  href: https://artifacts.apis.io/alphader-com/authentication/alphader-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alphader-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/alphader-com/security/alphader-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alphader-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alphader.com
- group: docs
  title: ''
  type: Documentation
  url: https://alphader.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://alphader.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://alphader.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://alphader.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alphader.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alphader.com/privacy
- group: start
  title: ''
  type: Login
  url: https://console.alphader.com/
- group: start
  title: ''
  type: Portal
  url: https://console.alphader.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AlphaderHQ
created: '2026-12-24'
description: Alphader is a crypto derivatives market data provider. The service covers options surfaces, implied volatility, Greeks, risk reversals and butterflies, perpetual open interest and volume, funding rates, liquidations, orderflow CVD, perpetual basis, long/short ratios and institutional futures COT positioning across major cryptocurrency exchanges. Access is offered through a REST API, a hosted Model Context Protocol server, a command line tool, chart dashboards and one-click CSV or JSON chart exports.
image: https://alphader.com/home/opengraph-image-14vpb9?d129277cccfe735b
json_schemas:
- name: CatalogSummary
  property_count: 11
  slug: alphader-com-catalog-summary
- name: EndpointsResponse
  property_count: 9
  slug: alphader-com-endpoints-response
- name: OptionsBriefResponse
  property_count: 11
  slug: alphader-com-options-brief-response
- name: SavedViewResponse
  property_count: 5
  slug: alphader-com-saved-view-response
- name: SeriesJsonResponse
  property_count: 6
  slug: alphader-com-series-json-response
jsonld:
- class_count: 7
  name: Alphader Com Context
  property_count: 51
  slug: alphader-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at rest.alphader.com over streamable HTTP requiring an API key; 9 tools listed.
  name: Alphader MCP Server
  slug: alphader
modified: '2026-12-24'
name: Alphader
nav: Providers
network: true
overview: 'Alphader publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Alphader Market Data REST API, Brief API, Catalog API, and 7 more. Tagged areas include Cryptocurrency, Derivatives, Options, Perpetuals, and Futures.


  The Alphader catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Alphader''s developer surface includes CLI, getting-started guide, authentication, documentation, API reference, pricing, support, and 27 more developer resources.'
plans:
- name: Alphader Plans Pricing
  plan_count: 3
  slug: alphader-com-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 7
  name: Alphader Rate Limits
  slug: alphader-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Alphader API Rules
  rule_count: 53
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 6
  slug: alphader-com-rules
score:
  band: strong
  composite: 60.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 20.6
      score: 25.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.15
  coverage:
    artifact_dirs: 27
    catalog_earned: 83.2
    catalog_earned_first_party: 24.0
    catalog_gap: 31.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 76.3
    developer_ergonomics: 71.5
    discoverability: 75.0
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 25.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Alphader Authentication
  slug: alphader-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Alphader Domain Security
  slug: alphader-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: bootstrap-discovery
  slug: alphader-com-bootstrap-discovery
  url: https://artifacts.apis.io/alphader-com/skills/alphader-com-bootstrap-discovery.md
- name: discover-and-pull-series
  slug: alphader-com-discover-and-pull-series
  url: https://artifacts.apis.io/alphader-com/skills/alphader-com-discover-and-pull-series.md
- name: fetch-market-brief
  slug: alphader-com-fetch-market-brief
  url: https://artifacts.apis.io/alphader-com/skills/alphader-com-fetch-market-brief.md
- name: manage-dash-views
  slug: alphader-com-manage-dash-views
  url: https://artifacts.apis.io/alphader-com/skills/alphader-com-manage-dash-views.md
- name: alphader
  slug: alphader-com-skill-upstream
  url: https://artifacts.apis.io/alphader-com/skills/alphader-com-skill-upstream.md
slug: alphader-com
tags:
- Cryptocurrency
- Derivatives
- Options
- Perpetuals
- Futures
- Market Data
- Volatility
- Analytics
- REST API
- MCP
- Trading
website: https://alphader.com
---
