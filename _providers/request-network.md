---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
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
    event_surface_described: verified
    idempotency: verified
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 62
  human_in_the_loop: 8
  name: Request Network Agentic Access
  operation_count: 115
  slug: request-network-agentic-access
  summary_line: 115 operations · 62 acting · 8 human-in-the-loop
api_count: 3
apis:
- description: Public remote MCP server (no authentication) advertised at docs.request.network/.well-known/mcp.json that searches and reads the Request Network documentation and accepts documentation feedback.
  name: Request Network Docs MCP Server
  slug: request-network-docs-mcp
- baseURL: https://api.request.network
  baseurl_source: declared
  description: The Client IDs API from Request Network, for client ids.
  name: Request Network Client IDs API
  slug: request-network-client-ids-api
- baseURL: https://api.request.network
  baseurl_source: declared
  description: The Currencies API from Request Network, for currencies.
  name: Request Network Currencies API
  slug: request-network-currencies-api
- baseURL: https://api.request.network
  baseurl_source: declared
  description: The Pay API from Request Network, for pay.
  name: Request Network Pay API
  slug: request-network-pay-api
- baseURL: https://api.request.network
  baseurl_source: declared
  description: The Payer API from Request Network, for payer.
  name: Request Network Payer API
  slug: request-network-payer-api
- baseURL: https://api.request.network
  baseurl_source: declared
  description: The Request API from Request Network, for request.
  name: Request Network Request API
  slug: request-network-request-api
- baseURL: https://api.request.network
  baseurl_source: declared
  description: Client ID management (V2)
  name: Request Network V2/Client IDs API
  slug: request-network-v2-client-ids-api
- baseURL: https://api.request.network
  baseurl_source: declared
  description: Currency operations (V2)
  name: Request Network V2/Currencies API
  slug: request-network-v2-currencies-api
- baseURL: https://api.request.network
  baseurl_source: declared
  description: The V2/Health API from Request Network, for v2/health.
  name: Request Network V2/Health API
  slug: request-network-v2-health-api
- baseURL: https://api.request.network
  baseurl_source: declared
  description: The V2/KYT Accounts API from Request Network, for v2/kyt accounts.
  name: Request Network V2/KYT Accounts API
  slug: request-network-v2-kyt-accounts-api
- baseURL: https://api.request.network
  baseurl_source: declared
  description: The V2/OrchestratorAccess API from Request Network, for v2/orchestratoraccess.
  name: Request Network V2/Orchestrator Access API
  slug: request-network-v2-orchestratoraccess-api
- baseURL: https://api.request.network
  baseurl_source: declared
  description: Payee destination management (V2)
  name: Request Network V2/Payee Destination API
  slug: request-network-v2-payee-destination-api
- baseURL: https://api.request.network
  baseurl_source: declared
  description: Crypto-to-fiat payer management operations (V2)
  name: Request Network V2/Payer API
  slug: request-network-v2-payer-api
- baseURL: https://api.request.network
  baseurl_source: declared
  description: Payment search and management operations (V2)
  name: Request Network V2/Payments API
  slug: request-network-v2-payments-api
- baseURL: https://api.request.network
  baseurl_source: declared
  description: Pay a request without creating one first (V2)
  name: Request Network V2/Payouts API
  slug: request-network-v2-payouts-api
- baseURL: https://api.request.network
  baseurl_source: declared
  description: The V2/RelayerWebhook API from Request Network, for v2/relayerwebhook.
  name: Request Network V2/Relayer Webhook API
  slug: request-network-v2-relayerwebhook-api
- baseURL: https://api.request.network
  baseurl_source: declared
  description: Core payment request operations (V2)
  name: Request Network V2/Request API
  slug: request-network-v2-request-api
- baseURL: https://api.request.network
  baseurl_source: declared
  description: Secure payment operations with token-based access (V2)
  name: Request Network V2/Secure Payment API
  slug: request-network-v2-secure-payment-api
- baseURL: https://api.request.network
  baseurl_source: declared
  description: The V2/V2/Client ID Link Intents API from Request Network, for v2/v2/client id link intents.
  name: Request Network V2/V2/Client ID Link Intents API
  slug: request-network-v2-v2-client-id-link-intents-api
- baseURL: https://api.request.network
  baseurl_source: declared
  description: The V2/V2/Client IDs API from Request Network, for v2/v2/client ids.
  name: Request Network V2/V2/Client IDs API
  slug: request-network-v2-v2-client-ids-api
- baseURL: https://api.request.network
  baseurl_source: declared
  description: The V2/V2/Currencies API from Request Network, for v2/v2/currencies.
  name: Request Network V2/V2/Currencies API
  slug: request-network-v2-v2-currencies-api
- baseURL: https://api.request.network
  baseurl_source: declared
  description: The V2/V2/Dashboard API from Request Network, for v2/v2/dashboard.
  name: Request Network V2/V2/Dashboard API
  slug: request-network-v2-v2-dashboard-api
- baseURL: https://api.request.network
  baseurl_source: declared
  description: The V2/V2/Orchestrator API from Request Network, for v2/v2/orchestrator.
  name: Request Network V2/V2/Orchestrator API
  slug: request-network-v2-v2-orchestrator-api
- baseURL: https://api.request.network
  baseurl_source: declared
  description: The V2/V2/Request API from Request Network, for v2/v2/request.
  name: Request Network V2/V2/Request API
  slug: request-network-v2-v2-request-api
- baseURL: https://api.request.network
  baseurl_source: declared
  description: The V2/V2/Secure Payment API from Request Network, for v2/v2/secure payment.
  name: Request Network V2/V2/Secure Payment API
  slug: request-network-v2-v2-secure-payment-api
- baseURL: https://api.request.network
  baseurl_source: declared
  description: The V2/V2/Transaction History API from Request Network, for v2/v2/transaction history.
  name: Request Network V2/V2/Transaction History API
  slug: request-network-v2-v2-transaction-history-api
artifact_total: 38
asyncapis:
- description: ''
  name: Request Network Webhooks
  slug: request-network-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/request-network/agentic-access/request-network-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/request-network-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/request-network/rate-limits/request-network-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/request-network-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/request-network/plans/request-network-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/request-network-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/request-network/rules/request-network-rules.yml
  title: ''
  type: Spectral
  url: rules/request-network-rules.yml
- group: design
  href: https://artifacts.apis.io/request-network/vocabulary/request-network-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/request-network-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/request-network/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/request-network/asyncapi/request-network-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/request-network-webhooks.yml
- group: design
  href: https://artifacts.apis.io/request-network/conventions/request-network-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/request-network-conventions.yml
- group: design
  href: https://artifacts.apis.io/request-network/conventions/request-network-conventions.yml
  title: ''
  type: Conventions
  url: conventions/request-network-conventions.yml
- group: start
  href: https://artifacts.apis.io/request-network/sandbox/request-network-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/request-network-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/request-network/authentication/request-network-authentication.yml
  title: ''
  type: Authentication
  url: authentication/request-network-authentication.yml
- group: operate
  href: https://artifacts.apis.io/request-network/lifecycle/request-network-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/request-network-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/request-network/lifecycle/request-network-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/request-network-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/request-network/errors/request-network-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/request-network-problem-types.yml
- group: design
  href: https://artifacts.apis.io/request-network/conformance/request-network-conformance.yml
  title: ''
  type: Conformance
  url: conformance/request-network-conformance.yml
- group: agent
  href: https://artifacts.apis.io/request-network/llms/request-network-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/request-network-llms.txt
- group: other
  href: https://artifacts.apis.io/request-network/a2a/request-network-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/request-network-a2a.yml
- group: build
  href: https://artifacts.apis.io/request-network/mcp/request-network-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/request-network-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/request-network/mcp/request-network-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/request-network-mcp.yml
- group: agent
  href: https://artifacts.apis.io/request-network/well-known/request-network-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/request-network-well-known.yml
- group: other
  href: https://artifacts.apis.io/request-network/hosts/request-network-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/request-network-hosts.yml
- group: build
  href: https://artifacts.apis.io/request-network/integrations/request-network-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/request-network-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/request-network/vendors/request-network-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/request-network-vendors.yml
- group: build
  href: https://artifacts.apis.io/request-network/packages/request-network-packages.yml
  title: ''
  type: SDKs
  url: packages/request-network-packages.yml
- group: build
  href: https://artifacts.apis.io/request-network/packages/request-network-packages.yml
  title: ''
  type: Packages
  url: packages/request-network-packages.yml
- group: auth
  href: https://artifacts.apis.io/request-network/security/request-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/request-network-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://request.network
- group: docs
  title: ''
  type: Documentation
  url: https://docs.request.network/use-cases/welcome
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.request.network/use-cases/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://api.request.network/open-api/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RequestNetwork
- group: operate
  title: ''
  type: StatusPage
  url: https://status.request.network
- group: operate
  title: ''
  type: Support
  url: https://github.com/orgs/RequestNetwork/discussions
- group: start
  title: ''
  type: Portal
  url: https://dashboard.request.network
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://request.network/privacy-policy/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.request.network/llms.txt
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://request.network/privacy-policy/
created: '2026-12-23'
description: Request Network provides an API, a Dashboard and a hosted Secure Payment Page for accepting crypto and stablecoin payments across EVM chains. Developers create payment requests (invoices), route standard, conversion, cross-chain, batch, recurring and crypto-to-fiat payments, run payouts, detect and query payments, and reconcile them through signed webhooks; orchestrators manage client IDs, fee configurations and white-label branding. Requests are recorded on Gnosis Chain (Sepolia for testing) while payments settle on any supported chain.
image: https://docs.request.network/logo/dark.svg
layout: provider
mcp_servers:
- description: Public remote MCP server for the Request Network documentation (search, read-only docs filesystem query, docs feedback). It does not invoke the Request Network payments API.
  name: Request Network Docs MCP Server
  slug: request-network-docs-mcp-server
modified: '2026-12-23'
name: Request Network
nav: Providers
network: true
overview: 'Request Network publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Client IDs API, Currencies API, Pay API, and 23 more. Tagged areas include Company, Payments, Cryptocurrency, Stablecoins, and Invoicing.


  The Request Network catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Request Network''s developer surface includes sandbox, authentication, documentation, getting-started guide, API reference, support, developer portal, and 30 more developer resources.'
plans:
- name: Request Network Plans Pricing
  plan_count: 1
  slug: request-network-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: Request Network Rate Limits
  slug: request-network-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Request Network API Rules
  rule_count: 46
  severity_counts:
    error: 32
    hint: 0
    info: 3
    warn: 11
  slug: request-network-rules
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 19.5
      score: 19.2
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 51.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.99
  coverage:
    artifact_dirs: 25
    catalog_earned: 65.8
    catalog_earned_first_party: 20.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 56.0
    developer_ergonomics: 69.2
    discoverability: 80.0
    operational_transparency: 61.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 56.0
      total: 25
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Request Network Authentication
  slug: request-network-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Request Network Domain Security
  slug: request-network-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 4
skills:
- name: request-network-batch-payouts
  slug: request-network-batch-payouts
  url: https://artifacts.apis.io/request-network/skills/request-network-batch-payouts.md
- name: request-network-create-and-pay-request
  slug: request-network-create-and-pay-request
  url: https://artifacts.apis.io/request-network/skills/request-network-create-and-pay-request.md
- name: request
  slug: request-network-request
  url: https://artifacts.apis.io/request-network/skills/request-network-request.md
- name: request-network-secure-payment-page
  slug: request-network-secure-payment-page
  url: https://artifacts.apis.io/request-network/skills/request-network-secure-payment-page.md
slug: request-network
tags:
- Company
- Payments
- Cryptocurrency
- Stablecoins
- Invoicing
- Blockchain
- Webhook
- Payouts
website: https://request.network
---
