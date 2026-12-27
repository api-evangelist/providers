---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Allium Agentic Access
  operation_count: 8
  slug: allium-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.allium.so
  baseurl_source: declared
  description: The Explorer API from Allium — 6 operation(s) for explorer.
  name: Allium Explorer API
  phrasing_intents:
  - id: execute_query_api_v1_explorer_queries__query_id__run_post
    intent: Run an explorer query
    question: Can I execute a saved query through the explorer?
  - id: execute_query_async_api_v1_explorer_queries__query_id__run_async_post
    intent: Run a saved query in the background
    question: Can I kick off a long-running query and check back later?
  - id: get_latest_query_run_handler_api_v1_explorer_query_runs_get
    intent: Get the latest query run for a query
    question: What was the most recent run of a saved query?
  - id: get_query_run_status_api_v1_explorer_query_runs__run_id__status_get
    intent: Check the status of a query run
    question: Has my query run finished yet?
  - id: get_query_run_results_api_v1_explorer_query_runs__run_id__results_get
    intent: Get the results of a query run
    question: What did my query return when it ran?
  - id: cancel_query_run_api_v1_explorer_query_runs__run_id__cancel_post
    intent: Cancel a running query run
    question: How do I stop a query that is still running?
  phrasing_ops: 6
  slug: allium-explorer-api
- baseURL: https://api.allium.so
  baseurl_source: declared
  description: The ping API from Allium — 1 operation(s) for ping.
  name: Allium Ping API
  phrasing_intents:
  - id: ping_ping_get
    intent: Ping the Allium service
    question: Is the Allium service up and responding?
  phrasing_ops: 1
  slug: allium-ping-api
- baseURL: https://api.allium.so
  baseurl_source: declared
  description: The Polygon API from Allium — 1 operation(s) for polygon.
  name: Allium Polygon API
  phrasing_intents:
  - id: get_polygon_nfts_api_v1_polygon_nfts__get
    intent: List Polygon NFTs minted in a time range
    question: Which Polygon NFTs were minted between two timestamps?
  phrasing_ops: 1
  slug: allium-polygon-api
artifact_total: 16
asyncapis:
- description: ''
  name: Allium Webhooks
  slug: allium-webhooks
collections:
- collection_type: open
  name: Allium Explorer API
  slug: open-allium-explorer-api
- collection_type: open
  name: Allium Explorer ping API
  slug: open-allium-ping-api
- collection_type: open
  name: Allium Explorer Polygon API
  slug: open-allium-polygon-api
common:
- group: other
  href: https://artifacts.apis.io/allium/capabilities/allium-capability-edges.yml
  title: Allium Business Capability Map
  type: CapabilityMap
  url: capabilities/allium-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/allium/plans/allium-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/allium-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://alliumresearch.substack.com/feed
- group: auth
  href: https://artifacts.apis.io/allium/security/allium-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/allium-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://allium.so
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.allium.so/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.allium.so/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.allium.so/api/developer/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.allium.so/api/developer/overview
- group: start
  title: ''
  type: SignUp
  url: https://app.allium.so/join
- group: company
  title: ''
  type: Blog
  url: https://www.allium.so/blog
- group: operate
  title: ''
  type: Support
  url: https://www.allium.so/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.allium.so/ai/machine-payments/endpoints-pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.allium.so/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.allium.so/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.allium.so
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.allium.so/changelog/overview
- group: auth
  title: ''
  type: Compliance
  url: https://trust.allium.so/
- group: docs
  href: https://artifacts.apis.io/allium/openapi/_original/allium-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/allium-openapi-original.json
- group: agent
  href: https://artifacts.apis.io/allium/llms/allium-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/allium-llms.txt
- group: agent
  href: https://artifacts.apis.io/allium/mcp/allium-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/allium-mcp.yml
- group: agent
  href: https://artifacts.apis.io/allium/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/allium/packages/allium-packages.yml
  title: ''
  type: Packages
  url: packages/allium-packages.yml
- group: auth
  href: https://artifacts.apis.io/allium/authentication/allium-authentication.yml
  title: ''
  type: Authentication
  url: authentication/allium-authentication.yml
- group: design
  href: https://artifacts.apis.io/allium/conformance/allium-conformance.yml
  title: ''
  type: Conformance
  url: conformance/allium-conformance.yml
- group: auth
  href: https://artifacts.apis.io/allium/security/allium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allium-domain-security.yml
- group: design
  href: https://artifacts.apis.io/allium/errors/allium-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/allium-problem-types.yml
- group: design
  href: https://artifacts.apis.io/allium/conventions/allium-conventions.yml
  title: ''
  type: Conventions
  url: conventions/allium-conventions.yml
- group: design
  href: https://artifacts.apis.io/allium/lifecycle/allium-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/allium-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/allium/data-model/allium-data-model.yml
  title: ''
  type: DataModel
  url: data-model/allium-data-model.yml
- group: other
  href: https://artifacts.apis.io/allium/overlays/allium-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/allium-openapi-overlay.yaml
- group: operate
  href: https://artifacts.apis.io/allium/changelog/allium-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/allium-changelog.yml
- group: agent
  href: https://artifacts.apis.io/allium/agentic-access/allium-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/allium-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/allium/asyncapi/allium-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/allium-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/allium/terms/allium-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/allium-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/allium/privacy/allium-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/allium-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/allium/compliance/allium-compliance.yml
  title: ''
  type: Attestations
  url: compliance/allium-compliance.yml
- group: other
  href: https://artifacts.apis.io/allium/eligibility/allium-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/allium-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/allium/ai-preferences/allium-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/allium-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/allium/data-license/allium-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/allium-data-license.yml
created: '2026-07-17'
description: 'Allium is an enterprise blockchain data platform that transforms raw on-chain data from 150+ blockchains into verified, decision-grade intelligence for institutional finance. It indexes and decodes activity across 10,000+ protocols and exposes it through Realtime REST APIs (sub-second wallet balances, holdings, PnL, DeFi positions, NFTs, DEX trades and Hyperliquid data), Datastreams (Kafka/Pub-Sub/SNS/websocket event feeds), Beam custom pipelines, the Explorer/Datashares historical layer, and Allium Terminal for research. It also ships an AI layer: a hosted MCP server, packaged Agent Skills, and x402 machine-payment endpoints. Customers include Visa, Grayscale, Phantom, MetaMask, MoonPay and the Federal Reserve. Backed by Amplify Partners, Kleiner Perkins and Theory Ventures.'
finops:
- has_sources: true
  method: derived
  name: Allium Finops
  primary_unit: call
  service_category: ''
  slug: allium-finops
  template: false
image: https://www.allium.so/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.allium.so over HTTP; 4 tools listed.
  name: Allium MCP Server
  slug: allium
modified: '2026-10-06'
name: Allium
nav: Providers
network: true
overview: 'Allium publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Explorer API, Ping API, and Polygon API. Tagged areas include Company, Data Analytics, Blockchain, Cryptocurrency, and Web3.


  The Allium catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Allium''s developer surface includes documentation, API reference, getting-started guide, signup flow, engineering blog, support, pricing, and 33 more developer resources.'
plans:
- name: Allium Plans Pricing
  plan_count: 8
  slug: allium-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Allium API Rules
  rule_count: 48
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 1
  slug: allium-rules
score:
  band: strong
  composite: 61.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.43
      facet: regulatory
      mean: 19.5
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.17
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 31.8
    contract_quality: 51.7
    developer_ergonomics: 62.8
    discoverability: 75.0
    operational_transparency: 35.7
  previous_composite: 61.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/allium/allium-2026-07-25T195712.png
security:
- kind: authentication
  name: Allium Authentication
  slug: allium-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Allium Domain Security
  slug: allium-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Allium Trust Center
  slug: allium-trust-center
  summary_line: SOC 1 Type 1, SOC 1 Type 2, SOC 2 Type 1, SOC 2 Type 2
skill_count: 1
skills:
- name: Run an Allium Explorer query and fetch results
  slug: allium-run-explorer-query
  url: https://artifacts.apis.io/allium/skills/allium-run-explorer-query.md
slug: allium
tags:
- Company
- Data Analytics
- Blockchain
- Cryptocurrency
- Web3
- Data Infrastructure
- Real-Time Data
- Stablecoins
- DeFi
- Machine Payments
website: https://allium.so
---
