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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: true
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: true
    openapi_examples: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 65.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Polystrike Agentic Access
  operation_count: 27
  slug: polystrike-xyz-agentic-access
  summary_line: 27 operations · 3 acting
api_count: 1
apis:
- baseURL: https://polystrike.xyz
  baseurl_source: declared
  description: Lists and downloads Parquet files of counter, price and order-book snapshots. Files older than 30 days and the archive manifest are open; the full archive needs a Data key.
  name: Polystrike Bulk API
  slug: polystrike-xyz-bulk-api
- baseURL: https://polystrike.xyz
  baseurl_source: declared
  description: Returns counter snapshots, bucket prices, order books and every captured post for an account, with deleted posts and the counted verdict, paged by cursor.
  name: Polystrike History API
  slug: polystrike-xyz-history-api
- baseURL: https://polystrike.xyz
  baseurl_source: declared
  description: Returns the live counters and the gaps between them for each open market window, and recent posts marked as counted or not counted.
  name: Polystrike Metadata API
  slug: polystrike-xyz-metadata-api
- baseURL: https://polystrike.xyz
  baseurl_source: declared
  description: Returns the error record of past settled Elon Musk events by horizon, with the resolved range and observed count for each event.
  name: Polystrike Performance API
  slug: polystrike-xyz-performance-api
- baseURL: https://polystrike.xyz
  baseurl_source: declared
  description: Returns the counters, posting pace and Polymarket price of each bucket for the open windows, under the /prediction path. It carries no forecasts.
  name: Polystrike Bucket Prices API
  slug: polystrike-xyz-predictions-api
- baseURL: https://polystrike.xyz
  baseurl_source: declared
  description: Checks API health, issues trial keys, claims a Data key from a USDC payment and takes waitlist requests.
  name: Polystrike System API
  slug: polystrike-xyz-system-api
artifact_total: 24
asyncapis:
- description: 'Prefer X-API-Key. The legacy api_key query parameter is accepted. Trial and Data only. On pro_required the server closes with 1008. Stop and check credentials. On transient disconnect use exponential '
  name: Polystrike live counters
  slug: polystrike-xyz-live-counters-asyncapi
common:
- group: operate
  href: https://artifacts.apis.io/polystrike-xyz/changelog/polystrike-xyz-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/polystrike-xyz-changelog.yml
- group: build
  href: https://artifacts.apis.io/polystrike-xyz/packages/polystrike-xyz-packages.yml
  title: ''
  type: SDKs
  url: packages/polystrike-xyz-packages.yml
- group: build
  href: https://artifacts.apis.io/polystrike-xyz/packages/polystrike-xyz-packages.yml
  title: ''
  type: Packages
  url: packages/polystrike-xyz-packages.yml
- group: other
  href: https://artifacts.apis.io/polystrike-xyz/overlays/polystrike-xyz-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/polystrike-xyz-openapi-overlay.yaml
- group: docs
  href: https://artifacts.apis.io/polystrike-xyz/asyncapi/polystrike-xyz-live-counters-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/polystrike-xyz-live-counters-asyncapi.yml
- group: commercial
  href: https://artifacts.apis.io/polystrike-xyz/plans/polystrike-xyz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/polystrike-xyz-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/polystrike-xyz/cli/polystrike-xyz-cli.yml
  title: ''
  type: CLI
  url: cli/polystrike-xyz-cli.yml
- group: design
  href: https://artifacts.apis.io/polystrike-xyz/conventions/polystrike-xyz-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/polystrike-xyz-conventions.yml
- group: design
  href: https://artifacts.apis.io/polystrike-xyz/conventions/polystrike-xyz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/polystrike-xyz-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://polystrike.xyz/docs/api/overview/
- group: build
  href: https://artifacts.apis.io/polystrike-xyz/mcp/polystrike-xyz-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/polystrike-xyz-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/polystrike-xyz/well-known/polystrike-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/polystrike-xyz-well-known.yml
- group: build
  href: https://artifacts.apis.io/polystrike-xyz/integrations/polystrike-xyz-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/polystrike-xyz-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/polystrike-xyz/agentic-access/polystrike-xyz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/polystrike-xyz-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/polystrike-xyz/rate-limits/polystrike-xyz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/polystrike-xyz-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/polystrike-xyz/rules/polystrike-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/polystrike-xyz-rules.yml
- group: design
  href: https://artifacts.apis.io/polystrike-xyz/json-ld/polystrike-xyz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/polystrike-xyz-context.jsonld
- group: design
  href: https://artifacts.apis.io/polystrike-xyz/vocabulary/polystrike-xyz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/polystrike-xyz-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/polystrike-xyz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/polystrike-xyz/data-model/polystrike-xyz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/polystrike-xyz-data-model.yml
- group: auth
  href: https://artifacts.apis.io/polystrike-xyz/authentication/polystrike-xyz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/polystrike-xyz-authentication.yml
- group: design
  href: https://artifacts.apis.io/polystrike-xyz/lifecycle/polystrike-xyz-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/polystrike-xyz-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/polystrike-xyz/errors/polystrike-xyz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/polystrike-xyz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/polystrike-xyz/conformance/polystrike-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/polystrike-xyz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/polystrike-xyz/llms/polystrike-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/polystrike-xyz-llms.txt
- group: agent
  href: https://artifacts.apis.io/polystrike-xyz/mcp/polystrike-xyz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/polystrike-xyz-mcp.yml
- group: other
  href: https://artifacts.apis.io/polystrike-xyz/hosts/polystrike-xyz-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/polystrike-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/polystrike-xyz/vendors/polystrike-xyz-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/polystrike-xyz-vendors.yml
- group: auth
  href: https://artifacts.apis.io/polystrike-xyz/security/polystrike-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polystrike-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://polystrike.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://polystrike.xyz/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://polystrike.xyz/docs/api/overview/
- group: start
  title: ''
  type: GettingStarted
  url: https://polystrike.xyz/docs/guides/quickstart/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://polystrike.xyz/agents
- group: commercial
  title: ''
  type: Pricing
  url: https://polystrike.xyz/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://polystrike.xyz/#get-key
- group: operate
  title: ''
  type: StatusPage
  url: https://polystrike.xyz/status
- group: other
  title: x402 discovery (AgentCash)
  type: X-X402Discovery
  url: https://polystrike.xyz/openapi.json
- group: other
  title: RFC 9727 API catalog (linkset)
  type: X-APICatalog
  url: https://polystrike.xyz/.well-known/api-catalog
- group: company
  title: Polymarket Market Research
  type: Blog
  url: https://polystrike.xyz/research
created: '2026-10-31'
description: Polystrike records the Polymarket post-count markets for Elon Musk and Ted Cruz on X and Donald Trump on Truth Social. For each open market it keeps its own count, the XTracker count that settles the market and the number shown on the Polymarket page, along with the posts, bucket prices and order books behind them. Developers and agents read the record over a REST API, a WebSocket, a remote MCP server and Parquet files, using an API key or a per-call x402 payment in USDC on Base. Files older than 30 days are open under CC BY 4.0.
image: https://polystrike.xyz/og/board-20261202.png
json_schemas:
- name: KeyClaimRequest
  property_count: 4
  slug: polystrike-xyz-key-claim-request
- name: KeyPaymentIntent
  property_count: 5
  slug: polystrike-xyz-key-payment-intent
- name: KeyTrialRequest
  property_count: 2
  slug: polystrike-xyz-key-trial-request
- name: WaitlistRequest
  property_count: 5
  slug: polystrike-xyz-waitlist-request
jsonld:
- class_count: 4
  name: Polystrike Xyz Context
  property_count: 11
  slug: polystrike-xyz-context
layout: provider
mcp_servers:
- description: Remote MCP server at polystrike.xyz requiring an API key; 5 tools listed.
  name: Polystrike MCP Server
  slug: polystrike
modified: '2026-12-24'
name: Polystrike
nav: Providers
network: true
overview: 'Polystrike publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Bulk API, History API, Metadata API, and 3 more. Tagged areas include Company, Finance, Data, Prediction-Market, and Cryptocurrency.


  The Polystrike catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Polystrike''s developer surface includes changelog, CLI, authentication, documentation, API reference, getting-started guide, pricing, and 33 more developer resources.'
plans:
- name: Polystrike Plans Pricing
  plan_count: 6
  slug: polystrike-xyz-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 3
  name: Polystrike Rate Limits
  slug: polystrike-xyz-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Polystrike API Rules
  rule_count: 59
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 8
  slug: polystrike-xyz-rules
score:
  band: strong
  composite: 60.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 20.6
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.1
  coverage:
    artifact_dirs: 35
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 24.1
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 79.9
    developer_ergonomics: 74.4
    discoverability: 85.0
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/polystrike-xyz/polystrike-xyz-2026-11-03T141359.png
security:
- kind: authentication
  name: Polystrike Authentication
  slug: polystrike-xyz-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Polystrike Domain Security
  slug: polystrike-xyz-domain-security
  summary_line: TLSv1.3
skill_count: 5
skills:
- name: polystrike-access
  slug: polystrike-xyz-access
  url: https://artifacts.apis.io/polystrike-xyz/skills/polystrike-xyz-access.md
- name: polystrike-bulk-download
  slug: polystrike-xyz-bulk-download
  url: https://artifacts.apis.io/polystrike-xyz/skills/polystrike-xyz-bulk-download.md
- name: polystrike-live-counts
  slug: polystrike-xyz-live-counts
  url: https://artifacts.apis.io/polystrike-xyz/skills/polystrike-xyz-live-counts.md
- name: polystrike-market-history
  slug: polystrike-xyz-market-history
  url: https://artifacts.apis.io/polystrike-xyz/skills/polystrike-xyz-market-history.md
- name: polystrike-post-history
  slug: polystrike-xyz-post-history
  url: https://artifacts.apis.io/polystrike-xyz/skills/polystrike-xyz-post-history.md
slug: polystrike-xyz
tags:
- Company
- Finance
- Data
- Prediction-Market
- Cryptocurrency
- Social Media
- Market Data
website: https://polystrike.xyz/
---
