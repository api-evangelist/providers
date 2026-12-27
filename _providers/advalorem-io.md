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
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 1
  name: Ad Valorem Agentic Access
  operation_count: 23
  slug: advalorem-io-agentic-access
  summary_line: 23 operations · 5 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: https://agentic.advalorem.io/api/v1
  baseurl_source: declared
  description: The Capabilities API from Ad Valorem, for capabilities.
  name: Ad Valorem Capabilities API
  slug: advalorem-io-capabilities-api
- baseURL: https://builder.advalorem.io
  baseurl_source: declared
  description: OpenAPI + discovery endpoints
  name: Ad Valorem Discovery API
  slug: advalorem-io-discovery-api
- baseURL: https://mev.advalorem.io
  baseurl_source: declared
  description: The Intelligence API from Ad Valorem, for intelligence.
  name: Ad Valorem Intelligence API
  slug: advalorem-io-intelligence-api
- baseURL: https://agentic.advalorem.io/api/v1
  baseurl_source: declared
  description: The Jobs API from Ad Valorem, for jobs.
  name: Ad Valorem Jobs API
  slug: advalorem-io-jobs-api
- baseURL: https://builder.advalorem.io
  baseurl_source: declared
  description: The three-method execution surface
  name: Ad Valorem JSON RPC API
  slug: advalorem-io-json-rpc-api
- baseURL: https://builder.advalorem.io
  baseurl_source: declared
  description: Health / operations
  name: Ad Valorem Ops API
  slug: advalorem-io-ops-api
- baseURL: https://agentic.advalorem.io/api/v1
  baseurl_source: declared
  description: The Outcomes API from Ad Valorem, for outcomes.
  name: Ad Valorem Outcomes API
  slug: advalorem-io-outcomes-api
- baseURL: https://mev.advalorem.io
  baseurl_source: declared
  description: The Preview API from Ad Valorem, for preview.
  name: Ad Valorem Preview API
  slug: advalorem-io-preview-api
- baseURL: https://agentic.advalorem.io/api/v1
  baseurl_source: declared
  description: The Providers API from Ad Valorem, for providers.
  name: Ad Valorem Providers API
  slug: advalorem-io-providers-api
- baseURL: https://builder.advalorem.io
  baseurl_source: declared
  description: x402 v2 discovery
  name: Ad Valorem X402 API
  slug: advalorem-io-x402-api
artifact_total: 24
common:
- group: agent
  title: ''
  type: MCPServer
  url: https://mev.advalorem.io/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://agentic.advalorem.io/mcp
- group: agent
  href: https://artifacts.apis.io/advalorem-io/agentic-access/advalorem-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/advalorem-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/advalorem-io/rate-limits/advalorem-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/advalorem-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/advalorem-io/plans/advalorem-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/advalorem-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/advalorem-io/rules/advalorem-io-rules.yml
  title: ''
  type: Spectral
  url: rules/advalorem-io-rules.yml
- group: design
  href: https://artifacts.apis.io/advalorem-io/json-ld/advalorem-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/advalorem-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/advalorem-io/vocabulary/advalorem-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/advalorem-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/advalorem-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/advalorem-io/data-model/advalorem-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/advalorem-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/advalorem-io/conventions/advalorem-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/advalorem-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/advalorem-io/conventions/advalorem-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/advalorem-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/advalorem-io/errors/advalorem-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/advalorem-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/advalorem-io/errors/advalorem-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/advalorem-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/advalorem-io/conformance/advalorem-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/advalorem-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/advalorem-io/overlays/advalorem-io-agentnet-outcomes-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/advalorem-io-agentnet-outcomes-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/advalorem-io/llms/advalorem-io-mev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/advalorem-io-mev-llms.txt
- group: agent
  href: https://artifacts.apis.io/advalorem-io/llms/advalorem-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/advalorem-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/advalorem-io/llms/advalorem-io-builder-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/advalorem-io-builder-llms.txt
- group: agent
  href: https://artifacts.apis.io/advalorem-io/llms/advalorem-io-agentic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/advalorem-io-agentic-llms.txt
- group: build
  href: https://artifacts.apis.io/advalorem-io/mcp/advalorem-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/advalorem-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/advalorem-io/well-known/advalorem-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/advalorem-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/advalorem-io/hosts/advalorem-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/advalorem-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/advalorem-io/integrations/advalorem-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/advalorem-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/advalorem-io/vendors/advalorem-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/advalorem-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/advalorem-io/authentication/advalorem-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/advalorem-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://advalorem.io/
- group: auth
  href: https://artifacts.apis.io/advalorem-io/security/advalorem-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/advalorem-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://builder.advalorem.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://mev.advalorem.io/api/
- group: company
  title: ''
  type: Blog
  url: https://advalorem.substack.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://advalorem.io/privacy-policy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://advalorem.io/terms-of-service.html
- group: agent
  title: ''
  type: LLMsTxt
  url: https://advalorem.io/llms.txt
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@AdValorem-Invest-Build-Give
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://advalorem.io/privacy-policy.html
created: '2026-12-24'
description: 'Ad Valorem (AdValorem) is an operating company founded by Val Kleyman spanning investing (AdValorem Syndicate), AI consulting (Your AI Guy), agent-native automation (AdValorem Agentic / AgentNet) and philanthropy (Love of Humanity). Its developer surface is agent-first: MEV Intelligence, a pay-per-call Ethereum MEV intelligence API and remote MCP server (liquidation waves, searcher leaderboards, builder routing, risk-enriched opportunity feed) settled in USDC on Base via x402; the AgentNet outcome execution network (plan, quote, execute, status, result) with its own MCP server; and the AdValorem Builder JSON-RPC execution surface for submitting Ethereum MEV bundles to its rbuilder.'
image: https://advalorem.io/og-image.png
json_schemas:
- name: JsonRpcEnvelope
  property_count: 4
  slug: advalorem-io-json-rpc-envelope
- name: JsonRpcResponse
  property_count: 0
  slug: advalorem-io-json-rpc-response
- name: X402Body
  property_count: 2
  slug: advalorem-io-x402-body
jsonld:
- class_count: 12
  name: Advalorem Io Context
  property_count: 47
  slug: advalorem-io-context
layout: provider
mcp_servers:
- description: ''
  name: Ad Valorem MCP Server
  slug: mcp
- description: ''
  name: Ad Valorem MCP Server
  slug: mcp-2
modified: '2026-12-24'
name: Ad Valorem
nav: Providers
network: true
overview: 'Ad Valorem publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Capabilities API, Discovery API, Intelligence API, and 7 more. Tagged areas include Company, MEV, Ethereum, x402, and MCP.


  The Ad Valorem catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ad Valorem''s developer surface includes authentication, documentation, API reference, engineering blog, YouTube channel, and 31 more developer resources.'
plans:
- name: Ad Valorem Plans Pricing
  plan_count: 7
  slug: advalorem-io-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 1
  name: Ad Valorem Rate Limits
  slug: advalorem-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Ad Valorem API Rules
  rule_count: 49
  severity_counts:
    error: 39
    hint: 0
    info: 4
    warn: 6
  slug: advalorem-io-rules
score:
  band: developing
  composite: 46.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.07
  coverage:
    artifact_dirs: 24
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 69.3
    developer_ergonomics: 32.0
    discoverability: 80.0
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 40.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Ad Valorem Authentication
  slug: advalorem-io-authentication
  summary_line: apiKey/http · 5 schemes
- kind: domain-security
  name: Ad Valorem Domain Security
  slug: advalorem-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: scan-liquidation-waves
  slug: advalorem-io-scan-liquidation-waves
  url: https://artifacts.apis.io/advalorem-io/skills/advalorem-io-scan-liquidation-waves.md
- name: submit-mev-bundle
  slug: advalorem-io-submit-mev-bundle
  url: https://artifacts.apis.io/advalorem-io/skills/advalorem-io-submit-mev-bundle.md
slug: advalorem-io
tags:
- Company
- MEV
- Ethereum
- x402
- MCP
- AI Agents
- Blockchain
- DeFi
- Liquidations
website: https://advalorem.io/
---
