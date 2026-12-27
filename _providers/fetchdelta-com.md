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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: full
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: FetchDelta Agentic Access
  operation_count: 20
  slug: fetchdelta-com-agentic-access
  summary_line: 20 operations · 1 acting
api_count: 1
apis:
- description: Remote streamable-HTTP MCP server exposing FetchDelta previews and paid data tools to agents.
  name: FetchDelta MCP Server
  slug: fetchdelta-mcp
- baseURL: https://fetchdelta.com
  baseurl_source: declared
  description: The data-qa API from FetchDelta, for data-qa.
  name: FetchDelta Data Qa API
  slug: fetchdelta-com-data-qa-api
- baseURL: https://fetchdelta.com
  baseurl_source: declared
  description: The gpu API from FetchDelta, for gpu.
  name: FetchDelta Gpu API
  slug: fetchdelta-com-gpu-api
- baseURL: https://fetchdelta.com
  baseurl_source: declared
  description: Free capability and health endpoints
  name: FetchDelta Meta API
  slug: fetchdelta-com-meta-api
- baseURL: https://fetchdelta.com
  baseurl_source: declared
  description: The monitoring API from FetchDelta, for monitoring.
  name: FetchDelta Monitoring API
  slug: fetchdelta-com-monitoring-api
- baseURL: https://fetchdelta.com
  baseurl_source: declared
  description: Check scope, coverage and current inputs without payment.
  name: FetchDelta Preview API
  slug: fetchdelta-com-preview-api
- baseURL: https://fetchdelta.com
  baseurl_source: declared
  description: The pricing API from FetchDelta, for pricing.
  name: FetchDelta Pricing API
  slug: fetchdelta-com-pricing-api
- baseURL: https://fetchdelta.com
  baseurl_source: declared
  description: The url-fetch API from FetchDelta, for url-fetch.
  name: FetchDelta URL Fetch API
  slug: fetchdelta-com-url-fetch-api
- baseURL: https://fetchdelta.com
  baseurl_source: declared
  description: The weather API from FetchDelta, for weather.
  name: FetchDelta Weather API
  slug: fetchdelta-com-weather-api
- baseURL: https://fetchdelta.com
  baseurl_source: declared
  description: The web API from FetchDelta, for web.
  name: FetchDelta Web API
  slug: fetchdelta-com-web-api
- baseURL: https://fetchdelta.com
  baseurl_source: declared
  description: The x402 API from FetchDelta, for x402.
  name: FetchDelta X402 API
  slug: fetchdelta-com-x402-api
artifact_total: 32
common:
- group: operate
  href: https://artifacts.apis.io/fetchdelta-com/rate-limits/fetchdelta-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fetchdelta-com-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/fetchdelta-com/cli/fetchdelta-com-cli.yml
  title: ''
  type: CLI
  url: cli/fetchdelta-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/fetchdelta-com/changelog/fetchdelta-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fetchdelta-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/fetchdelta-com/conventions/fetchdelta-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fetchdelta-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/fetchdelta-com/conventions/fetchdelta-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fetchdelta-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/henrihallik/fetchdelta-client/blob/HEAD/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/fetchdelta-com/security/fetchdelta-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fetchdelta-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/fetchdelta-com/lifecycle/fetchdelta-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fetchdelta-com-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/fetchdelta-com/overlays/fetchdelta-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fetchdelta-com-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/fetchdelta-com/mcp/fetchdelta-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/fetchdelta-com-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/fetchdelta-com/errors/fetchdelta-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fetchdelta-com-problem-types.yml
- group: build
  href: https://artifacts.apis.io/fetchdelta-com/integrations/fetchdelta-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fetchdelta-com-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/fetchdelta-com/packages/fetchdelta-com-packages.yml
  title: ''
  type: SDKs
  url: packages/fetchdelta-com-packages.yml
- group: build
  href: https://artifacts.apis.io/fetchdelta-com/packages/fetchdelta-com-packages.yml
  title: ''
  type: Packages
  url: packages/fetchdelta-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/fetchdelta-com/authentication/fetchdelta-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fetchdelta-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/fetchdelta-com/agentic-access/fetchdelta-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fetchdelta-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/fetchdelta-com/plans/fetchdelta-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fetchdelta-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fetchdelta-com/rules/fetchdelta-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fetchdelta-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fetchdelta-com/json-ld/fetchdelta-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fetchdelta-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/fetchdelta-com/vocabulary/fetchdelta-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fetchdelta-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fetchdelta-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fetchdelta-com/data-model/fetchdelta-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fetchdelta-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/fetchdelta-com/conformance/fetchdelta-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fetchdelta-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fetchdelta-com/llms/fetchdelta-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fetchdelta-com-llms.txt
- group: other
  href: https://artifacts.apis.io/fetchdelta-com/a2a/fetchdelta-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/fetchdelta-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/fetchdelta-com/well-known/fetchdelta-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fetchdelta-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fetchdelta-com/hosts/fetchdelta-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fetchdelta-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fetchdelta-com/vendors/fetchdelta-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fetchdelta-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://fetchdelta.com/docs
- group: auth
  href: https://artifacts.apis.io/fetchdelta-com/security/fetchdelta-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fetchdelta-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fetchdelta.com/
- group: docs
  title: ''
  type: APIReference
  url: https://fetchdelta.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://fetchdelta.com/skill.md
- group: commercial
  title: ''
  type: Pricing
  url: https://fetchdelta.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://github.com/henrihallik/fetchdelta-client/issues
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/henrihallik/fetchdelta-client
created: '2026-11-07'
description: FetchDelta sells public web and market data to AI agents, paid per request in USDC over x402. Its API resolves public pages to Markdown and tables, diffs pages, extracts pricing snapshots, runs prepaid 30-day page watches, and serves GPU rental prices and history, weather forecasts, x402 market demand data and agent card / MCP data QA, with free previews. It publishes an OpenAPI, a remote MCP server, an A2A agent card, apis.json, an RFC 9727 api-catalog, an agent-skills index and an x402 catalog.
image: https://fetchdelta.com/catalog.png
json_schemas:
- name: DiffResponse
  property_count: 17
  slug: fetchdelta-com-diff-response
- name: PageWatchPurchaseResponse
  property_count: 7
  slug: fetchdelta-com-page-watch-purchase-response
- name: PageWatchStatusResponse
  property_count: 3
  slug: fetchdelta-com-page-watch-status-response
- name: PreviewResponse
  property_count: 27
  slug: fetchdelta-com-preview-response
- name: PricingSnapshotResponse
  property_count: 8
  slug: fetchdelta-com-pricing-snapshot-response
- name: ResolveResponse
  property_count: 25
  slug: fetchdelta-com-resolve-response
jsonld:
- class_count: 11
  name: Fetchdelta Com Context
  property_count: 79
  slug: fetchdelta-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at fetchdelta.com; 18 tools listed.
  name: FetchDelta MCP server
  slug: fetchdelta-mcp-server
modified: '2026-12-24'
name: FetchDelta
nav: Providers
network: true
overview: 'FetchDelta publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Data Qa API, Gpu API, Meta API, and 8 more. Tagged areas include Company, Artificial Intelligence, Data, Pricing, and GPU.


  The FetchDelta catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FetchDelta''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, pricing, and 29 more developer resources.'
plans:
- name: FetchDelta Plans Pricing
  plan_count: 11
  slug: fetchdelta-com-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 2
  name: FetchDelta Rate Limits
  slug: fetchdelta-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: FetchDelta API Rules
  rule_count: 65
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 6
  slug: fetchdelta-com-rules
score:
  band: strong
  composite: 56.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.75
  coverage:
    artifact_dirs: 29
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 9.8
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 73.9
    developer_ergonomics: 67.4
    discoverability: 91.7
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: FetchDelta Authentication
  slug: fetchdelta-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: FetchDelta Domain Security
  slug: fetchdelta-com-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: FetchDelta Vulnerability Disclosure
  slug: fetchdelta-com-vulnerability-disclosure
  summary_line: contact published
skill_count: 6
skills:
- name: check-agent-cards
  slug: fetchdelta-com-check-agent-cards
  url: https://artifacts.apis.io/fetchdelta-com/skills/fetchdelta-com-check-agent-cards.md
- name: compare-gpu-rentals
  slug: fetchdelta-com-compare-gpu-rentals
  url: https://artifacts.apis.io/fetchdelta-com/skills/fetchdelta-com-compare-gpu-rentals.md
- name: compare-x402-demand
  slug: fetchdelta-com-compare-x402-demand
  url: https://artifacts.apis.io/fetchdelta-com/skills/fetchdelta-com-compare-x402-demand.md
- name: find-weather-windows
  slug: fetchdelta-com-find-weather-windows
  url: https://artifacts.apis.io/fetchdelta-com/skills/fetchdelta-com-find-weather-windows.md
- name: monitor-public-pages
  slug: fetchdelta-com-monitor-public-pages
  url: https://artifacts.apis.io/fetchdelta-com/skills/fetchdelta-com-monitor-public-pages.md
- name: fetchdelta-preview-then-buy
  slug: fetchdelta-com-skill
  url: https://artifacts.apis.io/fetchdelta-com/skills/fetchdelta-com-skill.md
slug: fetchdelta-com
tags:
- Company
- Artificial Intelligence
- Data
- Pricing
- GPU
- MCP
- Web Scraping
- x402
website: https://fetchdelta.com/
---
