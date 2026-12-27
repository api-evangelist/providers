---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Fintel Discovery Agentic Access
  operation_count: 5
  slug: fin-discovery-com-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 2
apis:
- baseURL: https://ai.fin-discovery.com
  baseurl_source: declared
  description: The Call Tool API from Fintel Discovery — 1 operation(s) for call tool.
  name: Fintel Discovery Call Tool API
  slug: fin-discovery-com-call-tool-api
- baseURL: https://ai.fin-discovery.com
  baseurl_source: declared
  description: The FastAPI API from Fintel Discovery — 1 operation(s) for fastapi.
  name: Fintel Discovery Fast API
  slug: fin-discovery-com-fastapi-api
- baseURL: https://ai.fin-discovery.com
  baseurl_source: declared
  description: The GetAToken API from Fintel Discovery — 1 operation(s) for getatoken.
  name: Fintel Discovery Get A Token API
  slug: fin-discovery-com-getatoken-api
- baseURL: https://ai.fin-discovery.com
  baseurl_source: declared
  description: The Login API from Fintel Discovery — 1 operation(s) for login.
  name: Fintel Discovery Login API
  slug: fin-discovery-com-login-api
- baseURL: https://ai.fin-discovery.com
  baseurl_source: declared
  description: The Tool Endpoint API from Fintel Discovery — 1 operation(s) for tool endpoint.
  name: Fintel Discovery Tool Endpoint API
  slug: fin-discovery-com-tool-endpoint-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/fin-discovery-com/capabilities/fin-discovery-com-capability-edges.yml
  title: Fintel Discovery Business Capability Map
  type: CapabilityMap
  url: capabilities/fin-discovery-com-capability-edges.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://ai.fin-discovery.com/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://mcp.fin-discovery.com/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://fin-discovery.com/mcp
- group: agent
  href: https://artifacts.apis.io/fin-discovery-com/agentic-access/fin-discovery-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fin-discovery-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/fin-discovery-com/rules/fin-discovery-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fin-discovery-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fin-discovery-com/json-ld/fin-discovery-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fin-discovery-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/fin-discovery-com/vocabulary/fin-discovery-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fin-discovery-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fin-discovery-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fin-discovery-com/data-model/fin-discovery-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fin-discovery-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/fin-discovery-com/changelog/fin-discovery-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fin-discovery-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/fin-discovery-com/conventions/fin-discovery-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fin-discovery-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/fin-discovery-com/authentication/fin-discovery-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fin-discovery-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/fin-discovery-com/lifecycle/fin-discovery-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fin-discovery-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fin-discovery-com/errors/fin-discovery-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fin-discovery-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fin-discovery-com/conformance/fin-discovery-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fin-discovery-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/fin-discovery-com/hosts/fin-discovery-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fin-discovery-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/fin-discovery-com/security/fin-discovery-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fin-discovery-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fin-discovery.com/
- group: docs
  title: ''
  type: Documentation
  url: https://fin-discovery.com/docs/api.html
- group: docs
  title: ''
  type: APIReference
  url: https://fin-discovery.com/docs/api.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fin-discovery.com/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fin-discovery.com/terms.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nikolayds
- group: other
  title: ''
  type: Chat
  url: https://discord.gg/QMfBWaKn
created: '2026-11-07'
description: Fintel Discovery is a Model Context Protocol (MCP) server that gives AI assistants real-time access to public financial regulatory data, aggregating FINRA BrokerCheck, SEC IAPD, SEC EDGAR 13F filings, market data, FRED macroeconomic series, Bloomberg OpenFIGI identifiers, the GLEIF LEI registry, and advisor benchmarks behind a single streamable HTTP endpoint at ai.fin-discovery.com/mcp, with no API keys or OAuth required. Built for AI developers, fintech engineers, and financial services teams doing advisor research, compliance verification, and due diligence from inside Claude, ChatGPT, Copilot, Cline, and LangChain.
jsonld:
- class_count: 2
  name: Fin Discovery Com Context
  property_count: 6
  slug: fin-discovery-com-context
layout: provider
mcp_servers:
- description: ''
  name: Fintel Discovery MCP Server
  slug: mcp
- description: ''
  name: Fintel Discovery MCP Server
  slug: mcp-2
- description: ''
  name: Fintel Discovery MCP Server
  slug: mcp-3
modified: '2026-11-07'
name: Fintel Discovery
nav: Providers
network: true
overview: 'Fintel Discovery publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Call Tool API, Fast API, Get A Token API, and 2 more. Tagged areas include Financial Services, Regulatory Data, Broker Check, SEC EDGAR, and Market Data.


  The Fintel Discovery catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fintel Discovery''s developer surface includes changelog, authentication, documentation, API reference, and 21 more developer resources.'
plans:
- name: Fintel Discovery Plans Pricing
  plan_count: 0
  slug: fin-discovery-com-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Fintel Discovery Rate Limits
  slug: fin-discovery-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Fintel Discovery API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: fin-discovery-com-rules
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 20.6
      score: 24.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.69
  coverage:
    artifact_dirs: 26
    catalog_earned: 45.8
    catalog_earned_first_party: 0.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 53.2
    developer_ergonomics: 29.7
    discoverability: 65.0
    operational_transparency: 19.0
  previous_composite: 35.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Fintel Discovery Authentication
  slug: fin-discovery-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Fintel Discovery Domain Security
  slug: fin-discovery-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: fin-discovery-com-untagged-resource-call
  slug: fin-discovery-com-untagged-resource-call
  url: https://artifacts.apis.io/fin-discovery-com/skills/fin-discovery-com-untagged-resource-call.md
slug: fin-discovery-com
tags:
- Financial Services
- Regulatory Data
- Broker Check
- SEC EDGAR
- Market Data
- MCP Server
- AI Agents
- Compliance
website: https://fin-discovery.com/
---
