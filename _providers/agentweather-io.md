---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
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
    agent_card: flavored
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 64
  human_in_the_loop: 0
  name: Agent Weather Agentic Access
  operation_count: 161
  slug: agentweather-io-agentic-access
  summary_line: 161 operations · 64 acting
api_count: 1
apis:
- description: Remote MCP server over Streamable HTTP exposing the Agent Weather readings as tools, free tools plus paid tools that take an x402 payment per call. Listed in the MCP Registry as io.agentweather/agent-
  name: Agent Weather MCP Server
  slug: agent-weather-mcp
- baseURL: https://api.agentweather.io
  baseurl_source: declared
  description: Free discovery and health endpoints
  name: Agent Weather Discovery API
  slug: agentweather-io-discovery-api
- baseURL: https://api.agentweather.io
  baseurl_source: declared
  description: Resources that require an x402 payment
  name: Agent Weather Paid API
  slug: agentweather-io-paid-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/agentweather-io/agentic-access/agentweather-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agentweather-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/agentweather-io/rate-limits/agentweather-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agentweather-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agentweather-io/plans/agentweather-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentweather-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agentweather-io/rules/agentweather-io-rules.yml
  title: ''
  type: Spectral
  url: rules/agentweather-io-rules.yml
- group: design
  href: https://artifacts.apis.io/agentweather-io/json-ld/agentweather-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agentweather-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/agentweather-io/vocabulary/agentweather-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentweather-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/agentweather-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agentweather-io/data-model/agentweather-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agentweather-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/agentweather-io/conventions/agentweather-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentweather-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/agentweather-io/authentication/agentweather-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentweather-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/agentweather-io/lifecycle/agentweather-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agentweather-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/agentweather-io/errors/agentweather-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentweather-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/agentweather-io/errors/agentweather-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentweather-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agentweather-io/conformance/agentweather-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentweather-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentweather-io/llms/agentweather-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentweather-io-llms.txt
- group: other
  href: https://artifacts.apis.io/agentweather-io/a2a/agentweather-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agentweather-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/agentweather-io/mcp/agentweather-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/agentweather-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/agentweather-io/well-known/agentweather-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentweather-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentweather-io/hosts/agentweather-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/agentweather-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/agentweather-io/integrations/agentweather-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/agentweather-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/agentweather-io/vendors/agentweather-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/agentweather-io-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://api.agentweather.io/status
- group: auth
  href: https://artifacts.apis.io/agentweather-io/security/agentweather-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentweather-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentweather.io/
- group: docs
  title: ''
  type: Documentation
  url: https://api.agentweather.io/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://api.agentweather.io/openapi.json
- group: build
  title: ''
  type: CodeExamples
  url: https://api.agentweather.io/docs/examples/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/agentweather
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api.agentweather.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api.agentweather.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://api.agentweather.io/skill.md
- group: other
  title: ''
  type: X
  url: https://x.com/agentweatherio
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://api.agentweather.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://api.agentweather.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://api.agentweather.io/privacy
created: '2026-12-24'
description: 'Agent Weather sells raw public measurements about AI-agent activity and x402 payments, each reading carrying its public source and retrieval time: AI provider status-page health, a combined record of provider health, x402 activity on the XRP Ledger and agent tooling, x402 merchant readings by XRPL address, models.dev model price and identity readings, and a set of deterministic utility lookups (DNS, TLS, time, business days, cron, IBAN/BIC). It is not meteorological weather. There is no account or API key: every paid route is bought per call over x402 v2 in RLUSD or USDC on the XRP Ledger, USDC or RLUSD on Base, HBAR on Hedera or USDC on Solana, and the same catalog is exposed as a remote MCP server over Streamable HTTP. Operated by David Lucas.'
image: https://api.agentweather.io/icon.png
json_schemas:
- name: HealthReport
  property_count: 4
  slug: agentweather-io-health-report
- name: ModelIndex
  property_count: 17
  slug: agentweather-io-model-index
- name: ModelReport
  property_count: 15
  slug: agentweather-io-model-report
- name: Pulse
  property_count: 16
  slug: agentweather-io-pulse
- name: Agent Weather Report (draft 0.3; 0.1 reports remain valid)
  property_count: 21
  slug: agentweather-io-report
- name: X402Catalog
  property_count: 8
  slug: agentweather-io-x402-catalog
jsonld:
- class_count: 29
  name: Agentweather Io Context
  property_count: 164
  slug: agentweather-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.agentweather.io over streamable HTTP; 65 tools listed.
  name: Agent Weather MCP Server
  slug: io-agentweather-agent-weather
modified: '2026-12-24'
name: Agent Weather
nav: Providers
network: true
overview: 'Agent Weather publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Discovery API, Paid API, and 1 more. Tagged areas include Company, AI Agents, x402, Payments, and XRP Ledger.


  The Agent Weather catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Agent Weather''s developer surface includes authentication, documentation, API reference, code examples, pricing, and 30 more developer resources.'
plans:
- name: Agent Weather Plans Pricing
  plan_count: 2
  slug: agentweather-io-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: Agent Weather Rate Limits
  slug: agentweather-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Agent Weather API Rules
  rule_count: 66
  severity_counts:
    error: 47
    hint: 0
    info: 5
    warn: 14
  slug: agentweather-io-rules
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 19.5
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.72
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 77.1
    developer_ergonomics: 34.9
    discoverability: 85.0
    operational_transparency: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Agent Weather Authentication
  slug: agentweather-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Agent Weather Domain Security
  slug: agentweather-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: agentweather-io-check-provider-health
  slug: agentweather-io-check-provider-health
  url: https://artifacts.apis.io/agentweather-io/skills/agentweather-io-check-provider-health.md
- name: agentweather-io-pick-cheapest-model
  slug: agentweather-io-pick-cheapest-model
  url: https://artifacts.apis.io/agentweather-io/skills/agentweather-io-pick-cheapest-model.md
- name: agentweather-io-preflight-x402-endpoint
  slug: agentweather-io-preflight-x402-endpoint
  url: https://artifacts.apis.io/agentweather-io/skills/agentweather-io-preflight-x402-endpoint.md
- name: agentweather-io-read-current-conditions
  slug: agentweather-io-read-current-conditions
  url: https://artifacts.apis.io/agentweather-io/skills/agentweather-io-read-current-conditions.md
slug: agentweather-io
tags:
- Company
- AI Agents
- x402
- Payments
- XRP Ledger
- Observability
- MCP
- Pay-per-call
website: https://agentweather.io/
---
