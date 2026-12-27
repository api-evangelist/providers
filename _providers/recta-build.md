---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Recta Agentic Access
  operation_count: 23
  slug: recta-build-agentic-access
  summary_line: 23 operations · 8 acting
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server exposing the Recta routes as tools (recta_preflight, recta_free_route, recta_trial_evaluation, recta_prepare_signed_request, recta_send_signed_request and the free re
  name: Recta MCP Server
  slug: recta-mcp
- baseURL: https://api.recta.build
  baseurl_source: declared
  description: The Golden Corridor API from Recta, for golden corridor.
  name: Recta Golden Corridor API
  slug: recta-build-golden-corridor-api
- baseURL: https://api.recta.build
  baseurl_source: declared
  description: The Preflight API from Recta, for preflight.
  name: Recta Preflight API
  slug: recta-build-preflight-api
- baseURL: https://api.recta.build
  baseurl_source: declared
  description: The Status API from Recta, for status.
  name: Recta Status API
  slug: recta-build-status-api
- baseURL: https://api.recta.build
  baseurl_source: declared
  description: The X402 API from Recta, for x402.
  name: Recta X402 API
  slug: recta-build-x402-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/recta-build/agentic-access/recta-build-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/recta-build-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/recta-build/rate-limits/recta-build-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/recta-build-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/recta-build/plans/recta-build-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/recta-build-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/recta-build/rules/recta-build-rules.yml
  title: ''
  type: Spectral
  url: rules/recta-build-rules.yml
- group: design
  href: https://artifacts.apis.io/recta-build/json-ld/recta-build-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/recta-build-context.jsonld
- group: design
  href: https://artifacts.apis.io/recta-build/vocabulary/recta-build-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/recta-build-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/recta-build/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/recta-build/data-model/recta-build-data-model.yml
  title: ''
  type: DataModel
  url: data-model/recta-build-data-model.yml
- group: operate
  href: https://artifacts.apis.io/recta-build/changelog/recta-build-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/recta-build-changelog.yml
- group: design
  href: https://artifacts.apis.io/recta-build/conventions/recta-build-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/recta-build-conventions.yml
- group: design
  href: https://artifacts.apis.io/recta-build/conventions/recta-build-conventions.yml
  title: ''
  type: Conventions
  url: conventions/recta-build-conventions.yml
- group: operate
  href: https://artifacts.apis.io/recta-build/lifecycle/recta-build-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/recta-build-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://api.recta.build/v1/status
- group: design
  href: https://artifacts.apis.io/recta-build/lifecycle/recta-build-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/recta-build-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/recta-build/errors/recta-build-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/recta-build-problem-types.yml
- group: design
  href: https://artifacts.apis.io/recta-build/conformance/recta-build-conformance.yml
  title: ''
  type: Conformance
  url: conformance/recta-build-conformance.yml
- group: other
  href: https://artifacts.apis.io/recta-build/overlays/recta-build-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/recta-build-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/recta-build/llms/recta-build-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/recta-build-llms.txt
- group: other
  href: https://artifacts.apis.io/recta-build/a2a/recta-build-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/recta-build-a2a.yml
- group: build
  href: https://artifacts.apis.io/recta-build/mcp/recta-build-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/recta-build-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/recta-build/well-known/recta-build-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/recta-build-well-known.yml
- group: other
  href: https://artifacts.apis.io/recta-build/hosts/recta-build-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/recta-build-hosts.yml
- group: build
  href: https://artifacts.apis.io/recta-build/integrations/recta-build-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/recta-build-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/recta-build/vendors/recta-build-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/recta-build-vendors.yml
- group: build
  href: https://artifacts.apis.io/recta-build/packages/recta-build-packages.yml
  title: ''
  type: SDKs
  url: packages/recta-build-packages.yml
- group: build
  href: https://artifacts.apis.io/recta-build/packages/recta-build-packages.yml
  title: ''
  type: Packages
  url: packages/recta-build-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://api.recta.build/llms.txt
- group: auth
  href: https://artifacts.apis.io/recta-build/authentication/recta-build-authentication.yml
  title: ''
  type: Authentication
  url: authentication/recta-build-authentication.yml
- group: auth
  href: https://artifacts.apis.io/recta-build/security/recta-build-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recta-build-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://recta.build/
- group: docs
  title: ''
  type: Documentation
  url: https://api.recta.build/guides
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RectaBuild
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/RectaBuild/recta
- group: start
  title: ''
  type: GettingStarted
  url: https://api.recta.build/preflight
- group: commercial
  title: ''
  type: Pricing
  url: https://api.recta.build/llms.txt#fee
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.recta.build/
created: '2026-12-23'
description: Recta is a preflight service for AI agents that move stablecoins between blockchains. Before a cross-chain transfer, an agent asks Recta whether a cheaper route exists at the same chain state than the one it would use anyway (Across, CCTP, Stargate, USDT0, LI.FI and others); Recta returns the cheapest route it can prove, the saving, and the transactions for the agent's own wallet to sign. Access is by EIP-191 request signatures or x402 payment rather than API keys, and Recta charges 5% of the saving it verifies on chain, nothing when there is none. It ships a REST API (OpenAPI 3.1), remote MCP servers, an A2A agent card, an llms.txt and open-source npm packages (@recta/client, @recta/mcp).
json_schemas:
- name: RECTA_COMMERCIAL_ECONOMIC_REQUEST_V1
  property_count: 13
  slug: recta-build-commercial-evaluation-request
jsonld:
- class_count: 1
  name: Recta Build Context
  property_count: 12
  slug: recta-build-context
layout: provider
mcp_servers:
- description: ''
  name: Recta MCP Server
  slug: mcp
- description: ''
  name: Preflight MCP server
  slug: preflight-mcp-server
modified: '2026-12-23'
name: Recta
nav: Providers
network: true
overview: 'Recta publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Golden Corridor API, Preflight API, Status API, and 2 more. Tagged areas include Company, Blockchain, Cross-Chain, Stablecoins, and Bridge.


  The Recta catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Recta''s developer surface includes changelog, API reference, authentication, documentation, getting-started guide, pricing, and 30 more developer resources.'
plans:
- name: Recta Plans Pricing
  plan_count: 2
  slug: recta-build-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 3
  name: Recta Rate Limits
  slug: recta-build-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Recta API Rules
  rule_count: 47
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 3
  slug: recta-build-rules
score:
  band: developing
  composite: 53.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 19.5
      score: 10.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.41
  coverage:
    artifact_dirs: 28
    catalog_earned: 74.2
    catalog_earned_first_party: 20.0
    catalog_gap: 40.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 35.6
    contract_quality: 65.7
    developer_ergonomics: 62.8
    discoverability: 81.7
    operational_transparency: 69.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Recta Authentication
  slug: recta-build-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Recta Domain Security
  slug: recta-build-domain-security
  summary_line: TLSv1.3 · DNSSEC
skill_count: 2
skills:
- name: recta-cross-chain-preflight
  slug: recta-cross-chain-preflight-SKILL
  url: https://artifacts.apis.io/recta-build/skills/recta-cross-chain-preflight-SKILL.md
- name: recta-metamask-agent-wallet
  slug: recta-metamask-agent-wallet-SKILL
  url: https://artifacts.apis.io/recta-build/skills/recta-metamask-agent-wallet-SKILL.md
slug: recta-build
tags:
- Company
- Blockchain
- Cross-Chain
- Stablecoins
- Bridge
- AI Agents
- MCP
- x402
- Payments
website: https://recta.build/
---
