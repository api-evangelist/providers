---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: partial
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 1
  name: KeepBal Agentic Access
  operation_count: 47
  slug: keepbal-com-agentic-access
  summary_line: 47 operations · 18 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://keepbal.com
  baseurl_source: declared
  description: Wallet balance and usage.
  name: KeepBal Account API
  slug: keepbal-com-account-api
- baseURL: https://keepbal.com
  baseurl_source: declared
  description: Unauthenticated metadata.
  name: KeepBal Discovery API
  slug: keepbal-com-discovery-api
- baseURL: https://keepbal.com
  baseurl_source: declared
  description: OpenAI-compatible inference (`/v1`). Billed per token from the KeepBal catalog.
  name: KeepBal Models API
  slug: keepbal-com-models-api
- baseURL: https://keepbal.com
  baseurl_source: declared
  description: Tool discovery, input/pricing metadata, runs, and run history.
  name: KeepBal Operations API
  slug: keepbal-com-operations-api
- baseURL: https://keepbal.com
  baseurl_source: declared
  description: Pay-per-request surface (`/apis/v2`). Not implemented yet.
  name: KeepBal Pay Per Request API
  slug: keepbal-com-pay-per-request-api
- baseURL: https://keepbal.com
  baseurl_source: declared
  description: Tool / data APIs (`/apis/v1`). Billed per successful call.
  name: KeepBal Tools API
  slug: keepbal-com-tools-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/keepbal-com/capabilities/keepbal-com-capability-edges.yml
  title: KeepBal Business Capability Map
  type: CapabilityMap
  url: capabilities/keepbal-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/keepbal-com/agentic-access/keepbal-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/keepbal-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/keepbal-com/rate-limits/keepbal-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/keepbal-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/keepbal-com/rules/keepbal-com-rules.yml
  title: ''
  type: Spectral
  url: rules/keepbal-com-rules.yml
- group: design
  href: https://artifacts.apis.io/keepbal-com/json-ld/keepbal-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/keepbal-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/keepbal-com/vocabulary/keepbal-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/keepbal-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/keepbal-com/data-model/keepbal-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/keepbal-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/keepbal-com/changelog/keepbal-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/keepbal-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/keepbal-com/conventions/keepbal-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/keepbal-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/keepbal-com/security/keepbal-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/keepbal-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/keepbal-com/authentication/keepbal-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/keepbal-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/keepbal-com/errors/keepbal-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/keepbal-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/keepbal-com/conformance/keepbal-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/keepbal-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/keepbal-com/llms/keepbal-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/keepbal-com-llms.txt
- group: other
  href: https://artifacts.apis.io/keepbal-com/a2a/keepbal-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/keepbal-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/keepbal-com/mcp/keepbal-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/keepbal-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/keepbal-com/well-known/keepbal-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/keepbal-com-security.txt
- group: agent
  href: https://artifacts.apis.io/keepbal-com/well-known/keepbal-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/keepbal-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/keepbal-com/hosts/keepbal-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/keepbal-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/keepbal-com/vendors/keepbal-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/keepbal-com-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://keepbal.com/console
- group: company
  title: ''
  type: Newsroom
  url: https://keepbal.com/tools/akta/news
- group: start
  title: ''
  type: GettingStarted
  url: https://keepbal.com/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://keepbal.com/changelog
- group: auth
  href: https://artifacts.apis.io/keepbal-com/security/keepbal-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/keepbal-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/keepbal-com/security/keepbal-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keepbal-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://keepbal.com/
- group: docs
  title: ''
  type: Documentation
  url: https://keepbal.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://keepbal.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://keepbal.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://keepbal.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://keepbal.com/sign-up
- group: other
  title: ''
  type: SignIn
  url: https://keepbal.com/sign-in
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://keepbal.com/.well-known/skills/index.json
created: '2026-11-13'
description: KeepBal provides an API gateway that lets developers search for tools, check pricing, and run them using a single API key and prepaid wallet. Users can create accounts, fund wallets, and manage keys via a console, while the platform offers usage monitoring and cost review. It aims to simplify integration of diverse agent tools and models into applications.
image: https://keepbal.com/og.png
json_schemas:
- name: Balance
  property_count: 5
  slug: keepbal-com-balance
- name: CatalogModel
  property_count: 6
  slug: keepbal-com-catalog-model
- name: JsonRpcResponse
  property_count: 0
  slug: keepbal-com-json-rpc-response
- name: SpendCap
  property_count: 0
  slug: keepbal-com-spend-cap
- name: ToolInput
  property_count: 4
  slug: keepbal-com-tool-input
- name: Usage
  property_count: 6
  slug: keepbal-com-usage
jsonld:
- class_count: 7
  name: Keepbal Com Context
  property_count: 23
  slug: keepbal-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at keepbal.com requiring an API key.
  name: KeepBal MCP Server
  slug: keepbal-com-mcp-yml
modified: '2026-11-13'
name: KeepBal
nav: Providers
network: true
overview: 'KeepBal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Discovery API, Models API, and 3 more. Tagged areas include Company, API Gateway, Tool Integration, Prepaid Wallet, and Developer Platform.


  The KeepBal catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  KeepBal''s developer surface includes changelog, authentication, sandbox, getting-started guide, API reference, documentation, pricing, and 27 more developer resources.'
random_paper: 8
rate_limits:
- limit_count: 1
  name: KeepBal Rate Limits
  slug: keepbal-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: KeepBal API Rules
  rule_count: 53
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 3
  slug: keepbal-com-rules
score:
  band: developing
  composite: 52.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 19.5
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.28
  coverage:
    artifact_dirs: 25
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 67.3
    developer_ergonomics: 52.8
    discoverability: 86.7
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/keepbal-com/keepbal-com-2026-12-08T222555.png
security:
- kind: authentication
  name: KeepBal Authentication
  slug: keepbal-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: KeepBal Domain Security
  slug: keepbal-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: KeepBal Vulnerability Disclosure
  slug: keepbal-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: keepbal-com
tags:
- Company
- API Gateway
- Tool Integration
- Prepaid Wallet
- Developer Platform
website: https://keepbal.com/
---
