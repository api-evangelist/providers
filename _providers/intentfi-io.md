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
  - scopes
  - rate-limits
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
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 56
  human_in_the_loop: 7
  name: IntentFi Agentic Access
  operation_count: 116
  slug: intentfi-io-agentic-access
  summary_line: 116 operations · 56 acting · 7 human-in-the-loop
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server exposing IntentFi task, market, holdings and account tools with strict input schemas, an MCP Apps task UI resource and the agent skill as a resource; OAuth sign-in, k
  name: IntentFi MCP Server
  slug: intentfi-mcp-server
- baseURL: https://rest.intentfi.io
  baseurl_source: declared
  description: 'Keyless routes: this document, OAuth metadata, enrollment, typed handoff and the waitlist.'
  name: IntentFi Access API
  slug: intentfi-io-access-api
- baseURL: https://rest.intentfi.io
  baseurl_source: declared
  description: Operations that change something, or may be charged to the fee balance.
  name: IntentFi Changes API
  slug: intentfi-io-changes-api
- baseURL: https://rest.intentfi.io
  baseurl_source: declared
  description: Operations that change nothing.
  name: IntentFi Reads API
  slug: intentfi-io-reads-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/intentfi-io/agentic-access/intentfi-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/intentfi-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/intentfi-io/rate-limits/intentfi-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/intentfi-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/intentfi-io/plans/intentfi-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/intentfi-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/intentfi-io/rules/intentfi-io-rules.yml
  title: ''
  type: Spectral
  url: rules/intentfi-io-rules.yml
- group: design
  href: https://artifacts.apis.io/intentfi-io/json-ld/intentfi-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/intentfi-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/intentfi-io/vocabulary/intentfi-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/intentfi-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/intentfi-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/intentfi-io/data-model/intentfi-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/intentfi-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/intentfi-io/cli/intentfi-io-cli.yml
  title: ''
  type: CLI
  url: cli/intentfi-io-cli.yml
- group: design
  href: https://artifacts.apis.io/intentfi-io/conventions/intentfi-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/intentfi-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/intentfi-io/conventions/intentfi-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/intentfi-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://intentfi.io/risk#security
- group: design
  href: https://artifacts.apis.io/intentfi-io/errors/intentfi-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/intentfi-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/intentfi-io/conformance/intentfi-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/intentfi-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/intentfi-io/llms/intentfi-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/intentfi-io-llms.txt
- group: build
  href: https://artifacts.apis.io/intentfi-io/mcp/intentfi-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/intentfi-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/intentfi-io/well-known/intentfi-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/intentfi-io-security.txt
- group: auth
  href: https://artifacts.apis.io/intentfi-io/well-known/intentfi-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/intentfi-io-app-security.txt
- group: agent
  href: https://artifacts.apis.io/intentfi-io/well-known/intentfi-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/intentfi-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/intentfi-io/hosts/intentfi-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/intentfi-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/intentfi-io/integrations/intentfi-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/intentfi-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/intentfi-io/vendors/intentfi-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/intentfi-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/intentfi-io/packages/intentfi-io-packages.yml
  title: ''
  type: SDKs
  url: packages/intentfi-io-packages.yml
- group: build
  href: https://artifacts.apis.io/intentfi-io/packages/intentfi-io-packages.yml
  title: ''
  type: Packages
  url: packages/intentfi-io-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.intentfi.io/
- group: docs
  title: ''
  type: APIReference
  url: https://rest.intentfi.io/v0
- group: auth
  href: https://artifacts.apis.io/intentfi-io/scopes/intentfi-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/intentfi-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/intentfi-io/authentication/intentfi-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/intentfi-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/intentfi-io/security/intentfi-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/intentfi-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/intentfi-io/security/intentfi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intentfi-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://intentfi.io/
- group: docs
  title: ''
  type: Documentation
  url: https://intentfi.io/guides/actions.html
- group: start
  title: ''
  type: GettingStarted
  url: https://intentfi.io/guides/clients.html
- group: commercial
  title: ''
  type: Pricing
  url: https://intentfi.io/guides/fees.html
- group: start
  title: ''
  type: Login
  url: https://app.intentfi.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://intentfi.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://intentfi.io/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://intentfi.io/privacy
created: '2026-12-25'
description: 'IntentFi is an agentic DeFi gateway: a user or agent says an on-chain task in one sentence (swap, bridge, send, lend, borrow, repay, claim, limit orders, repeating tasks) and IntentFi plans it across protocols such as Aave, Morpho, Euler, Fluid, Pendle, Uniswap and LI.FI on Base, Arbitrum, Optimism, Polygon and Ethereum, simulates the exact transaction before any signature and proves the result on chain. It exposes the same operations over a REST API with an OpenAPI 3.1 document and a remote MCP server with OAuth, keyless enrollment and x402 pay-per-call access. Currently in private preview.'
image: https://intentfi.io/brand/og.png
json_schemas:
- name: read.fees.output
  property_count: 16
  slug: intentfi-io-read-fees-output
- name: read.holdings.output
  property_count: 5
  slug: intentfi-io-read-holdings-output
- name: read.keys.output
  property_count: 8
  slug: intentfi-io-read-keys-output
- name: read.loanRoom.output
  property_count: 0
  slug: intentfi-io-read-loan-room-output
- name: read.orders.output
  property_count: 3
  slug: intentfi-io-read-orders-output
- name: task.history.output
  property_count: 7
  slug: intentfi-io-task-history-output
jsonld:
- class_count: 120
  name: Intentfi Io Context
  property_count: 153
  slug: intentfi-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.intentfi.io over streamable HTTP requiring OAuth; 23 tools listed.
  name: IntentFi MCP server
  slug: intentfi-mcp-server
modified: '2026-12-25'
name: IntentFi
nav: Providers
network: true
overview: 'IntentFi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Access API, Changes API, Reads API, and 1 more. Tagged areas include Company, DeFi, Cryptocurrency, Blockchain, and MCP.


  The IntentFi catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  IntentFi''s developer surface includes CLI, API reference, authentication, documentation, getting-started guide, pricing, and 32 more developer resources.'
plans:
- name: IntentFi Plans Pricing
  plan_count: 1
  slug: intentfi-io-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: IntentFi Rate Limits
  slug: intentfi-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: IntentFi API Rules
  rule_count: 52
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 4
  slug: intentfi-io-rules
scopes:
- name: IntentFi Scopes
  scope_count: 2
  slug: intentfi-io-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 61.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.41
      facet: regulatory
      mean: 19.5
      score: 42.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.44
  coverage:
    artifact_dirs: 26
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 75.3
    developer_ergonomics: 72.1
    discoverability: 85.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 42.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: IntentFi Authentication
  slug: intentfi-io-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: IntentFi Domain Security
  slug: intentfi-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: IntentFi Vulnerability Disclosure
  slug: intentfi-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: intentfi
  slug: intentfi-io-intentfi
  url: https://artifacts.apis.io/intentfi-io/skills/intentfi-io-intentfi.md
- name: intentfi-read-markets
  slug: intentfi-io-read-markets
  url: https://artifacts.apis.io/intentfi-io/skills/intentfi-io-read-markets.md
- name: intentfi-run-a-task
  slug: intentfi-io-run-a-task
  url: https://artifacts.apis.io/intentfi-io/skills/intentfi-io-run-a-task.md
slug: intentfi-io
tags:
- Company
- DeFi
- Cryptocurrency
- Blockchain
- MCP
- Agents
- x402
- Payments
- Lending
- Swap
website: https://intentfi.io/
---
