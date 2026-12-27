---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.primevault.com
  baseurl_source: declared
  description: The PrimeVault External REST API lets an API user manage vaults, blockchain contacts, bank accounts and sub-orgs, list supported assets and chains, request and execute ramp, FX and trade quotes, creat
  name: PrimeVault External API
  slug: primevault-external-api
artifact_total: 19
asyncapis:
- description: ''
  name: Primevault Webhooks
  slug: primevault-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/primevault/rate-limits/primevault-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/primevault-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/primevault/rules/primevault-rules.yml
  title: ''
  type: Spectral
  url: rules/primevault-rules.yml
- group: design
  href: https://artifacts.apis.io/primevault/json-ld/primevault-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/primevault-context.jsonld
- group: design
  href: https://artifacts.apis.io/primevault/vocabulary/primevault-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/primevault-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/primevault/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/primevault/asyncapi/primevault-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/primevault-webhooks.yml
- group: design
  href: https://artifacts.apis.io/primevault/data-model/primevault-data-model.yml
  title: ''
  type: DataModel
  url: data-model/primevault-data-model.yml
- group: design
  href: https://artifacts.apis.io/primevault/conventions/primevault-conventions.yml
  title: ''
  type: Conventions
  url: conventions/primevault-conventions.yml
- group: start
  href: https://artifacts.apis.io/primevault/sandbox/primevault-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/primevault-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.primevault.com/security/
- group: auth
  href: https://artifacts.apis.io/primevault/security/primevault-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/primevault-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/primevault/authentication/primevault-authentication.yml
  title: ''
  type: Authentication
  url: authentication/primevault-authentication.yml
- group: design
  href: https://artifacts.apis.io/primevault/lifecycle/primevault-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/primevault-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/primevault/errors/primevault-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/primevault-error-codes.yml
- group: design
  href: https://artifacts.apis.io/primevault/conformance/primevault-conformance.yml
  title: ''
  type: Conformance
  url: conformance/primevault-conformance.yml
- group: agent
  href: https://artifacts.apis.io/primevault/llms/primevault-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/primevault-llms.txt
- group: agent
  href: https://artifacts.apis.io/primevault/llms/primevault-help-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/primevault-help-llms.txt
- group: other
  href: https://artifacts.apis.io/primevault/a2a/primevault-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/primevault-a2a.yml
- group: build
  href: https://artifacts.apis.io/primevault/mcp/primevault-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/primevault-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/primevault/mcp/primevault-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/primevault-mcp.yml
- group: agent
  href: https://artifacts.apis.io/primevault/well-known/primevault-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/primevault-well-known.yml
- group: other
  href: https://artifacts.apis.io/primevault/hosts/primevault-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/primevault-hosts.yml
- group: build
  href: https://artifacts.apis.io/primevault/integrations/primevault-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/primevault-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/primevault/vendors/primevault-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/primevault-vendors.yml
- group: build
  href: https://artifacts.apis.io/primevault/packages/primevault-packages.yml
  title: ''
  type: SDKs
  url: packages/primevault-packages.yml
- group: build
  href: https://artifacts.apis.io/primevault/packages/primevault-packages.yml
  title: ''
  type: Packages
  url: packages/primevault-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://help.primevault.com/webhooks
- group: operate
  title: ''
  type: StatusPage
  url: https://status.primevault.com/
- group: auth
  title: ''
  type: Security
  url: https://www.primevault.com/security
- group: auth
  href: https://artifacts.apis.io/primevault/security/primevault-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/primevault-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.primevault.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.primevault.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.primevault.com/api-basics/api-fundamentals
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.primevault.com/api-user-setup/setting-up-api-user
- group: operate
  title: ''
  type: Support
  url: https://help.primevault.com/help-centre
- group: company
  title: ''
  type: Blog
  url: https://www.primevault.com/blog/
- group: start
  title: ''
  type: Login
  url: https://app.primevault.com/
created: '2026-12-23'
description: PrimeVault is a stablecoin-native global money movement platform that helps fintechs, payment service providers and global corporations collect, hold, convert and move money across borders in local currencies, stablecoins and digital assets, with MPC and hardware-enclave key custody, a policy engine and approval workflows built into every transaction. Its External REST API at api.primevault.com exposes vaults, blockchain contacts, bank accounts, assets and chains, sub-orgs, approvals, transactions, ramps, FX and trade quotes, authenticated with an API-user key and a request-bound ES256 bearer token.
image: https://www.primevault.com/og-image.jpg
json_schemas:
- name: GetApiExternalBankAccountsBankaccountidResponse
  property_count: 16
  slug: primevault-get-api-external-bank-accounts-bankaccountid-response
- name: GetApiExternalContactsContactidResponse
  property_count: 16
  slug: primevault-get-api-external-contacts-contactid-response
- name: GetApiExternalTransactionsTransactionidResponse
  property_count: 23
  slug: primevault-get-api-external-transactions-transactionid-response
- name: PostApiExternalContactsResponse2
  property_count: 16
  slug: primevault-post-api-external-contacts-response2
- name: PostApiExternalTransactionsReplaceTransactionResponse2
  property_count: 18
  slug: primevault-post-api-external-transactions-replace-transaction-response2
- name: PostApiExternalTransactionsResponse2
  property_count: 16
  slug: primevault-post-api-external-transactions-response2
jsonld:
- class_count: 51
  name: Primevault Context
  property_count: 72
  slug: primevault-context
layout: provider
mcp_servers:
- description: PrimeVault's documentation site (Mintlify-hosted on docs.primevault.com) serves a remote MCP server for searching and reading the PrimeVault documentation. It is a docs-retrieval server, not an MCP su
  name: PrimeVault documentation MCP server
  slug: primevault-documentation-mcp-server
modified: '2026-12-23'
name: PrimeVault
nav: Providers
network: true
overview: 'PrimeVault is listed with 1 API on the [APIs.io](https://apis.io/) network: External API. Tagged areas include Company, Payments, Stablecoins, Cross-Border Payments, and Digital Asset Custody.


  The PrimeVault catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  PrimeVault''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 30 more developer resources.'
plans:
- name: PrimeVault Plans Pricing
  plan_count: 0
  slug: primevault-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 1
  name: PrimeVault Rate Limits
  slug: primevault-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: PrimeVault API Rules
  rule_count: 47
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 2
  slug: primevault-rules
score:
  band: developing
  composite: 43.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 19.5
      score: 20.7
      weight: 0.15
    base: 42.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.14
  coverage:
    artifact_dirs: 27
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 62.2
    discoverability: 75.0
    operational_transparency: 50.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PrimeVault Authentication
  slug: primevault-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PrimeVault Domain Security
  slug: primevault-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: PrimeVault Trust Center
  slug: primevault-trust-center
  summary_line: SOC 2 Type II, ISO 27001
skill_count: 3
skills:
- name: primevault-create-vault-and-fund
  slug: primevault-create-vault-and-fund
  url: https://artifacts.apis.io/primevault/skills/primevault-create-vault-and-fund.md
- name: primevault-quote-and-execute
  slug: primevault-quote-and-execute
  url: https://artifacts.apis.io/primevault/skills/primevault-quote-and-execute.md
- name: primevault-send-onchain-transfer
  slug: primevault-send-onchain-transfer
  url: https://artifacts.apis.io/primevault/skills/primevault-send-onchain-transfer.md
slug: primevault
tags:
- Company
- Payments
- Stablecoins
- Cross-Border Payments
- Digital Asset Custody
- Treasury
- Cryptocurrency
- Fintech
website: https://www.primevault.com
---
