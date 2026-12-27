---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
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
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Liquid Compute Agentic Access
  operation_count: 17
  slug: liquid-compute-agentic-access
  summary_line: 17 operations
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP) that runs Liquid Compute GPU acceptance tests on NVIDIA GPU nodes you administer; OAuth 2.1 sign-in with a Liquid Compute account, scope gpu_tests (documented in do
  name: Liquid Compute GPU Test MCP Server
  slug: gpu-test-mcp-server
- baseURL: https://api.liquidcompute.co
  baseurl_source: declared
  description: Intraday per-GPU custom index values on a 30-minute UTC grid. Only realized intervals are returned. Custom indices are per-GPU series (identifiers like `h100-us`, `h200-us`, `b200-us`, `b300-us`, `a10
  name: Liquid Compute Custom Index API
  slug: liquid-compute-custom-index-api
- baseURL: https://api.liquidcompute.co
  baseurl_source: declared
  description: Current vendor-published GPU offers normalized to USD per GPU-hour. The response identifies the scrape run and its per-source coverage; `partial` runs are returned with the vendors they could reach ra
  name: Liquid Compute GPU Market Prices API
  slug: liquid-compute-gpu-market-prices-api
- baseURL: https://api.liquidcompute.co
  baseurl_source: declared
  description: Service health.
  name: Liquid Compute Health API
  slug: liquid-compute-health-api
- baseURL: https://api.liquidcompute.co
  baseurl_source: declared
  description: Per-deal GPU compute transaction records — chip, contract type, term, VWAP price, discount, GPU count, region, and date for individual private deals. Included with Enterprise, with the full dataset av
  name: Liquid Compute Private Transactions API
  slug: liquid-compute-private-transactions-api
- baseURL: https://api.liquidcompute.co
  baseurl_source: declared
  description: 'Daily token prices to read beside the GPU index: per-million-token prices for model tiers and individual models. Every value carries its source, and `attribution` is the text to show beside it. | Seri'
  name: Liquid Compute Reference Series API
  slug: liquid-compute-reference-series-api
- baseURL: https://api.liquidcompute.co
  baseurl_source: declared
  description: When each dataset last updated and when its next update is due. Open to any valid API key.
  name: Liquid Compute Status API
  slug: liquid-compute-status-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/liquid-compute/agentic-access/liquid-compute-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/liquid-compute-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/liquid-compute/rate-limits/liquid-compute-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/liquid-compute-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/liquid-compute/rules/liquid-compute-rules.yml
  title: ''
  type: Spectral
  url: rules/liquid-compute-rules.yml
- group: design
  href: https://artifacts.apis.io/liquid-compute/json-ld/liquid-compute-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/liquid-compute-context.jsonld
- group: design
  href: https://artifacts.apis.io/liquid-compute/vocabulary/liquid-compute-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/liquid-compute-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/liquid-compute/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/liquid-compute/data-model/liquid-compute-data-model.yml
  title: ''
  type: DataModel
  url: data-model/liquid-compute-data-model.yml
- group: design
  href: https://artifacts.apis.io/liquid-compute/conventions/liquid-compute-conventions.yml
  title: ''
  type: Conventions
  url: conventions/liquid-compute-conventions.yml
- group: start
  href: https://artifacts.apis.io/liquid-compute/sandbox/liquid-compute-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/liquid-compute-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/liquid-compute/scopes/liquid-compute-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/liquid-compute-scopes.yml
- group: operate
  href: https://artifacts.apis.io/liquid-compute/lifecycle/liquid-compute-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/liquid-compute-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/liquid-compute/lifecycle/liquid-compute-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/liquid-compute-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/liquid-compute/errors/liquid-compute-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/liquid-compute-problem-types.yml
- group: design
  href: https://artifacts.apis.io/liquid-compute/conformance/liquid-compute-conformance.yml
  title: ''
  type: Conformance
  url: conformance/liquid-compute-conformance.yml
- group: other
  href: https://artifacts.apis.io/liquid-compute/overlays/liquid-compute-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/liquid-compute-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/liquid-compute/llms/liquid-compute-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liquid-compute-llms.txt
- group: build
  href: https://artifacts.apis.io/liquid-compute/mcp/liquid-compute-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/liquid-compute-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/liquid-compute/mcp/liquid-compute-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/liquid-compute-mcp.yml
- group: agent
  href: https://artifacts.apis.io/liquid-compute/well-known/liquid-compute-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/liquid-compute-well-known.yml
- group: other
  href: https://artifacts.apis.io/liquid-compute/hosts/liquid-compute-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/liquid-compute-hosts.yml
- group: other
  href: https://artifacts.apis.io/liquid-compute/vendors/liquid-compute-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/liquid-compute-vendors.yml
- group: build
  href: https://artifacts.apis.io/liquid-compute/packages/liquid-compute-packages.yml
  title: ''
  type: SDKs
  url: packages/liquid-compute-packages.yml
- group: build
  href: https://artifacts.apis.io/liquid-compute/packages/liquid-compute-packages.yml
  title: ''
  type: Packages
  url: packages/liquid-compute-packages.yml
- group: auth
  href: https://artifacts.apis.io/liquid-compute/authentication/liquid-compute-authentication.yml
  title: ''
  type: Authentication
  url: authentication/liquid-compute-authentication.yml
- group: auth
  href: https://artifacts.apis.io/liquid-compute/security/liquid-compute-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liquid-compute-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://liquidcompute.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.liquidcompute.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.liquidcompute.com/
- group: company
  title: ''
  type: Blog
  url: https://liquidcompute.com/insights
- group: company
  title: ''
  type: About
  url: https://liquidcompute.com/about
- group: operate
  title: ''
  type: Contact
  url: https://liquidcompute.com/contact
- group: company
  title: ''
  type: Careers
  url: https://liquidcompute.com/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://liquidcompute.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://liquidcompute.com/privacy/access-requests
created: '2026-12-23'
description: 'Liquid Compute is building the financial layer for GPU compute: reference price indices for GPU capacity (USD per GPU-hour), physical delivery of contracted capacity, credit against it, and a derivatives exchange (PMEX Markets) pending CFTC designation as a DCM and registration as a DCO. Its LiquidCompute API provides read-only, API-key authenticated access to GPU price index data, custom indices, private transaction data, current vendor GPU prices and reference series over HTTPS. Backed by Y Combinator, FirstMark and Chemistry.'
image: https://liquidcompute.com/opengraph-image
json_schemas:
- name: CommitmentCurve
  property_count: 20
  slug: liquid-compute-commitment-curve
- name: CustomIndexHistoryResponse
  property_count: 10
  slug: liquid-compute-custom-index-history-response
- name: CustomIndexReferenceResponse
  property_count: 4
  slug: liquid-compute-custom-index-reference-response
- name: PrivateTransactionsResponse
  property_count: 3
  slug: liquid-compute-private-transactions-response
- name: ReferenceSeriesCorrelationResponse
  property_count: 5
  slug: liquid-compute-reference-series-correlation-response
- name: ReferenceSeriesOffersResponse
  property_count: 3
  slug: liquid-compute-reference-series-offers-response
jsonld:
- class_count: 27
  name: Liquid Compute Context
  property_count: 121
  slug: liquid-compute-context
layout: provider
mcp_servers:
- description: Runs Liquid Compute GPU acceptance tests (DCGM diagnostics, CUTLASS GEMM, HBM/PCIe bandwidth, NCCL all-reduce) over SSH on NVIDIA GPU nodes that the user administers, and reports each measurement agai
  name: Liquid Compute MCP Server
  slug: com-liquidcompute-gcat
modified: '2026-12-23'
name: Liquid Compute
nav: Providers
network: true
overview: 'Liquid Compute publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Custom Index API, GPU Market Prices API, Health API, and 4 more. Tagged areas include Company, GPU, Compute, Market Data, and Price Indices.


  The Liquid Compute catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Liquid Compute''s developer surface includes sandbox, authentication, documentation, API reference, engineering blog, and 29 more developer resources.'
plans:
- name: Liquid Compute Plans Pricing
  plan_count: 0
  slug: liquid-compute-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 2
  name: Liquid Compute Rate Limits
  slug: liquid-compute-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Liquid Compute API Rules
  rule_count: 64
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 5
  slug: liquid-compute-rules
scopes:
- name: Liquid Compute Scopes
  scope_count: 1
  slug: liquid-compute-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 50.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.99
      facet: regulatory
      mean: 20.6
      score: 33.9
      weight: 0.15
    base: 48.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.48
  coverage:
    artifact_dirs: 30
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 80.4
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 31.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Liquid Compute Authentication
  slug: liquid-compute-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Liquid Compute Domain Security
  slug: liquid-compute-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 4
skills:
- name: custom-index-lookup
  slug: liquid-compute-custom-index-lookup
  url: https://artifacts.apis.io/liquid-compute/skills/liquid-compute-custom-index-lookup.md
- name: gpu-acceptance-test
  slug: liquid-compute-gpu-acceptance-test
  url: https://artifacts.apis.io/liquid-compute/skills/liquid-compute-gpu-acceptance-test.md
- name: gpu-price-monitoring
  slug: liquid-compute-gpu-price-monitoring
  url: https://artifacts.apis.io/liquid-compute/skills/liquid-compute-gpu-price-monitoring.md
- name: reference-series-analysis
  slug: liquid-compute-reference-series-analysis
  url: https://artifacts.apis.io/liquid-compute/skills/liquid-compute-reference-series-analysis.md
slug: liquid-compute
tags:
- Company
- GPU
- Compute
- Market Data
- Price Indices
- Financial Services
- Derivatives
- AI Infrastructure
website: https://liquidcompute.com/
---
