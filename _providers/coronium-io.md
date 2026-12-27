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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: full
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 77.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 1
  name: Coronium Agentic Access
  operation_count: 84
  slug: coronium-io-agentic-access
  summary_line: 84 operations · 48 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: 'Hosted remote MCP server for Coronium mobile proxies (OAuth sign-in with a Coronium account; read and manage scopes) at api.coronium.io/mcp, with a buyer endpoint that can purchase once enabled, plus '
  name: Coronium MCP Server
  slug: coronium-mcp-server
- baseURL: https://api.coronium.io/api/v3
  baseurl_source: declared
  description: 'Account-scoped reads: balance, proxies, cards, `/free-modems` stock. `POST /account/balance/convert` moves your own USDT and BTC into account credit.'
  name: Coronium Account API
  slug: coronium-io-account-api
- baseURL: https://api.coronium.io/api/v3
  baseurl_source: declared
  description: Create an account, obtain a dashboard API key or login token, and validate the token supplied in a JSON body. Protected endpoints accept Bearer authentication or the legacy auth_token query parameter.
  name: Coronium Authentication API
  slug: coronium-io-authentication-api
- baseURL: https://api.coronium.io/api/v3
  baseurl_source: declared
  description: Discount-code preview.
  name: Coronium Coupons API
  slug: coronium-io-coupons-api
- baseURL: https://api.coronium.io/api/v3
  baseurl_source: declared
  description: 'Operate a single proxy: rotate IP, replace, change rotation interval, set credentials, set whitelist, **set p0f OS / TCP fingerprint**, and re-apply settings. ### OS / TCP fingerprint (p0f) workflow M'
  name: Coronium Modem Actions API
  slug: coronium-io-modem-actions-api
- baseURL: https://api.coronium.io/api/v3
  baseurl_source: declared
  description: 'Buy or renew proxies via card, crypto balance, or account credit; check payment status. Payment retries and additional orders: send an optional `Idempotency-Key` (8-128 letters, digits, hyphens or und'
  name: Coronium Payments API
  slug: coronium-io-payments-api
- baseURL: https://api.coronium.io/api/v3
  baseurl_source: declared
  description: Pay-per-GB pool keys and sessions. Endpoints return 503 when the pool is not enabled on this deployment.
  name: Coronium Pool Gateway API
  slug: coronium-io-pool-gateway-api
- baseURL: https://api.coronium.io/api/v3
  baseurl_source: declared
  description: Open, read, reply to, and archive support tickets.
  name: Coronium Support Tickets API
  slug: coronium-io-support-tickets-api
- baseURL: https://api.coronium.io/api/v3
  baseurl_source: declared
  description: Pricing plans, country/carrier availability, and available stock (`/free-modems`).
  name: Coronium Tariffs API
  slug: coronium-io-tariffs-api
- baseURL: https://api.coronium.io/api/v3
  baseurl_source: declared
  description: Wallet-bound (EVM keypair + voucher, SIWE) onboarding and key rotation. Vouchers are issued by Coronium staff by arrangement; most accounts sign up at https://dashboard.coronium.io or with `POST /sign
  name: Coronium Wallet Auth API
  slug: coronium-io-wallet-auth-api
- baseURL: https://api.coronium.io/api/v3
  baseurl_source: declared
  description: Outbound account webhooks. Register one HTTPS URL and Coronium POSTs a signed JSON event to it whenever something happens to your proxies. Push-based; replaces polling `GET /account/proxies/health` fo
  name: Coronium Webhooks API
  slug: coronium-io-webhooks-api
- baseURL: https://api.coronium.io/api/v3
  baseurl_source: declared
  description: 'Wallet payments in USDC on Base with the x402 protocol (v2, scheme `exact`, EIP-3009, payment flow `upfront`). For an agent that holds only a wallet: no sign-up form, no email, no card. The paying wal'
  name: Coronium X402 API
  slug: coronium-io-x402-api
artifact_total: 34
asyncapis:
- description: ''
  name: Coronium Io Webhooks Catalog
  slug: coronium-io-webhooks-catalog
common:
- group: build
  href: https://artifacts.apis.io/coronium-io/integrations/coronium-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/coronium-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/coronium-io/agentic-access/coronium-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coronium-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/coronium-io/rate-limits/coronium-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coronium-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coronium-io/plans/coronium-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coronium-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/coronium-io/rules/coronium-io-rules.yml
  title: ''
  type: Spectral
  url: rules/coronium-io-rules.yml
- group: design
  href: https://artifacts.apis.io/coronium-io/json-ld/coronium-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/coronium-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/coronium-io/vocabulary/coronium-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coronium-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/coronium-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/coronium-io/asyncapi/coronium-io-webhooks-catalog.yml
  title: ''
  type: Webhooks
  url: asyncapi/coronium-io-webhooks-catalog.yml
- group: design
  href: https://artifacts.apis.io/coronium-io/data-model/coronium-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coronium-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/coronium-io/cli/coronium-io-cli.yml
  title: ''
  type: CLI
  url: cli/coronium-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/coronium-io/changelog/coronium-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/coronium-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/coronium-io/conventions/coronium-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/coronium-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/coronium-io/conventions/coronium-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coronium-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://www.coronium.io/privacy-policy
- group: design
  href: https://artifacts.apis.io/coronium-io/lifecycle/coronium-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coronium-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coronium-io/errors/coronium-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/coronium-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/coronium-io/errors/coronium-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coronium-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coronium-io/conformance/coronium-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coronium-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/coronium-io/llms/coronium-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coronium-io-llms.txt
- group: build
  href: https://artifacts.apis.io/coronium-io/mcp/coronium-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/coronium-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/coronium-io/mcp/coronium-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coronium-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/coronium-io/well-known/coronium-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/coronium-io-security.txt
- group: auth
  href: https://artifacts.apis.io/coronium-io/well-known/coronium-io-coronium-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/coronium-io-coronium-security.txt
- group: agent
  href: https://artifacts.apis.io/coronium-io/well-known/coronium-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coronium-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/coronium-io/hosts/coronium-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/coronium-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/coronium-io/vendors/coronium-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/coronium-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/coronium-io/packages/coronium-io-packages.yml
  title: ''
  type: SDKs
  url: packages/coronium-io-packages.yml
- group: build
  href: https://artifacts.apis.io/coronium-io/packages/coronium-io-packages.yml
  title: ''
  type: Packages
  url: packages/coronium-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/coronium-io/authentication/coronium-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coronium-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/coronium-io/security/coronium-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/coronium-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/coronium-io/security/coronium-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coronium-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.coronium.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.coronium.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.coronium.io/
- group: docs
  title: ''
  type: APIReference
  url: https://dashboard.coronium.io/api-docs/
- group: company
  title: ''
  type: Blog
  url: https://www.coronium.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coroniumio
- group: commercial
  title: ''
  type: Pricing
  url: https://www.coronium.io/mobile-proxies
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.coronium.io/en/sign-up
- group: start
  title: ''
  type: Login
  url: https://dashboard.coronium.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coronium.io/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coronium.io/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.coronium.io/contact
- group: other
  title: ''
  type: Leadership
  url: https://www.coronium.io/team
- group: start
  title: ''
  type: GettingStarted
  url: https://dashboard.coronium.io/auth.md
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.coronium.io/privacy-policy
created: '2026-12-24'
description: 'Coronium (coronium.io) rents dedicated 4G and 5G mobile proxies: each line is a real carrier SIM in a dedicated device, reachable over HTTP(S), SOCKS5 and OpenVPN with configurable IP rotation. Its REST API v3 at api.coronium.io exposes the same surface the dashboard uses -- account and API tokens, tariffs and live stock, purchases and renewals by card, account credit, crypto balance, Stripe MPP and x402 (USDC on Base), modem rotation and settings, pool gateway keys and sessions, signed webhooks and support tickets -- with a hosted OAuth MCP server, a stdio MCP package, a TypeScript SDK and a CLI aimed at AI agents.'
image: https://www.coronium.io/favicon.ico
json_schemas:
- name: BuyRequest
  property_count: 10
  slug: coronium-io-buy-request
- name: FreeModemGroup
  property_count: 10
  slug: coronium-io-free-modem-group
- name: Proxy
  property_count: 29
  slug: coronium-io-proxy
- name: PurchaseResponse
  property_count: 6
  slug: coronium-io-purchase-response
- name: RenewRequest
  property_count: 3
  slug: coronium-io-renew-request
- name: X402NextSteps
  property_count: 11
  slug: coronium-io-x402-next-steps
jsonld:
- class_count: 29
  name: Coronium Io Context
  property_count: 151
  slug: coronium-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.coronium.io requiring OAuth; 71 tools listed.
  name: Coronium MCP
  slug: coronium-mcp
modified: '2026-12-24'
name: Coronium
nav: Providers
network: true
overview: 'Coronium publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Account API, Authentication API, Coupons API, and 9 more. Tagged areas include Company, Mobile Proxies, Proxies, 4G, and 5G.


  The Coronium catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Coronium''s developer surface includes CLI, changelog, authentication, documentation, API reference, engineering blog, pricing, and 40 more developer resources.'
plans:
- name: Coronium Plans Pricing
  plan_count: 9
  slug: coronium-io-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 11
  name: Coronium Rate Limits
  slug: coronium-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Coronium API Rules
  rule_count: 56
  severity_counts:
    error: 49
    hint: 0
    info: 3
    warn: 4
  slug: coronium-io-rules
score:
  band: exemplar
  composite: 71.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 19.5
      score: 31.7
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 65.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.44
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 74.2
    developer_ergonomics: 73.8
    discoverability: 86.7
    operational_transparency: 64.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 31.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 50.0
security:
- kind: authentication
  name: Coronium Authentication
  slug: coronium-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Coronium Domain Security
  slug: coronium-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Coronium Vulnerability Disclosure
  slug: coronium-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 6
skills:
- name: buy-dedicated-proxy
  slug: coronium-io-buy-dedicated-proxy
  url: https://artifacts.apis.io/coronium-io/skills/coronium-io-buy-dedicated-proxy.md
- name: configure-webhooks
  slug: coronium-io-configure-webhooks
  url: https://artifacts.apis.io/coronium-io/skills/coronium-io-configure-webhooks.md
- name: coronium-mpp-checkout
  slug: coronium-io-mpp-checkout
  url: https://artifacts.apis.io/coronium-io/skills/coronium-io-mpp-checkout.md
- name: coronium-plan-lookup
  slug: coronium-io-plan-lookup
  url: https://artifacts.apis.io/coronium-io/skills/coronium-io-plan-lookup.md
- name: coronium-mobile-proxies
  slug: coronium-io-provider-skill
  url: https://artifacts.apis.io/coronium-io/skills/coronium-io-provider-skill.md
- name: rotate-and-check-proxy
  slug: coronium-io-rotate-and-check-proxy
  url: https://artifacts.apis.io/coronium-io/skills/coronium-io-rotate-and-check-proxy.md
slug: coronium-io
tags:
- Company
- Mobile Proxies
- Proxies
- 4G
- 5G
- Web Scraping
- AI Agents
- MCP
- Payments
- x402
website: https://www.coronium.io/
---
